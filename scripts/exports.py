"""Publish the complete CSV and standalone LilyPond source in catalogue order."""
from gestes import lily_legend
import csv
import json

from generer import DOC, catalogue, display_order, folder, spacing


def export_catalogue():
    groups = display_order(catalogue())
    original_fields = list(groups[0][2][1][0])
    path = DOC / "Catalogue-rythmes-euclidiens.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        fields = ["Motif", "Ancien numéro", *original_fields, "Mesure notée",
                  "Gestes (une croche par pas)", "Accents (base 1)"]
        writer = csv.DictWriter(stream, fields, delimiter=";", quoting=csv.QUOTE_ALL)
        writer.writeheader()
        for number, legacy, (grid, rows) in groups:
            for row in rows:
                data = {key: row.get(key, "") for key in original_fields}
                data.update({"Motif": f"{number:02}", "Ancien numéro": f"{legacy:02}",
                             "Grille (1 = frappe)": grid, "Mesure notée": f"{len(grid)}/8"})
                podo = row.get("podo")
                if podo:
                    data.update({"Espacements cycliques": "+".join(map(str, spacing(grid))),
                                 "Interprétation": podo["notice"], "Mesure notée": podo["mesure"],
                                 "Gestes (une croche par pas)": " ".join(podo["pas"]),
                                 "Accents (base 1)": ", ".join(map(str, podo["accents"]))})
                writer.writerow(data)

    header = r'''\version "2.26.0"
% Atlas rythmique · un pas correspond à une croche.
% Compiler avec : lilypond Rythmes-euclidiens.ly
% Chaque livre produit une partition portant le numéro actuel du catalogue.
% Podorythmie : D = pied droit entier, Dp = pointe droite, Dt = talon droit,
% G = pied gauche et -> = accent. Les notes durent jusqu’à la frappe suivante.
#(set-global-staff-size 16)
\header { tagline = ##f }
\paper { indent = 0\mm ragged-right = ##t print-page-number = ##f }
'''
    books = [header]
    for number, legacy, (grid, rows) in groups:
        names = ", ".join(row["Nom"] for row in rows)
        partition = (folder(legacy, grid) / "partition.ly").read_text(encoding="utf8")
        # The first score is the printed rhythm, the second the separate MIDI track.
        _, printed, _ = partition.split(r"\score {")
        title = json.dumps(f"{number:02} · {rows[0]['Nom']}", ensure_ascii=False)
        books.append(f'% {number:02} — {names}\n'
                     f'\\book {{\n  \\bookOutputSuffix "{number:02}"\n'
                     f'  \\header {{ title = {title} {lily_legend(grid)} }}\n'
                     f'  \\score {{{printed.rstrip()}\n}}\n')
    (DOC / "Rythmes-euclidiens.ly").write_text("\n".join(books), encoding="utf8")


if __name__ == "__main__":
    export_catalogue()
