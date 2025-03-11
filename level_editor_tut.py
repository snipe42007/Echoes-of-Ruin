import pygame as pg
import button
import csv
import os

# === INIT PG ===
pg.init()

clock = pg.time.Clock()
FPS = 60
info_object = pg.display.Info()

WIDTH,HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre

# Fenêtre du jeu
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 640
LOWER_MARGIN = 200
SIDE_MARGIN = 600

#screen = pg.display.set_mode((SCREEN_WIDTH + SIDE_MARGIN, SCREEN_HEIGHT + LOWER_MARGIN))
screen = pg.display.set_mode((WIDTH,HEIGHT),flags=pg.FULLSCREEN,vsync=1)
pg.display.set_caption('Room editor')


# Définition des variables du jeu
ROWS = 32
MAX_COLS = 244
TILE_SIZE = HEIGHT // ROWS
room = 0
current_tile = 0
scroll_left = False
scroll_right = False
scroll = 0
scroll_speed = 1

# recupère le nom des fichiers dans un folder
def get_files_in_directory(directory:str):
    if not os.path.exists(directory):
        raise ValueError(f"Le dossier {directory} n'existe pas.")
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    return files

# inicialisation de la varible TILE_TYPES
folder='tile_dungeon'
TILE_TYPES = get_files_in_directory(f'img/{folder}')

# Charger les images
pine1_img = pg.image.load(r'img\Background\pine1.png').convert_alpha()
pine2_img = pg.image.load(r'img\Background\pine2.png').convert_alpha()
mountain_img = pg.image.load(r'img\Background\mountain.png').convert_alpha()
sky_img = pg.image.load(r'img\Background\sky_cloud.png').convert_alpha()

# Stocker les tuiles dans une liste
img_list = []
for x in TILE_TYPES:
	img = pg.image.load(f'img/{folder}/{x}').convert_alpha()
	img = pg.transform.scale(img, (TILE_SIZE, TILE_SIZE))
	img_list.append(img)

save_img = pg.image.load(r'img\save_btn.png').convert_alpha()
load_img = pg.image.load(r'img\load_btn.png').convert_alpha()


# Définition des couleurs
rgb_gray_nb=32
GRAY = (rgb_gray_nb, rgb_gray_nb, rgb_gray_nb)
WHITE = (255, 255, 255)
RED = (200, 25, 25)

# Définition de la police
font = pg.font.SysFont('Futura', 30)

# Créer une liste vide pour le niveau
world_data = []
for row in range(ROWS):
	r = [-1] * MAX_COLS
	world_data.append(r)

# Fonction pour afficher du texte à l'écran
def draw_text(text, font, text_col, x, y):
	img = font.render(text, True, text_col)
	screen.blit(img, (x, y))


# Créer une fonction pour dessiner l'arrière-plan
def draw_bg():
	screen.fill(GRAY)
	width = sky_img.get_width()
	for x in range(4):
		screen.blit(sky_img, ((x * width) - scroll * 0.5, 0))
		screen.blit(mountain_img, ((x * width) - scroll * 0.6, HEIGHT - mountain_img.get_height() - 400))
		screen.blit(pine1_img, ((x * width) - scroll * 0.7, HEIGHT - pine1_img.get_height() - 250))
		screen.blit(pine2_img, ((x * width) - scroll * 0.8, HEIGHT - pine2_img.get_height()-75))


# Dessiner la grille
def draw_grid():
	# Lignes verticales
	for c in range(MAX_COLS + 1):
		pg.draw.line(screen, WHITE, (c * TILE_SIZE - scroll, 0), (c * TILE_SIZE - scroll, HEIGHT-LOWER_MARGIN))
	# Lignes horizontales
	for c in range(ROWS + 1):
		pg.draw.line(screen, WHITE, (0, c * TILE_SIZE), (WIDTH-SIDE_MARGIN, c * TILE_SIZE))


# Fonction pour dessiner les tuiles du monde
def draw_world():
	for y, row in enumerate(world_data):
		for x, tile in enumerate(row):
			if tile >= 0:
				screen.blit(img_list[tile], (x * TILE_SIZE - scroll, y * TILE_SIZE))


