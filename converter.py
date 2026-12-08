name: Convertir PDF en HTML
on:
  workflow_dispatch:
  push:
    paths:
      - "pdf_a_convertir/**"

permissions:
  contents: write

jobs:
  convertir:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install PyMuPDF
      - run: python converter.py pdf2html pdf_a_convertir -o sortie_html -r -w 4 --overwrite
      - name: Enregistrer les résultats
        run: |
          git config user.name "github-actions"
          git config user.email "actions@github.com"
          git add sortie_html
          git commit -m "HTML générés" || echo "Rien à ajouter"
          git push
