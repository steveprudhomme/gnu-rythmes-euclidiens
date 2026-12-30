from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
base=sys.argv[1] if len(sys.argv)>1 else f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=True,args=["--disable-gpu","--no-sandbox"])
    page=browser.new_page(viewport={"width":1380,"height":940},accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.goto(base)
    page.wait_for_selector(".entry")
    assert page.locator(".entry").count()==79
    order = page.locator(".entry small").all_text_contents()
    assert order==["01","02 / 03",*[f"{n:02}" for n in range(4,81)]]
    for query,number in [("motif=76","03"),("fiche=3","03"),("motif=3","06"),("motif=56","61")]:
        page.goto(base+"?"+query+"&bpm=120")
        assert page.locator("#ordinal").text_content()=="Motif "+number, (query,page.locator("#ordinal").text_content())
        assert page.locator('input[value="120"]').is_checked()
    page.goto(base+"?fiche=2")
    assert page.evaluate("ATLAS.motifs.every(m => m.history.texte && m.history.apa && m.history.url.startsWith('https://'))")
    assert page.get_by_text("Repère historique · Calypso",exact=True).count()>0
    assert page.locator("#versions select").input_value()=="2"
    assert not page.locator("#footwork details").evaluate("(d)=>d.open")
    page.locator("#versions select").select_option("3")
    assert "fiche=3" in page.url
    assert "76-E3-4/" in page.locator("#files a").first.get_attribute("href")
    page.locator("#footwork summary").click()
    assert "pointe droite" in page.locator("#footwork").inner_text()
    page.goto(base)
    for tempo in ["60","120"]:
        page.locator('label:has(input[value="'+tempo+'"])').click()
        for i in range(12):
            tile=page.locator("#files .file").nth(i)
            tile.locator("button").click()
            assert page.locator("dialog").is_visible()
            assert page.locator("#save").get_attribute("href")==tile.locator("a").get_attribute("href")
            if i in (1,9): page.locator("#viewer button").click()
            if i in (5,6,7,8,10,11): 
                page.wait_for_function("document.querySelector('#viewer audio,#viewer video').readyState>=1")
                assert page.locator("#viewer audio,#viewer video").evaluate("(n)=>n.duration")>0
            if i in (2,3,4): assert page.locator("#viewer img").evaluate("(n)=>n.decode().then(()=>n.naturalWidth)")>0
            page.keyboard.press("Escape")
        with page.expect_download() as dl: page.locator("#files .file a").first.click()
        assert tempo+"bpm" in dl.value.suggested_filename
    page.locator("#search").fill("cueca")
    assert page.locator(".entry").count()==1
    page.locator("#search").fill("34")
    page.locator(".entry").last.click()
    assert "80" in page.locator("#ordinal").inner_text()
    page.locator("#search").fill("")
    page.locator(".entry").first.click()
    page.locator('label:has(input[value="60"])').click()
    assert page.locator("#docs .file").count()==9

    page.set_viewport_size({"width":375,"height":800})
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator("#speak").click()
    assert page.locator("dialog").is_visible()
    page.locator("#close").click()
    page.locator("#mode-affiche").click()
    assert page.locator(".poster-card").count()==79
    assert page.locator(".poster-head small").all_text_contents()==["Motif "+n for n in order]
    assert page.locator(".poster-names>div").count()==146
    shared=page.locator(".poster-card").filter(has=page.locator(".poster-names",has_text="Ti-galop de reel"))
    assert shared.count()==1 and "Calypso" in shared.locator(".poster-names").inner_text()
    assert not shared.locator("details").filter(has_text="Informations supplémentaires").evaluate("(d)=>d.open")
    shared.locator("select").select_option("3")
    assert "76-E3-4/" in shared.locator(".poster-score").get_attribute("src")
    shared.locator("select").select_option("2")
    assert "02-E3-4/" in shared.locator(".poster-score").get_attribute("src")
    assert all(page.locator(".poster-card").evaluate_all("(cards)=>cards.map(c=>c.querySelectorAll('.citation').length>0)"))
    assert page.locator(".poster-card .region img").first.evaluate("(img)=>img.decode().then(()=>img.naturalWidth>0)")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert page.evaluate("ATLAS.motifs.every(m=>m.rows.every(r=>geographicInfo(r).flags.length>0))")
    for query,flag in [("Perse médiévale","ghaznevides"),("Grèce antique","athenes"),("Macédoine du Nord","mk"),("Canada","ca"),("Ex-Yougoslavie","yu-socialiste"),
                       ("Nubie","sd"),("Balkans","bg"),("Tradition arabe","revolte-arabe"),("Cloche luba","cd"),("Afrique centrale","cg"),("Haute-Sangha","cf")]:
        page.locator("#search").fill(query)
        image=page.locator(f".poster-names img[src='web/flags/{flag}.svg']").first
        assert image.evaluate("(img)=>img.decode().then(()=>img.naturalWidth>0)")
    page.locator("#search").fill("Québec")
    assert page.locator(".poster-names img[src*=qc]").count()==5
    page.locator("#search").fill("Canada")
    assert page.locator(".poster-names img[src='web/flags/gb-sct.svg']").count()==1
    page.locator("#search").fill("Kostursko Oro")
    assert page.locator(".poster-names img[src='web/flags/gr.svg']").count()==1
    page.locator("#search").fill("malfouf")
    card=page.locator(".poster-card")
    assert card.count()==1
    card.locator("summary",has_text="Noms, traditions et références").click()
    assert card.locator(".citation").filter(has_text="MaqamWorld").count()==1
    assert card.locator(".citation").filter(has_text="Mejor forma").count()==1
    assert card.locator(".citation").filter(has_text="Gangadhar").count()==0
    card.locator("summary",has_text="Fichiers").click()
    assert card.locator(".file").count()==12
    card.locator(".plays button").last.click()
    assert page.locator("#viewer audio").evaluate("(a)=>a.loop")
    page.locator("#loop").uncheck()
    assert not page.locator("#viewer audio").evaluate("(a)=>a.loop")
    page.locator("#loop").check()
    page.locator("#close").click()
    card.locator(".file").last.locator("button").click()
    assert page.locator("#viewer video").evaluate("(v)=>v.loop")
    page.locator("#close").click()
    page.route("https://www.youtube-nocookie.com/**",lambda route:route.fulfill(status=200,body=""))
    card.locator(".example button").click()
    assert "start=75&end=154" in page.locator("#viewer iframe").get_attribute("src")
    page.locator("#close").click()
    page.locator("#mode-fiche").click()
    assert page.locator("#detail-view").is_visible()
    assert not errors,errors
    print("80 fiches; 24 previews; 2 downloads; search, mobile and modals OK")
    page.goto(base+"index.en.html?fiche=3&bpm=120")
    assert page.locator("html").get_attribute("lang")=="en-CA"
    assert page.locator("#ordinal").inner_text()=="Pattern 03"
    assert page.locator("#files .file").count()==12
    assert page.locator("#references").text_content().find("At Québec veillées")>=0
    page.locator("#mode-affiche").click()
    assert page.locator(".poster-card").count()==79
    page.locator("a[data-atlas-language]").click()
    assert page.locator("html").get_attribute("lang")=="fr-CA"
    assert "fiche=3" in page.url and "vue=affiche" in page.url and "bpm=120" in page.url
    for folder in ("film","pilote"):
        for file,language in (("index.html","fr-CA"),("index.en.html","en-CA")):
            page.goto(base+"video/"+folder+"/"+file+"?t=12")
            page.wait_for_function("document.querySelector('video').readyState>=1")
            assert page.locator("html").get_attribute("lang")==language
            assert set(page.locator("track").evaluate_all("(items)=>items.map(t=>t.srclang)"))=={"fr-CA","en-CA"}
            page.wait_for_function("Math.abs(document.querySelector('video').currentTime-12)<1")
            if folder=="film":
                assert page.locator("option").count()==81
            else:
                page.wait_for_selector("#chapitres button")
                assert page.locator("#chapitres button").count()==5
            page.locator("a[data-language-control]").click()
            page.wait_for_function("Math.abs(document.querySelector('video').currentTime-12)<1")
    assert not errors,errors
    browser.close()
