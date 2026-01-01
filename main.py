from Controllers.scraper_controller import ControleurPrincipal

if __name__ == "__main__":
    ctrl = ControleurPrincipal()
    while True:
        ctrl.demarrer()
        if not ctrl.vue_terminal.demander_rejouer():
            print(" Fin du programme. À bientôt vieux père Elie !")
            break