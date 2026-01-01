import json
import os
import glob
import webbrowser
from datetime import datetime

class VueRapport:
    def __init__(self):
        os.makedirs("output/json", exist_ok=True)
        os.makedirs("output/html", exist_ok=True)

    def enregistrer_json(self, categorie):
        nom_fichier = f"output/json/{datetime.now():%Y-%m-%d_%H-%M-%S}.json"
        with open(nom_fichier, "w", encoding="utf-8") as f:
            json.dump(categorie.vers_dict(), f, ensure_ascii=False, indent=2)
        print(f"JSON enregistré : {nom_fichier}")

    def generer_rapport_html(self, categorie):
        nom_fichier = f"output/html/{datetime.now():%Y-%m-%d_%H-%M-%S}_rapport.html"
        html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <title>Rapport Amazon - {categorie.nom}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
  <link href="https://cdn.datatables.net/1.13.6/css/dataTables.bootstrap5.min.css" rel="stylesheet">
  <style>
    body {{ font-size: 0.9rem; background-color: #f8f9fa; }}
    .badge {{ font-size: 0.8rem; }}
    h1 {{ color: #ff9900; }}
  </style>
</head>
<body class="bg-light">
<div class="container py-4">
  <h1 class="mb-3">📦 Rapport Amazon</h1>
  <h5 class="text-muted mb-4">Catégorie : {categorie.nom}</h5>
  <div class="row mb-3 text-center">
    <div class="col">
      <div class="card shadow-sm">
        <div class="card-body">
          <div class="badge bg-primary fs-5">{len(categorie.produits)}</div>
          <div class="mt-2 fw-bold">Produits scrapés</div>
        </div>
      </div>
    </div>
  </div>
  <table id="table" class="table table-hover table-bordered align-middle">
    <thead class="table-dark">
      <tr>
        <th>Titre</th>
        <th>Prix</th>
        <th>Note</th>
        <th>Avis</th>
        <th>Lien</th>
      </tr>
    </thead>
    <tbody>"""

        for p in categorie.produits:
            html += f"""
      <tr>
        <td>{p.titre}</td>
        <td>{p.prix}</td>
        <td>{p.note}</td>
        <td>{p.nb_avis}</td>
        <td><a href="{p.url}" target="_blank" class="btn btn-sm btn-outline-primary">voir</a></td>
      </tr>"""

        html += """
    </tbody>
  </table>
</div>

<script src="https://code.jquery.com/jquery-3.7.0.min.js"></script>
<script src="https://cdn.datatables.net/1.13.6/js/jquery.dataTables.min.js"></script>
<script src="https://cdn.datatables.net/1.13.6/js/dataTables.bootstrap5.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
<script>
  $(function () {
    $('#table').DataTable({
      language: { url: "//cdn.datatables.net/plug-ins/1.13.6/i18n/fr-FR.json" },
      pageLength: 25
    });
  });
</script>
</body>
</html>"""

        with open(nom_fichier, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Rapport HTML stylé généré : {nom_fichier}")

    def dernier_fichier_json(self) -> str:
        fichiers = sorted(glob.glob("output/json/*.json"), reverse=True)
        return fichiers[0] if fichiers else ""

    def dernier_fichier_html(self) -> str:
        fichiers = sorted(glob.glob("output/html/*.html"), reverse=True)
        return fichiers[0] if fichiers else ""

    def afficher_rapport(self):
        return self.dernier_fichier_json(), self.dernier_fichier_html()

    def ouvrir_dernier_html(self):
        html_path = self.dernier_fichier_html()
        if html_path:
            webbrowser.open(f"file://{os.path.abspath(html_path)}")
            print(f"🌐 Ouverture du rapport : {html_path}")
        else:
            print("Aucun rapport HTML trouvé.")