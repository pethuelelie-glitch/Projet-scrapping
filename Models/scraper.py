from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from .produit import Produit
from .categorie import Categorie
import time

class ScrappeurAmazon:
    def __init__(self):
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        self.navigateur = webdriver.Chrome(options=options)

    def fermer(self):
        self.navigateur.quit()

    # --- avec limite ---
    def scraper_categorie_avec_limites(self, categorie: Categorie, limite: int, vue):
        self.navigateur.get(categorie.url)
        time.sleep(3)
        blocs = self.navigateur.find_elements(By.CSS_SELECTOR, "[data-component-type='s-search-result']")[:limite]
        total = len(blocs)
        for i, bloc in enumerate(blocs, start=1):
            produit = self._extraire_produit(bloc)
            if produit:
                categorie.ajouter_produit(produit)
            vue.afficher_progression(i, total)
        vue.afficher_statut(len(categorie.produits))

    # --- avec progression (sans limite) ---
    def scraper_categorie_avec_progression(self, categorie: Categorie, vue):
        self.navigateur.get(categorie.url)
        time.sleep(3)

        blocs = self.navigateur.find_elements(By.CSS_SELECTOR, "[data-component-type='s-search-result']")
        total = len(blocs)

        for i, bloc in enumerate(blocs, start=1):
            produit = self._extraire_produit(bloc)
            if produit:
                categorie.ajouter_produit(produit)
            vue.afficher_progression(i, total)

        vue.afficher_statut(len(categorie.produits))

    # --- extracteur commun ---
    def _extraire_produit(self, bloc) -> Produit:
        try:
            titre = bloc.find_element(By.CSS_SELECTOR, "h2 a span").text
        except NoSuchElementException:
            titre = "N/A"

        try:
            prix = bloc.find_element(By.CSS_SELECTOR, ".a-price-whole").text + "€"
        except NoSuchElementException:
            prix = "N/A"

        try:
            note = bloc.find_element(By.CSS_SELECTOR, ".a-icon-alt").get_attribute("innerHTML").split()[0]
        except NoSuchElementException:
            note = "N/A"

        try:
            nb_avis = bloc.find_element(By.CSS_SELECTOR, "a[href*='reviews'] span").text
        except NoSuchElementException:
            nb_avis = "0"

        try:
            url_prod = "https://www.amazon.fr" + bloc.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
        except NoSuchElementException:
            url_prod = "N/A"

        return Produit(titre, prix, note, nb_avis, url_prod)