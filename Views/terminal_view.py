from colorama import init, Fore, Style
init(autoreset=True)

class VueTerminal:
    def demander_choix(self):
        print(Fore.CYAN + "\n=== Scrappeur Amazon ===")
        print(Fore.GREEN + "1 → Scraper la catégorie par défaut")
        print(Fore.YELLOW + "2 → Scraper toutes les catégories")
        print(Fore.MAGENTA + "3 → Scraper une catégorie personnalisée")
        print(Fore.BLUE + "4 → Afficher le dernier rapport")
        print(Fore.WHITE + "5 → Ouvrir le dernier rapport HTML")
        return input(Fore.WHITE + "Choisis une option (1-5) : ").strip()

    def demander_rejouer(self):
        rep = input(Fore.WHITE + "\nVeux-tu faire une autre action ? (o/n) : ").strip().lower()
        return rep == "o"

    def demander_categorie_personnalisee(self):
        nom = input(Fore.WHITE + "Nom de la catégorie : ").strip()
        url = input(Fore.WHITE + "URL Amazon de la catégorie : ").strip()
        return nom, url

    def demander_params_multi_scrap(self):
        print(Fore.YELLOW + "\n=== Scraping multi-catégories ===")
        nb_categories = int(input("Combien de catégories à scraper ? "))
        nb_pages = int(input("Combien de pages par catégorie ? "))
        nb_produits = int(input("Combien de produits par page ? "))
        return nb_categories, nb_pages, nb_produits

    def afficher_titre_categorie(self, nom: str):
        print(Fore.CYAN + f"\n Scraping de la catégorie : {nom}")

    def afficher_progression(self, actuel: int, total: int):
        pourcent = int(100 * actuel / total) if total else 0
        barre = "█" * (pourcent // 5) + "-" * (20 - pourcent // 5)
        print(f"\r|{barre}| {pourcent}% ({actuel}/{total})", end="", flush=True)

    def afficher_statut(self, nombre: int):
        print(Fore.GREEN + f"\n✅ Produits scrapés : {nombre}")

    def afficher_rapport(self, json_path: str, html_path: str):
        print(Fore.GREEN + f"\n Dernier JSON : {json_path}")
        print(Fore.BLUE + f" Dernier HTML : {html_path}")

    def non_implante(self):
        print(Fore.RED + "Cette fonctionnalité n'est pas encore implémentée.")

    def choix_invalide(self):
        print(Fore.RED + "Choix invalide.")

    def termine(self, nom: str):
        print(Fore.GREEN + f"\n✅ Scraping terminé pour la catégorie : {nom}")
        print(Fore.CYAN + "Fichiers JSON et HTML générés dans le dossier 'output/'.")

    def termine_multi(self, nb: int):
        print(Fore.GREEN + f"\n✅ Scraping terminé pour {nb} catégories.")
        print(Fore.CYAN + "Fichiers JSON et HTML générés dans le dossier 'output/'.")