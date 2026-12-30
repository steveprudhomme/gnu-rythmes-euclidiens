// Citations transcrites d’après les publications, par ordre alphabétique.
// Les astérisques délimitent les titres ou volumes en italique.
const references = [
  ["id=83","Ministry of Culture and Communications, n.d.","Ministère de la Culture et des Communications. (s. d.). *Podorythmie*. Répertoire du patrimoine culturel du Québec.","https://www.patrimoine-culturel.gouv.qc.ca/rpcq/detail.do?id=83&methode=consulter&type=imma","description of steps"],
  ["Good_Debarras-JVCV","- Good.","Bon Débarras. (s. d.). *J’m’en viens chez vous ! Cahier pédagogique*.","https://www.ondapart.com/wp-content/uploads/2023/01/Bon_Debarras-JVCV-Cahier_pedagogique-VF-2.pdf","p. 7"],
  ["DeepRhythms_CGTA", "Tomorrow et al., 2009", "Demaine, E. D., Gomez-Martin, F., Meijer, H., Rappaport, D., Taslakian, P., Toussaint, G. T., Winograd, T. et Wood, D. R. (2009). The distance geometry of music. *Computational Geometry, 42*(5), 429–454.", "https://doi.org/10.1016/j.comgeo.2008.04.005", "Annex A"],
  ["malfuf.php", "Farraj, s.d.", "Farraj, J. (s. d.). *Iqa‘ Malfuf 2/4*. MaqamWorld.", "https://www.maqamworld.com/en/iqaa/malfuf.php", "Malfuf rating"],
  ["BkE-Gangadhar", "Gangadhar, 1940", "Gangadhar, C. (1940). *Theory and practice of Hindu music and the vina tutor*. Methodist Publishing House.", "https://www.ibiblio.org/guruguha/MusicResearchLibrary/Books-English/BkE-GangadharC-Theory-Practice-Hindu-Music-Vina-Tutor-0112.pdf", "table of tālas and jātis"],
  ["balkan_rhythms.html", "Houston, 2018", "Houston, R. (2018). *Balkan rhythms*. The Society of Folk Dance Historians.", "https://sfdh.us/encyclopedia/balkan_rhythms.html", "tables of groupings"],
  ["Kirilov_AAWM", "Kirilov, 2021", "Kirilov, K. (2021). Petar Ralchev’s “Bulgarian Suite”: Explorations of asymmetry, modality, and metrical dissonances. *Analytical Approaches to World Music, 9*(1), 55–136.", "https://journal.iftawm.org/previous/vol9no1/kirilov/", "table of asymmetrical dances"],
  ["international_folk_dance", "Oakes, 1987", "Oakes, D. (1987). *International folk dance rhythms*. The Society of Folk Dance Historians.", "https://www.sfdh.us/encyclopedia/international_folk_dance_rhythms_oakes.html", "table by length of measurement"],
  ["banff.pdf", "Toussaint, 2005", "Toussaint, G. (2005). The Euclidean algorithm generates traditional musical rhythms. Dans R. Sarhangi et R. V. Moody (dir.), *Renaissance Banff: Mathematics, music, art, culture* (p. 47–56). Bridges Conference.", "https://archive.bridgesmathart.org/2005/bridges2005-47.html", "sections 4 and 5 of the long version"]
];
const countryFlags = {
  "Québec":"qc",
  "South Africa":"za","Algeria":"dz","Brazil":"br","Bulgaria":"bg","Benin":"bj","Colombia":"co","Cuba":"cu","Spain":"es","Spain, Andalusia":"es","Ghana":"gh","Ghana, Ashanti":"gh","Ghana, Ewe":"gh","Greece":"gr","Greek Macedonia":"gr","Northern India":"in","South India":"in","Kenya":"ke","Libya":"ly","Morocco":"ma","Mirbāt, Oman":"om","Oman":"om","Nigeria":"ng","Northern Zimbabwe":"zw","Romania":"ro","Central African Republic":"cf","Dominican Republic":"do","Serbia":"rs","Sierra Leone":"sl","Suriname":"sr","Senegal":"sn","Trinity":"tt","Turkey":"tr","Yemen":"ye","Scotland":"gb-sct","Egypt":"eg"
};
// Country symbols can denote a modern map reference, a historical state,
// or the name of a dance. Keep that role visible beside the flags.
const balkanFlags=[["bg","Bulgaria"],["mk","Northern Macedonia"],["rs","Serbia"]];
const emblemSources = {
  "Ancient Greece": ["University of Colorado Boulder. (s. d.). *Silver tetradrachm, Athens, 510–490 BCE*. Expressions of Identity.", "https://www.colorado.edu/project/expressionsofidentity/silver-tetradrachm-athens-510-490-bce"],
  "Medieval Persian": ["Shahbazi, A. S. (1999). Flags i. Of Persia. Dans *Encyclopædia Iranica* (vol. 10, p. 12–27).", "https://www.iranicaonline.org/articles/flags-i/"]
};
const geographicRegions = {
  "Ancient Greece": {text:"Ancient Greece · monetary emblem of Athens", flags:[["athenes","Ancient Athens · monetary emblem"]]},
  "Medieval Persian": {text:"Medieval Persian · example of a ghaznevid banner", flags:[["ghaznevides","Example ghaznévide · Schematic restitution"]]},
  "Korea": {text:"Korea · Korean peninsula", flags:[["kp","North Korea"],["kr","South Korea"]]},
  "Armenian tradition": {text:"Armenian tradition · Current Armenia", flags:[["am","Armenia"]]},
  "Pontical tradition": {text:"Pontical tradition · Black Sea coast in Turkey today", flags:[["tr","Current Turkey"]]},
  "South America": {text:"South America · Chile, regional example for cueca", flags:[["cl","Chile"]]},
  "West Africa": {text:"West Africa · Ghana, regional benchmark", flags:[["gh","Ghana"]]},
  "Mirbāt, Oman": {text:"Mirbāt, Oman", flags:[["om","Oman"]]},
  "Spain, Andalusia": {text:"Andalusia, Spain", flags:[["es-an","Andalusia"],["es","Spain"]]},

  "Balkans": {text:"Balkans · examples of countries in the region", flags:balkanFlags},
  "Balkans and Anatolia": {text:"Balkans and Anatolia · regional benchmarks", flags:[...balkanFlags,["tr","Turkey"]]},
  "Arab tradition": {text:"Arab tradition · historical Pan-Arab emblem", flags:[["revolte-arabe","Flag of the Arab Rebellion"]]},
  "Nubia": {text:"Nubia · Southern Egypt and Northern Sudan", flags:[["eg","Egypt"],["sd","Sudan"]]},
  "Macedonia": {text:"Macedonia · Current benchmark: Northern Macedonia", flags:[["mk","Northern Macedonia"]]},
  "Former Yugoslavia": {text:"Former Yugoslavia · 1946–1992 flag", flags:[["yu-socialiste","Socialist Yugoslavia (1946–1992)"]]},
  "High Sangha": {text:"Upper Sangha · Central African Republic", flags:[["cf","Central African Republic"]]},
  "High Sangha, aka tradition": {text:"Upper Sangha · Central African Republic, aka tradition", flags:[["cf","Central African Republic"]]}
};
const geographicEntries = {
  "Bembé": {text:"West Africa and Afro-Cuban tradition · family of seven-strike bells, variable starting point", flags:[["gh","Ghana · West African landmark"],["cu","Cuba"]]},
  "Canadian Barn Dance": {text:"Scotland · Canada in the name of dance", flags:[["gb-sct","Scotland"],["ca","Canada"]]},
  "Luba Bell": {text:"Congo · Democratic Republic of the Congo", flags:[["cd","Democratic Republic of the Congo"]]},
  "11-strike aka pattern": {text:"Central Africa · cultural area aka : Central African Republic and Republic of Congo", flags:[["cf","Central African Republic"],["cg","Republic of the Congo"]]},
  "Babenzele pattern": {text:"Central Africa · Babenzele tradition documented in Central Africa", flags:[["cf","Central African Republic"]]}
};
function geographicInfo(row){
  const mapped=geographicEntries[row.name] || geographicRegions[row.region];
  if(mapped)return mapped;
  const code=countryFlags[row.region];
  return {text:row.region,flags:code?[[code,row.region]]:[]};
}
// Only isolated basic teaching exercises have an embedded chapter.
const videos = [
  {id:"OkUQjx_AL98",name:"Double galop",label:"The double gallop with Pascal Gemme",note:"Observe both feet during the demonstration of double gallop.",start:398,end:525,ref:"Trad Québec Studio. (2020, 27 novembre). *Podorythmie avec Pascal Gemme* [Vidéo]. YouTube."},
  {id:"B2isKnp6GEQ",name:"Malfouf",label:"Malfouf à la darbouka",note:"Finds the three strokes of the basic rhythm in the percussionist's gesture.",start:75,end:154,ref:"Flores, A. (2022, 6 octobre). *Mejor forma de tocar Malfuf* [Vidéo]. YouTube."},
  {id:"F7G5r8Jcfnc",name:"Maqsum",label:"Maqsum with darbouka",note:"Compares the severe and acute sounds of the basic formula with the attacks of the grid.",start:10,end:77,ref:"Uzunov, A. (2020, 20 juin). *Darbuka lesson rhythm Maksum Maqsoum for beginners | Doumbek Derbake Tabla* [Vidéo]. YouTube."},
  {id:"6jQ5-eS4W1s",name:"Samba",label:"Samba at the Caixa",note:"Observe the alternate gesture of the sticks. This example presents the tradition of samba associated with the sheet.",start:240,end:404,ref:"Quade Couto, C. (2021, 25 juin). *Video lesson #4 Caixa – Basic rhythms – ASP (Authentic Samba Percussion)* [Vidéo]. YouTube."},
  {id:"hL6_0j2t9mo",name:"Râčenica",label:"Račenica with accordion",note:"Listen to how Milen Slavov articulates Bulgarian dance seven steps away.",ref:"SLAVMAN. (2016, 29 janvier). *Bulgarian Ruchenitsa | Milen Slavov* [Vidéo]. YouTube."},
  {id:"5RTdMsqxAHc",name:"Kalamatianos",label:"Kalamatianos in circle",note:"Observe the transfer of weight between the steps of Greek dance.",ref:"Cindy & Adrian. (2021, 17 octobre). *Kalamatianos – Circle dance with Cindy & Adrian* [Vidéo]. YouTube."},
  {id:"NOZe1JE6LVU",name:"Kopanitsa",label:"Kopanitsa de Bistritsa",note:"Observe les danseurs dans cette interprétation bulgare en 11/8 accompagnée par l’orchestre Zornitsa.",ref:"BalkanFolk. (2019, 11 juin). *Бистришка копаница (Bistrishka kopanitsa)* [Vidéo]. YouTube."}
];
