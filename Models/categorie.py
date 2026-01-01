from typing import List
from .produit import Produit

class Categorie:
    def __init__(self, nom: str, url: str):
        self.nom = nom
        self.url = url
        self.produits: List[Produit] = []

    def ajouter_produit(self, produit: Produit):
        self.produits.append(produit)

    def vers_dict(self):
        return {
            "nom": self.nom,
            "url": self.url,
            "produits": [p.vers_dict() for p in self.produits]
        }