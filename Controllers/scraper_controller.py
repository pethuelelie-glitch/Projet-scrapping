from Models.scraper import ScrappeurAmazon
from Models.categorie import Categorie
from Views.terminal_view import VueTerminal
from Views.reporter_view import VueRapport
import time
from selenium.webdriver.common.by import By

class ControleurPrincipal:
    def __init__(self):
        self.vue_terminal = VueTerminal()
        self.vue_rapport = VueRapport()

    def demarrer(self):
        choix = self.vue_terminal.demander_choix()

        if choix == "1":
            url = "https://www.amazon.com/s?k=electronics"
            categorie = Categorie("Catégorie par défaut", url)
            self.scrapper_avec_progression(categorie)

        elif choix == "2":
            self.scraper_toutes_categories()

        elif choix == "3":
            nom, url = self.vue_terminal.demander_categorie_personnalisee()
            categorie = Categorie(nom, url)
            self.scrapper_avec_progression(categorie)

        elif choix == "4":
            json_path, html_path = self.vue_rapport.afficher_rapport()
            if json_path and html_path:
                self.vue_terminal.afficher_rapport(json_path, html_path)
            else:
                print("Aucun rapport trouvé.")
            return

        elif choix == "5":
            self.vue_rapport.ouvrir_dernier_html()
            return

        else:
            self.vue_terminal.choix_invalide()
            return

        self.vue_rapport.enregistrer_json(categorie)
        self.vue_rapport.generer_rapport_html(categorie)
        self.vue_terminal.termine(categorie.nom)

    def scrapper_avec_progression(self, categorie: Categorie):
        scrappeur = ScrappeurAmazon()
        scrappeur.scraper_categorie_avec_progression(categorie, self.vue_terminal)
        scrappeur.fermer()

    def scrapper_avec_limites(self, categorie: Categorie, limite: int):
        scrappeur = ScrappeurAmazon()
        scrappeur.scraper_categorie_avec_limites(categorie, limite, self.vue_terminal)
        scrappeur.fermer()

    def scraper_toutes_categories(self):
        nb_cat, nb_pages, nb_produits = self.vue_terminal.demander_params_multi_scrap()
        categories = self.recuperer_categories_amazon(nb_cat)
        for cat in categories:
            self.vue_terminal.afficher_titre_categorie(cat.nom)
            for page in range(1, nb_pages + 1):
                url_page = f"{cat.url}&page={page}"
                cat_page = Categorie(f"{cat.nom} (page {page})", url_page)
                self.scrapper_avec_limites(cat_page, nb_produits)
                cat.produits.extend(cat_page.produits)
            self.vue_rapport.enregistrer_json(cat)
            self.vue_rapport.generer_rapport_html(cat)
        self.vue_terminal.termine_multi(nb_cat)

    def recuperer_categories_amazon(self, nb: int) -> list[Categorie]:
        temp = ScrappeurAmazon()
        temp.navigateur.get("https://www.amazon.fr")
        time.sleep(2)
        liens = temp.navigateur.find_elements(By.CSS_SELECTOR, "a[href*='s?k=']")[:nb]
        categories = [
            Categorie(
                l.text.strip() or f"Catégorie {i+1}",
                l.get_attribute("href")
            )
            for i, l in enumerate(liens)
        ]
        temp.fermer()
        return categories