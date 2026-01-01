class Produit:
    def __init__(self, titre: str, prix: str, note: str, nb_avis: str, url: str):
        self.titre = titre
        self.prix = prix
        self.note = note
        self.nb_avis = nb_avis
        self.url = url

    def vers_dict(self):
        return {
            "titre": self.titre,
            "prix": self.prix,
            "note": self.note,
            "nb_avis": self.nb_avis,
            "url": self.url
        }