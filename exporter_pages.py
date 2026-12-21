"""Crée les deux pages HTML de BottleNeck depuis un notebook exécuté et enregistré."""

import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path
from urllib.parse import quote

RACINE = Path(__file__).resolve().parent
NOM = "analyse_ventes_bottleneck.ipynb"
REPERE = "Méthodes et sources</a>"
STYLE = (
    "display:inline-block;box-sizing:border-box;max-width:calc(100% - 6px);"
    "margin:3px 6px 3px 0;padding:5px 12px;border:1px solid #9471e0;border-radius:20px;"
    "background:#302451;color:#e3d8ff;text-decoration:none;font:600 13px/1.45 'Segoe UI',sans-serif;"
    "overflow-wrap:anywhere;white-space:normal"
)


def exporter(notebook):
    if not notebook.is_file() or notebook.suffix.lower() != ".ipynb":
        raise SystemExit(
            "Indiquez le fichier .ipynb à exporter, par exemple python exporter_pages.py analyse_ventes_bottleneck.ipynb"
        )
    rapport = "rapport_ventes_bottleneck.html"
    pages = [
        ("index.html", rapport, "Voir le rapport sans code", []),
        (rapport, "index.html", "Voir le code Python", ["--no-input"]),
    ]
    # Valider les deux conversions avant de remplacer les pages du dossier docs.
    with tempfile.TemporaryDirectory() as dossier:
        for fichier, cible, libelle, options in pages:
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "nbconvert",
                    str(notebook),
                    "--to",
                    "html",
                    "--template",
                    "lab",
                    "--theme=dark",
                    "--output",
                    fichier,
                    "--output-dir",
                    dossier,
                    *options,
                ],
                check=True,
            )
            page = Path(dossier) / fichier
            contenu = page.read_text(encoding="utf-8")
            if contenu.count(REPERE) != 1 or 'id="bn-sommaire"' not in contenu:
                raise SystemExit(
                    "Le sommaire a changé. Vérifiez le repère du bouton dans le script."
                )
            bouton = f'<a style="{STYLE}" href="./{quote(cible)}#bn-sommaire">{escape(libelle)}</a>'
            page.write_text(
                contenu.replace(REPERE, REPERE + bouton, 1), encoding="utf-8"
            )
        destination = RACINE / "docs"
        destination.mkdir(exist_ok=True)
        for fichier, *_ in pages:
            (destination / fichier).write_bytes((Path(dossier) / fichier).read_bytes())
            print("Page créée : " + str(destination / fichier))


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / NOM
    exporter(source.resolve())