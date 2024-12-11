# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
# Importation des fichiers secondaires
...


# === VARIABLES ET CONSTANTES ===
# Constantes
WIDTH,HEIGHT = 800,800  # Taille de la fenetre

# Variables
run = True    # Booleen permetant au jeu de tourner

# Creation de la fenetre
pg.init()
pg.display.set_caption("Rogue-like")
WIN = pg.display.set_mode((WIDTH,HEIGHT))


# =========================
# === BOUCLE PRINCIPALE ===
# =========================

while run :   # <-- Tant que run == True, le jeu continue de tourner
    for event in pg.event.get():
        if event.type == pg.QUIT :
            run = False
    
    pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant

pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
