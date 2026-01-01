
# 🕷️ Projet de Web Scraping en Python (Architecture MVC)

Ce projet est une application de **web scraping développée en Python**, structurée selon l’architecture **MVC (Model – View – Controller)**.  
Il permet d’extraire des données (catégories et produits) depuis un site web, de les structurer, puis de les restituer sous différents formats exploitables (**JSON** et **HTML**).

---

## 🎯 Objectifs du projet

- Apprendre et appliquer le **web scraping** en Python
- Mettre en place une **architecture MVC claire et maintenable**
- Séparer la logique métier, le contrôle et l’affichage
- Générer des **rapports exploitables** à partir des données collectées
- Produire un projet propre, réutilisable et présentable sur GitHub

---

##  Architecture du projet (MVC)

SCRAPPING/
│
├── Controllers/
│   └── scraper_controller.py      # Orchestration du scraping
│
├── Models/
│   ├── scraper.py                  # Logique de scraping
│   ├── categorie.py                # Modèle Catégorie
│   └── produit.py                  # Modèle Produit
│
├── Views/
│   ├── terminal_view.py            # Affichage console
│   └── reporter_view.py            # Génération du rapport HTML
│
├── output/
│   ├── json/                       # Données exportées en JSON
│   └── html/                       # Rapports HTML générés
│
├── config.py                       # Configuration globale
├── main.py                         # Point d’entrée de l’application
└── README.md
````


## ⚙️ Fonctionnalités

* 🔎 Scraping de données web
* 🧩 Structuration des données en objets Python
* 🖥️ Affichage des résultats dans le terminal
* 📄 Export des données au format **JSON**
* 🌐 Génération automatique d’un **rapport HTML**
* 🏗️ Architecture MVC claire et évolutive

---

## 🛠️ Technologies utilisées

* Python 3
* requests
* BeautifulSoup4
* lxml
* pandas
* (optionnel) Selenium

---

## 📦 Installation

1. Cloner le dépôt :

```bash
git clone https://github.com/pethuelelie-glitch/Projet-scrapping.git
cd Projet-scrapping
```

2. Créer un environnement virtuel :

```bash
python -m venv venv
```

3. Activer l’environnement virtuel :

* Windows :

```bash
venv\Scripts\activate
```

* Linux / Mac :

```bash
source venv/bin/activate
```

4. Installer les dépendances :

```bash
pip install requests beautifulsoup4 lxml pandas selenium
```

---

## ▶️ Utilisation

Lancer simplement le programme principal :

```bash
python main.py
```

Les résultats seront :

* affichés dans le terminal
* enregistrés dans le dossier `output/json`
* exportés sous forme de rapport HTML dans `output/html`


## 👨‍💻 Auteur

**Elie Ehoussou**
Étudiant en informatique (L2)
Projet académique et personnel de web scraping en Python.

---

