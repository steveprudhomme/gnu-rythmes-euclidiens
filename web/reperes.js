// Citations transcrites d’après les publications, par ordre alphabétique.
// Les astérisques délimitent les titres ou volumes en italique.
const references = [
  ["id=83","Ministère de la Culture et des Communications, s. d.","Ministère de la Culture et des Communications. (s. d.). *Podorythmie*. Répertoire du patrimoine culturel du Québec.","https://www.patrimoine-culturel.gouv.qc.ca/rpcq/detail.do?id=83&methode=consulter&type=imma","description des pas"],
  ["Bon_Debarras-JVCV","Bon Débarras, s. d.","Bon Débarras. (s. d.). *J’m’en viens chez vous ! Cahier pédagogique*.","https://www.ondapart.com/wp-content/uploads/2023/01/Bon_Debarras-JVCV-Cahier_pedagogique-VF-2.pdf","p. 7"],
  ["DeepRhythms_CGTA", "Demaine et al., 2009", "Demaine, E. D., Gomez-Martin, F., Meijer, H., Rappaport, D., Taslakian, P., Toussaint, G. T., Winograd, T. et Wood, D. R. (2009). The distance geometry of music. *Computational Geometry, 42*(5), 429–454.", "https://doi.org/10.1016/j.comgeo.2008.04.005", "annexe A"],
  ["malfuf.php", "Farraj, s. d.", "Farraj, J. (s. d.). *Iqa‘ Malfuf 2/4*. MaqamWorld.", "https://www.maqamworld.com/en/iqaa/malfuf.php", "notation du Malfuf"],
  ["BkE-Gangadhar", "Gangadhar, 1940", "Gangadhar, C. (1940). *Theory and practice of Hindu music and the vina tutor*. Methodist Publishing House.", "https://www.ibiblio.org/guruguha/MusicResearchLibrary/Books-English/BkE-GangadharC-Theory-Practice-Hindu-Music-Vina-Tutor-0112.pdf", "tableau des tālas et des jātis"],
  ["balkan_rhythms.html", "Houston, 2018", "Houston, R. (2018). *Balkan rhythms*. The Society of Folk Dance Historians.", "https://sfdh.us/encyclopedia/balkan_rhythms.html", "tableaux des groupements"],
  ["Kirilov_AAWM", "Kirilov, 2021", "Kirilov, K. (2021). Petar Ralchev’s “Bulgarian Suite”: Explorations of asymmetry, modality, and metrical dissonances. *Analytical Approaches to World Music, 9*(1), 55–136.", "https://journal.iftawm.org/previous/vol9no1/kirilov/", "tableau des danses asymétriques"],
  ["international_folk_dance", "Oakes, 1987", "Oakes, D. (1987). *International folk dance rhythms*. The Society of Folk Dance Historians.", "https://www.sfdh.us/encyclopedia/international_folk_dance_rhythms_oakes.html", "tableau par longueur de mesure"],
  ["banff.pdf", "Toussaint, 2005", "Toussaint, G. (2005). The Euclidean algorithm generates traditional musical rhythms. Dans R. Sarhangi et R. V. Moody (dir.), *Renaissance Banff: Mathematics, music, art, culture* (p. 47–56). Bridges Conference.", "https://archive.bridgesmathart.org/2005/bridges2005-47.html", "sections 4 et 5 de la version longue"]
];
const countryFlags = {
  "Québec":"qc",
  "Afrique du Sud":"za","Algérie":"dz","Brésil":"br","Bulgarie":"bg","Bénin":"bj","Colombie":"co","Cuba":"cu","Espagne":"es","Espagne, Andalousie":"es","Ghana":"gh","Ghana, Ashanti":"gh","Ghana, Ewe":"gh","Grèce":"gr","Macédoine grecque":"gr","Inde du Nord":"in","Inde du Sud":"in","Kenya":"ke","Libye":"ly","Maroc":"ma","Mirbāt, Oman":"om","Oman":"om","Nigéria":"ng","Nord du Zimbabwe":"zw","Roumanie":"ro","République centrafricaine":"cf","République dominicaine":"do","Serbie":"rs","Sierra Leone":"sl","Suriname":"sr","Sénégal":"sn","Trinité":"tt","Turquie":"tr","Yémen":"ye","Écosse":"gb-sct","Égypte":"eg"
};
// Country symbols can denote a modern map reference, a historical state,
// or the name of a dance. Keep that role visible beside the flags.
const balkanFlags=[["bg","Bulgarie"],["mk","Macédoine du Nord"],["rs","Serbie"]];
const emblemSources = {
  "Grèce antique": ["University of Colorado Boulder. (s. d.). *Silver tetradrachm, Athens, 510–490 BCE*. Expressions of Identity.", "https://www.colorado.edu/project/expressionsofidentity/silver-tetradrachm-athens-510-490-bce"],
  "Perse médiévale": ["Shahbazi, A. S. (1999). Flags i. Of Persia. Dans *Encyclopædia Iranica* (vol. 10, p. 12–27).", "https://www.iranicaonline.org/articles/flags-i/"]
};
const geographicRegions = {
  "Grèce antique": {text:"Grèce antique · emblème monétaire d’Athènes", flags:[["athenes","Athènes antique · emblème monétaire"]]},
  "Perse médiévale": {text:"Perse médiévale · exemple de bannière ghaznévide", flags:[["ghaznevides","Exemple ghaznévide · restitution schématique"]]},
  "Corée": {text:"Corée · péninsule coréenne", flags:[["kp","Corée du Nord"],["kr","Corée du Sud"]]},
  "Tradition arménienne": {text:"Tradition arménienne · Arménie actuelle", flags:[["am","Arménie"]]},
  "Tradition pontique": {text:"Tradition pontique · côte de la mer Noire en Turquie actuelle", flags:[["tr","Turquie actuelle"]]},
  "Amérique du Sud": {text:"Amérique du Sud · Chili, exemple régional pour la cueca", flags:[["cl","Chili"]]},
  "Afrique de l’Ouest": {text:"Afrique de l’Ouest · Ghana, repère régional", flags:[["gh","Ghana"]]},
  "Mirbāt, Oman": {text:"Mirbāt, Oman", flags:[["om","Oman"]]},
  "Espagne, Andalousie": {text:"Andalousie, Espagne", flags:[["es-an","Andalousie"],["es","Espagne"]]},

  "Balkans": {text:"Balkans · exemples de pays de la région", flags:balkanFlags},
  "Balkans et Anatolie": {text:"Balkans et Anatolie · repères régionaux", flags:[...balkanFlags,["tr","Turquie"]]},
  "Tradition arabe": {text:"Tradition arabe · emblème panarabe historique", flags:[["revolte-arabe","Drapeau de la révolte arabe"]]},
  "Nubie": {text:"Nubie · sud de l’Égypte et nord du Soudan", flags:[["eg","Égypte"],["sd","Soudan"]]},
  "Macédoine": {text:"Macédoine · repère actuel : Macédoine du Nord", flags:[["mk","Macédoine du Nord"]]},
  "Ex-Yougoslavie": {text:"Ex-Yougoslavie · drapeau de 1946–1992", flags:[["yu-socialiste","Yougoslavie socialiste (1946–1992)"]]},
  "Haute Sangha": {text:"Haute-Sangha · République centrafricaine", flags:[["cf","République centrafricaine"]]},
  "Haute Sangha, tradition aka": {text:"Haute-Sangha · République centrafricaine, tradition aka", flags:[["cf","République centrafricaine"]]}
};
const geographicEntries = {
  "Bembé": {text:"Afrique de l’Ouest et tradition afro-cubaine · famille de cloches à sept frappes, point de départ variable", flags:[["gh","Ghana · repère ouest-africain"],["cu","Cuba"]]},
  "Canadian Barn Dance": {text:"Écosse · Canada dans le nom de la danse", flags:[["gb-sct","Écosse"],["ca","Canada"]]},
  "Cloche luba": {text:"Congo · République démocratique du Congo", flags:[["cd","République démocratique du Congo"]]},
  "Motif aka à onze frappes": {text:"Afrique centrale · aire culturelle aka : Centrafrique et République du Congo", flags:[["cf","République centrafricaine"],["cg","République du Congo"]]},
  "Motif babenzélé": {text:"Afrique centrale · tradition babenzélé documentée en Centrafrique", flags:[["cf","République centrafricaine"]]}
};
function geographicInfo(row){
  const mapped=geographicEntries[row.name] || geographicRegions[row.region];
  if(mapped)return mapped;
  const code=countryFlags[row.region];
  return {text:row.region,flags:code?[[code,row.region]]:[]};
}
// Only isolated basic teaching exercises have an embedded chapter.
const videos = [
  {id:"OkUQjx_AL98",name:"Double galop",label:"Le double galop avec Pascal Gemme",note:"Observe les deux pieds pendant la démonstration du double galop.",start:398,end:525,ref:"Trad Québec Studio. (2020, 27 novembre). *Podorythmie avec Pascal Gemme* [Vidéo]. YouTube."},
  {id:"B2isKnp6GEQ",name:"Malfouf",label:"Malfouf à la darbouka",note:"Repère les trois frappes du rythme de base dans le geste du percussionniste.",start:75,end:154,ref:"Flores, A. (2022, 6 octobre). *Mejor forma de tocar Malfuf* [Vidéo]. YouTube."},
  {id:"F7G5r8Jcfnc",name:"Maqsum",label:"Maqsum à la darbouka",note:"Compare les sons graves et aigus de la formule de base avec les attaques de la grille.",start:10,end:77,ref:"Uzunov, A. (2020, 20 juin). *Darbuka lesson rhythm Maksum Maqsoum for beginners | Doumbek Derbake Tabla* [Vidéo]. YouTube."},
  {id:"6jQ5-eS4W1s",name:"Samba",label:"Samba à la caixa",note:"Observe le geste alterné des baguettes. Cet exemple présente la tradition de samba associée à la fiche.",start:240,end:404,ref:"Quade Couto, C. (2021, 25 juin). *Video lesson #4 Caixa – Basic rhythms – ASP (Authentic Samba Percussion)* [Vidéo]. YouTube."},
  {id:"hL6_0j2t9mo",name:"Râčenica",label:"Râčenica à l’accordéon",note:"Écoute comment Milen Slavov articule la danse bulgare à sept pas.",ref:"SLAVMAN. (2016, 29 janvier). *Bulgarian Ruchenitsa | Milen Slavov* [Vidéo]. YouTube."},
  {id:"5RTdMsqxAHc",name:"Kalamatianos",label:"Kalamatianos en cercle",note:"Observe le transfert du poids entre les pas de la danse grecque.",ref:"Cindy & Adrian. (2021, 17 octobre). *Kalamatianos – Circle dance with Cindy & Adrian* [Vidéo]. YouTube."},
  {id:"NOZe1JE6lvU",name:"Kopanitsa",label:"Kopanitsa de Bistritsa",note:"Observe les danseurs dans cette interprétation bulgare en 11/8 accompagnée par l’orchestre Zornitsa.",ref:"BalkanFolk. (2019, 11 juin). *Бистришка копаница (Bistrishka kopanitsa)* [Vidéo]. YouTube."}
];
