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
    assert page.locator(".entry").count()==75
    for tempo in ["60","120"]:
        page.locator('label:has(input[value="'+tempo+'"])').click()
        for i in range(9):
            tile=page.locator("#files .file").nth(i)
            tile.locator("button").click()
            assert page.locator("dialog").is_visible()
            assert page.locator("#save").get_attribute("href")==tile.locator("a").get_attribute("href")
            if i==1: page.locator("#viewer button").click()
            if i in (5,6,7,8): 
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
    assert "75" in page.locator("#ordinal").inner_text()
    page.locator("#search").fill("")
    page.locator(".entry").first.click()
    page.locator('label:has(input[value="60"])').click()
    assert page.locator("#docs .file").count()==9

    page.set_viewport_size({"width":375,"height":800})
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator("#speak").click()
    assert page.locator("dialog").is_visible()
    page.locator("#close").click()
    assert not errors,errors
    print("75 motifs; 18 previews; 2 downloads; search, mobile and modals OK")
    browser.close()
