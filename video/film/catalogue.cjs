const fs = require("node:fs");
const vm = require("node:vm");

const source = ["web/catalogue.js", "web/reperes.js"]
  .map(path => fs.readFileSync(path, "utf8"))
  .join("\n");
const {motifs, describe, references} = vm.runInNewContext(
  source + "\n;({motifs: ATLAS.motifs, describe: geographicInfo, references})"
);
for (const motif of motifs) {
  for (const row of motif.rows) {
    row.geo = describe(row);
    row.cite = references.find(([id]) => row.source.includes(id))?.[1] || row.reference;
    if (!row.geo.flags.length) throw Error("Repère absent pour " + row.name);
    for (const [code] of row.geo.flags) {
      if (!fs.existsSync("web/flags/" + code + ".svg")) throw Error("Emblème absent : " + code);
    }
  }
}
fs.writeFileSync("build/film/catalogue.json", JSON.stringify(motifs));
