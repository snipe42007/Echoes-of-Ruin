import tkinter as tk
import laby


# création d'un labyrinthe avec la classe du sujet de BAC
laby1=laby.Labyrinthe(25, 50) # On peut régler la taille du labyrinthe ici !!!!!!!

######################  création d'un canvas à partir du labyrinthe  ############################
fen=tk.Tk()
# titre de la fenetre
fen.title("mon PacMan")
# empeche la modification de la taille de la fenêtre
fen.resizable(width=False, height=False)
# dimension d'une case
dim=30
# marge autour du labyrinthe
marge=5

# initialisation de la taille et couleur de la zone de jeu
can=tk.Canvas(fen, width=laby1.longueur*dim+2*marge, height=laby1.hauteur*dim+2*marge, bg="dark blue")
can.pack()

###################### création des cellules du labyrinthe dans le canvas #############################


def tracer_cellule(cel, i, j, canvas):
    """
    permet de tracer les murs d'une cellule à la ligne i colonne j dans le canvas
    """
    for cle,valeur in cel.murs.items():
        if valeur:
            if cle == 'N':
                canvas.create_line(marge+j*dim, marge+i*dim, marge+(j+1)*dim, marge+i*dim, width=5, fill="black")
            if cle == 'S':
                canvas.create_line(marge+j*dim, marge+(i+1)*dim, marge+(j+1)*dim, marge+(i+1)*dim, width=5, fill="black")
            if cle == 'O':
                canvas.create_line(marge+j*dim, marge+i*dim, marge+j*dim, marge+(i+1)*dim, width=5, fill="black")
            if cle == 'E':
                canvas.create_line(marge+(j+1)*dim, marge+i*dim, marge+(j+1)*dim, marge+(i+1)*dim, width=5, fill="black")


def tracer_labyrinthe(labyrinthe,canvas):
    """
    permet de tracer toutes les cellules du labyrinthe dans le canvas
    """
    for i in range(labyrinthe.hauteur):
        for j in range(labyrinthe.longueur):
            tracer_cellule(labyrinthe.grille[i][j], i, j, canvas)

###################### Déplacements de Pacman #############################

def avancer(b1 , b2 , objet ):
    #procédure d'avancement
    global x1 , y1 , largeur , hauteur , ouvre
    ouvre = ouvre + 1
    # Pour ouvrir et fermer la bouche de Pacman et l'orienter dans le bon sens
    if b1 < 0 :
        can.itemconfigure( objet[0], start = 195 )    
    if b1 > 0 :
        can.itemconfigure( objet[0], start = 25 )
    if ouvre % 2 == 0 :
        can.itemconfigure( objet[0], extent = 305 )
    else :
        can.itemconfigure( objet[0], extent = 355 )
        
    # La gestion des colisions avec les murs est à faire
    can.move(objet[0], b1 , b2 )
    can.move(objet[1], b1 , b2 )

def touche(event,distance,objet):
    #code reçoit  le n° de la touche
    code = event.keycode
    if code == 38 :    # Up
        avancer(0,-distance,objet)
    elif code == 40 : # Down
        avancer(0,distance,objet)
    elif code == 37 :   #Left
        avancer(-distance,0,objet)
    elif code == 39 :   #Right
        avancer(distance,0,objet) 

# appel de la méthode du sujet de BAC pour la création du labyrinthe avec la méthode diviser pour régner
laby1.creer_labyrinthe(0, 0, laby1.hauteur, laby1.longueur)

#appel de la fonction permettant de tracer le labyrinthe
tracer_labyrinthe(laby1, can)

can.create_text (1450 , 730 , text = 'Sortie' , fill = 'red' , font = "arial 25 bold" )
distance = 30
ouvre = 0
largeur , hauteur = 1550 , 800

# Création de l'objet Pacman
objet1 = can.create_arc( 5+marge , 5+marge , 25+marge , 25+marge , fill = "orange" , outline = "red" , start = 25 , extent = 305 )
objet2 = can.create_oval( 12+marge , 8+marge , 17+marge , 13+marge , fill = "green" , outline = "green" )
objet =[objet1,objet2]
fen.bind_all('<Key>', lambda event : touche ( event , distance , objet ))

fen.mainloop()