# Créer des boutons PS:width des save et load button 80px
save_button = button.Button(WIDTH // 2 -160, HEIGHT//2 + LOWER_MARGIN + HEIGHT//3, save_img, 1)
load_button = button.Button(WIDTH // 2 + 80, HEIGHT//2 + LOWER_MARGIN + HEIGHT//3, load_img, 1)

# Créer une liste de boutons
button_list = []
button_col = 0
button_row = 0
for i in range(len(img_list)):
	tile_button = button.Button(WIDTH + (75 * button_col)-600, 75 * button_row + 50, img_list[i], 1)
	button_list.append(tile_button)
	button_col += 1
	if button_col == 6: #nb de colonne
		button_row += 1
		button_col = 0

# change de display
def change_display(WIDTH, HEIGHT, is_window_fullscreen: bool):
    global screen
    if is_window_fullscreen:
        screen = pg.display.set_mode((WIDTH, HEIGHT - 60), flags=pg.RESIZABLE, vsync=1)
    else:
        screen = pg.display.set_mode((WIDTH, HEIGHT), flags=pg.FULLSCREEN, vsync=1)

run = True
while run:

	clock.tick(FPS)

	draw_bg()
	draw_grid()
	draw_world()

	draw_text(f'Niveau: {room}', font, WHITE, 10, SCREEN_HEIGHT + LOWER_MARGIN - 90)
	draw_text('Appuyez sur HAUT ou BAS pour changer de niveau', font, WHITE, 10, SCREEN_HEIGHT + LOWER_MARGIN - 60)

	# Sauvegarder et charger les données
	if save_button.draw(screen):
		# Sauvegarder les données du niveau
		with open(f'rooms{room}_data.csv', 'w', newline='') as csvfile:
			writer = csv.writer(csvfile, delimiter = ',')
			for row in world_data:
				writer.writerow(row)
	if load_button.draw(screen):
		# Charger les données du niveau
		# Réinitialiser le défilement au début du niveau
		scroll = 0
		with open(f'rooms{room}_data.csv', newline='') as csvfile:
			reader = csv.reader(csvfile, delimiter = ',')
			for x, row in enumerate(reader):
				for y, tile in enumerate(row):
					world_data[x][y] = int(tile)

	# Dessiner l'espace pour la sélection des tuilles (l'espace à droite)
	pg.draw.rect(screen, GRAY, (WIDTH-SIDE_MARGIN-TILE_SIZE, 0, WIDTH,HEIGHT))
 
	# Dessiner l'espace pour boutons/mots (l'espace en bas)
	pg.draw.rect(screen, GRAY, (0, HEIGHT-LOWER_MARGIN, WIDTH, LOWER_MARGIN))
 
	# Choisir une tuile
	button_count = 0
	for button_count, i in enumerate(button_list):
		if i.draw(screen):
			current_tile = button_count

	# Surligner la tuile sélectionnée
	pg.draw.rect(screen, RED, button_list[current_tile].rect, 3)

	# Faire défiler la carte
	if scroll_left == True and scroll > 0:
		scroll -= 5 * scroll_speed
	if scroll_right == True and scroll < (MAX_COLS * TILE_SIZE) - WIDTH:
		scroll += 5 * scroll_speed

	# Ajouter de nouvelles tuiles à l'écran
	# Obtenir la position de la souris
	pos = pg.mouse.get_pos()
	pos_x = (pos[0] + scroll) // TILE_SIZE
	pos_y = pos[1] // TILE_SIZE

	# Vérifier que les coordonnées sont dans la zone des tuiles
	if pos[0] < WIDTH-SIDE_MARGIN-TILE_SIZE and pos[1] < HEIGHT-LOWER_MARGIN:
		# Mettre à jour la valeur de la tuile
		if pg.mouse.get_pressed()[0] == 1:
			if world_data[pos_y][pos_x] != current_tile:
				world_data[pos_y][pos_x] = current_tile
		if pg.mouse.get_pressed()[2] == 1:
			world_data[pos_y][pos_x] = -1


	for event in pg.event.get():
		if event.type == pg.QUIT:
			run = False

		# Appuis clavier
		if event.type == pg.KEYDOWN:
			if event.key == pg.K_UP:
				room += 1
			if event.key == pg.K_DOWN and room > 0:
				room -= 1
			if event.key == pg.K_LEFT:
				scroll_left = True
			if event.key == pg.K_RIGHT:
				scroll_right = True
			if event.key == pg.K_RSHIFT:
				scroll_speed = 5


		if event.type == pg.KEYUP:
			if event.key == pg.K_LEFT:
				scroll_left = False
			if event.key == pg.K_RIGHT:
				scroll_right = False
			if event.key == pg.K_RSHIFT:
				scroll_speed = 1


	pg.display.update()

pg.quit()