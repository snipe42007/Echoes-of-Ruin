# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


# === FONCTIONS === 
def image_loader(path:str) -> pg.Surface:  
    """Permet d'importer des images"""
    return pg.image.load(path).convert_alpha()
