import random
import pygame
import pytmx
import config

# Cases (tuile_x, tuile_y) où les objets ont le droit d'apparaître
# Adapte les bornes range(x_debut, x_fin) et range(y_debut, y_fin) à ta carte
TUILES_AUTORISEES = []
for ty in range(5, 8):
    TUILES_AUTORISEES.append([8, ty])
    TUILES_AUTORISEES.append([12, ty])
TUILES_AUTORISEES.append([10, 8])


# Chaque image affichée est stockée sous la forme : [tuile_x, tuile_y, image_pygame]
images_affichees = []
images_objets = []

# Délai entre deux apparitions (en millisecondes)
delai_apparition_ms = 10000
dernier_ajout_ms = pygame.time.get_ticks()


def charger_carte(chemin_tmx):
    global carte_tmx, largeur_carte, hauteur_carte
    carte_tmx = pytmx.load_pygame(chemin_tmx)
    largeur_carte = carte_tmx.width * carte_tmx.tilewidth
    hauteur_carte = carte_tmx.height * carte_tmx.tileheight


def charger_images_objets(chemins_3_images):
    global images_objets
    images_objets = []
    for chemin in chemins_3_images:
        img = pygame.image.load(chemin).convert_alpha()
        images_objets.append(img)


def set_delai_apparition_ms(nouveau_delai):
    global delai_apparition_ms
    delai_apparition_ms = nouveau_delai


def cases_disponibles():
    libres = []
    for case in TUILES_AUTORISEES:
        tx = case[0]
        ty = case[1]
        occupee = False

        for img in images_affichees:
            if img[0] == tx and img[1] == ty:
                occupee = True

        if not occupee:
            libres.append([tx, ty])

    return libres


def faire_apparaitre_objet():
    if len(images_objets) == 0:
        return False

    libres = cases_disponibles()
    if len(libres) == 0:
        return False

    case_choisie = random.choice(libres)
    image_choisie = random.choice(images_objets)
    images_affichees.append([case_choisie[0], case_choisie[1], image_choisie])
    return True


def update_objets(maintenant_ms=None):
    global dernier_ajout_ms

    if maintenant_ms == None:
        maintenant_ms = pygame.time.get_ticks()

    # S'il n'y a plus de place libre, on met à jour le chronomètre et on n'ajoute rien
    if len(cases_disponibles()) == 0:
        dernier_ajout_ms = maintenant_ms
        return

    if maintenant_ms - dernier_ajout_ms >= delai_apparition_ms:
        faire_apparaitre_objet()
        dernier_ajout_ms = maintenant_ms


def rect_ecran_objet(tx, ty):
    tw = max(1, round(carte_tmx.tilewidth * config.zoom))
    th = max(1, round(carte_tmx.tileheight * config.zoom))
    pos_x = round(tx * carte_tmx.tilewidth * config.zoom + config.camera_x)
    pos_y = round(ty * carte_tmx.tileheight * config.zoom + config.camera_y)
    return pygame.Rect(pos_x, pos_y, tw, th)


def gerer_clic_objet(pos_souris):
    for img in list(images_affichees):
        rect = rect_ecran_objet(img[0], img[1])
        if rect.collidepoint(pos_souris):
            images_affichees.remove(img)


def draw():
    taille_tuile_x = max(1, round(carte_tmx.tilewidth * config.zoom))
    taille_tuile_y = max(1, round(carte_tmx.tileheight * config.zoom))

    for calque in carte_tmx.layers:
        for x, y, gid in calque:
            image_tuile = carte_tmx.get_tile_image_by_gid(gid)
            if image_tuile != None:
                pos_x = round(x * carte_tmx.tilewidth * config.zoom + config.camera_x)
                pos_y = round(y * carte_tmx.tileheight * config.zoom + config.camera_y)
                tuile_zoom = pygame.transform.scale(image_tuile, (taille_tuile_x, taille_tuile_y))
                config.screen.blit(tuile_zoom, (pos_x, pos_y))

    for img in images_affichees:
        rect = rect_ecran_objet(img[0], img[1])
        image_zoom = pygame.transform.scale(img[2], (rect.width, rect.height))
        config.screen.blit(image_zoom, rect.topleft)

def draw_compteur_problemes():
    nb_problemes = len(images_affichees)
    if nb_problemes > 0:
        police = pygame.font.SysFont("arial", 32)
        texte = f"Problèmes : {nb_problemes}"
        surface_texte = police.render(texte, True, (255, 0, 0))

        x = 15
        y = config.screen_height - surface_texte.get_height() - 15

        config.screen.blit(surface_texte, (x, y))


def centrer_camera():
    largeur_totale_zoom = round(largeur_carte * config.zoom)
    hauteur_totale_zoom = round(hauteur_carte * config.zoom)

    config.camera_x = (config.screen_width - largeur_totale_zoom) // 2
    config.camera_y = (config.screen_height - hauteur_totale_zoom) // 2
    cameraLimit()


def cameraLimit():
    largeur_totale_zoom = round(largeur_carte * config.zoom)
    hauteur_totale_zoom = round(hauteur_carte * config.zoom)

    if largeur_totale_zoom <= config.screen_width:
        config.camera_x = (config.screen_width - largeur_totale_zoom) // 2
    else:
        min_x = config.screen_width - largeur_totale_zoom
        if config.camera_x > 0:
            config.camera_x = 0
        if config.camera_x < min_x:
            config.camera_x = min_x

    if hauteur_totale_zoom <= config.screen_height:
        config.camera_y = (config.screen_height - hauteur_totale_zoom) // 2
    else:
        min_y = config.screen_height - hauteur_totale_zoom
        if config.camera_y > 0:
            config.camera_y = 0
        if config.camera_y < min_y:
            config.camera_y = min_y