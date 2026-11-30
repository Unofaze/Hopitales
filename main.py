import config
import game_map
import ecran_accueil
import pygame
import arrivée_patients


dragging = False
scene_en_cours = "menu"
hopital_manager = arrivée_patients.GestionnaireHospitalier(3000) # 3000 millisecondes = 3 secondes (temps entre l'arrivée de chaque patient)

game_map.charger_carte("hopital pour projet nsi/map complete.tmx")
game_map.charger_images_objets(["hopital pour projet nsi/bandages.png", "hopital pour projet nsi/sang.png", "hopital pour projet nsi/pisse.png"])

gameRunning = True
while gameRunning:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

        if scene_en_cours == "third_person":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 2:
                dragging = True

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 2:
                dragging = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game_map.gerer_clic_objet(event.pos)

            elif event.type == pygame.MOUSEMOTION and dragging:
                dx, dy = event.rel
                config.camera_x += dx
                config.camera_y += dy
                game_map.cameraLimit()

            elif event.type == pygame.MOUSEWHEEL:
                if event.y > 0:
                    config.zoom = min(config.ZOOM_MAX, round(config.zoom + config.ZOOM_PAS, 2))
                elif event.y < 0:
                    config.zoom = max(config.ZOOM_MIN, round(config.zoom - config.ZOOM_PAS, 2))

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    scene_en_cours = "first_person"

        elif scene_en_cours == "first_person":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    scene_en_cours = "third_person"
                    game_map.centrer_camera()
                elif event.key == pygame.K_a:
                    scene_en_cours = "ordi"

        elif scene_en_cours == "ordi":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    scene_en_cours = "first_person"

    if scene_en_cours == "menu":
        ecran_accueil.draw()
        if ecran_accueil.est_clique_play():
            scene_en_cours = "third_person"
            game_map.centrer_camera()

    elif scene_en_cours == "third_person":
        game_map.cameraLimit()
        config.screen.fill((0, 0, 0))
        game_map.draw()

    elif scene_en_cours == "first_person":
        config.screen.fill((0, 0, 0))
        hopital_manager.draw_salle_d_attente()

    elif scene_en_cours == "ordi":
        config.screen.fill((0, 0, 0))
        scene_en_cours = hopital_manager.draw_ordi(scene_en_cours)

    if scene_en_cours != "menu":
        hopital_manager.mettre_a_jour_accueil()
        hopital_manager.mettre_a_jour_soins()
        game_map.update_objets()
        game_map.draw_compteur_problemes()

    pygame.display.flip()

pygame.quit()