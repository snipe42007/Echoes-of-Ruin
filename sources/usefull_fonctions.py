# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

# === INIT PYGAME ===
pg.init()


# =================
# === FONCTIONS ===
# ================= 

def image_loader(path:str):
    """Permet d'importer des images"""
    return pg.image.load(path).convert_alpha()