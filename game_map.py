import pygame
import pytmx
import config


def charger_carte(chemin_tmx):
    global carte_tmx, largeur_carte, hauteur_carte
    carte_tmx = pytmx.load_pygame(chemin_tmx)
    largeur_carte = carte_tmx.width * carte_tmx.tilewidth
    hauteur_carte = carte_tmx.height * carte_tmx.tileheight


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