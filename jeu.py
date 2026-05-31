import pygame
from pygame.locals import *
from Objet import Objet
from collections import deque
from random import randint

# Initialisation de pygame
pygame.init()
pygame.mixer.init()

# Chargement des sons
pygame.mixer.music.load("assets/son_back.mp3")
son_game_over = pygame.mixer.Sound("assets/game_over.mp3")
son_bonus     = pygame.mixer.Sound("assets/bonus.mp3")
son_mistake   = pygame.mixer.Sound("assets/mistake.mp3")

# Création de la fenêtre
fenetre = pygame.display.set_mode((700, 500))
pygame.display.set_caption("SpongeBob and Mr. Salta3 !")

# Polices (taille du texte)
police_grand  = pygame.font.SysFont("impact", 80)
police_titre  = pygame.font.SysFont("impact", 52)
police        = pygame.font.SysFont("impact", 38)
police_petit  = pygame.font.SysFont("impact", 26)
police_bouton = pygame.font.SysFont("impact", 34)

# Chargement des images
fond      = pygame.image.load("assets/back.jpg").convert()
fond      = pygame.transform.smoothscale(fond, (700, 500))

intro_bg  = pygame.image.load("assets/intro.jpg").convert()
intro_bg  = pygame.transform.smoothscale(intro_bg, (700, 500))

end_back  = pygame.image.load("assets/end_back.jpg").convert()
end_back  = pygame.transform.smoothscale(end_back, (700, 500))

sponge_img = pygame.image.load("assets/sponge.png").convert_alpha()
sponge_img = pygame.transform.smoothscale(sponge_img, (60, 60))

etoile_img = pygame.image.load("assets/etoile.png").convert_alpha()
etoile_img = pygame.transform.smoothscale(etoile_img, (36, 36))

# Étoile grise = vie perdue
etoile_vide_img = etoile_img.copy()
gris = pygame.Surface((36, 36), pygame.SRCALPHA)
gris.fill((80, 80, 80, 160))
etoile_vide_img.blit(gris, (0, 0))

# Boutons (x, y, largeur, hauteur)
btn_play      = pygame.Rect(200, 310, 140, 55)
btn_quit      = pygame.Rect(360, 310, 140, 55)
btn_go_replay = pygame.Rect(120, 360, 200, 60)
btn_go_quit   = pygame.Rect(380, 360, 200, 60)


try:
    with open("best_score.txt", "r") as f:
        best_score = int(f.read())
except:
    best_score = 0


continuer  = True
etat       = "intro"
score      = 0
vies       = 3
raison     = ""
spongeRect = None
mr         = None
historique = None
moneys     = []
obstacles  = []

horloge = pygame.time.Clock()


# Fonction : afficher un texte avec une ombre
def blit_texte(surface, pol, texte, couleur, centre):
    ombre = pol.render(texte, True, "black")
    rendu  = pol.render(texte, True, couleur)
    surface.blit(ombre, ombre.get_rect(center=(centre[0]+3, centre[1]+3)))
    surface.blit(rendu, rendu.get_rect(center=centre))


# Fonction : dessiner un bouton (change de couleur quand la souris est dessus)
def dessiner_bouton(surface, texte, rect, couleur, couleur_hover, souris):
    if rect.collidepoint(souris):
        c = couleur_hover
    else:
        c = couleur

    pygame.draw.rect(surface, "black", rect.move(4, 5), border_radius=18)
    pygame.draw.rect(surface, c,       rect,             border_radius=18)
    pygame.draw.rect(surface, "white", rect, width=2,    border_radius=18)

    rendu = police_bouton.render(texte, True, "white")
    surface.blit(rendu, rendu.get_rect(center=rect.center))


# Fonction : remettre le jeu à zéro
def init_jeu():
    global spongeRect, mr, historique, moneys, obstacles, score, vies, raison

    spongeRect        = sponge_img.get_rect()
    spongeRect.center = (350, 250)

    mr         = Objet("assets/mr.png", (70, 100), taille=(70, 70))
    historique = deque(maxlen=360)

    moneys    = [Objet("assets/money.png", (randint(20, 630), randint(80, 430)), taille=(40, 40)) for _ in range(2)]
    obstacles = [Objet("assets/obs.png",   (randint(20, 630), randint(80, 430)), taille=(45, 45)) for _ in range(2)]

    score  = 0
    vies   = 3
    raison = ""


# Boucle principale du jeu
while continuer:

    horloge.tick(60)
    souris = pygame.mouse.get_pos()

    # Gestion des événements
    for event in pygame.event.get():
        if event.type == QUIT:
            continuer = False

        if event.type == KEYDOWN and event.key == K_ESCAPE:
            continuer = False

        if event.type == MOUSEBUTTONDOWN and event.button == 1:
            if etat == "intro":
                if btn_play.collidepoint(souris):
                    init_jeu()
                    etat = "jeu"
                    pygame.mixer.music.play(-1)
                elif btn_quit.collidepoint(souris):
                    continuer = False

            elif etat == "gameover":
                if btn_go_replay.collidepoint(souris):
                    init_jeu()
                    etat = "jeu"
                    son_game_over.stop()
                    pygame.mixer.music.play(-1)
                elif btn_go_quit.collidepoint(souris):
                    continuer = False

    # ── Écran INTRO ──────────────────────────────────────────────────────────
    if etat == "intro":
        fenetre.blit(intro_bg, (0, 0))

        overlay = pygame.Surface((700, 500), pygame.SRCALPHA)
        overlay.fill((0, 10, 40, 120))
        fenetre.blit(overlay, (0, 0))

        blit_texte(fenetre, police_grand, "SpongeBob",        "yellow", (350, 150))
        blit_texte(fenetre, police_titre, "and Mr. Salta3 !", "cyan",   (350, 235))

        dessiner_bouton(fenetre, "PLAY", btn_play, "orange", "yellow", souris)
        dessiner_bouton(fenetre, "QUIT", btn_quit, "red",    "pink",   souris)

        pygame.display.update()
        continue

    
    if etat == "gameover":

        
        if score > best_score:
            best_score = score
            with open("best_score.txt", "w") as f:
                f.write(str(best_score))

        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()
            son_game_over.play()

        fenetre.blit(end_back, (0, 0))

        overlay = pygame.Surface((700, 500), pygame.SRCALPHA)
        overlay.fill((0, 10, 30, 140))
        fenetre.blit(overlay, (0, 0))

        blit_texte(fenetre, police_grand, "GAME OVER !",          "red",    (350, 100))
        blit_texte(fenetre, police,       raison,                  "cyan",   (350, 185))
        blit_texte(fenetre, police,       f"Score : {score}",      "yellow", (350, 235))
        blit_texte(fenetre, police,       f"Best  : {best_score}", "green",  (350, 285))

        dessiner_bouton(fenetre, "REPLAY", btn_go_replay, "orange", "yellow", souris)
        dessiner_bouton(fenetre, "QUIT",   btn_go_quit,   "red",    "pink",   souris)

        pygame.display.update()
        continue

    # ── Jeu principal ────────────────────────────────────────────────────────

    # Déplacement de SpongeBob avec les flèches
    touches = pygame.key.get_pressed()
    if touches[K_LEFT]  and spongeRect.left   > 0:   spongeRect.move_ip(-4, 0)
    if touches[K_RIGHT] and spongeRect.right  < 700:  spongeRect.move_ip( 4, 0)
    if touches[K_UP]    and spongeRect.top    > 60:   spongeRect.move_ip(0, -4)
    if touches[K_DOWN]  and spongeRect.bottom < 500:  spongeRect.move_ip(0,  4)

    # Mr. Krabs suit SpongeBob avec un peu de retard
    historique.append((spongeRect.centerx, spongeRect.centery))
    vitesse = 3
    if len(historique) >= 90:
        cx, cy = list(historique)[-90]
        if abs(cx - mr.rect.centerx) > vitesse:
            mr.rect.centerx += vitesse if cx > mr.rect.centerx else -vitesse
        if abs(cy - mr.rect.centery) > vitesse:
            mr.rect.centery += vitesse if cy > mr.rect.centery else -vitesse

    # Apparition de nouveaux objets de temps en temps
    if len(moneys) < 4 and randint(1, 120) == 1:
        moneys.append(Objet("assets/money.png", (randint(20, 630), randint(80, 430)), taille=(40, 40)))

    if len(obstacles) < 3 and randint(1, 100) == 1:
        obstacles.append(Objet("assets/obs.png", (randint(20, 630), randint(80, 430)), taille=(45, 45)))

    # Si SpongeBob touche un billet → +1 point
    for m in moneys[:]:
        if spongeRect.colliderect(m.rect):
            score += 1
            son_bonus.play()
            moneys.remove(m)
            moneys.append(Objet("assets/money.png", (randint(20, 630), randint(80, 430)), taille=(40, 40)))

    # Si SpongeBob touche un obstacle → -1 vie
    for o in obstacles[:]:
        if spongeRect.colliderect(o.rect):
            vies -= 1
            son_mistake.play()
            obstacles.remove(o)
            obstacles.append(Objet("assets/obs.png", (randint(20, 630), randint(80, 430)), taille=(45, 45)))
            if vies <= 0:
                etat   = "gameover"
                raison = "Aucune vie !"

    
    if spongeRect.colliderect(mr.rect):
        etat   = "gameover"
        raison = "Mr. Salta3 is the winner !"

    # Affichage du fond
    fenetre.blit(fond, (0, 0))

    # Bande HUD en haut
    hud = pygame.Surface((700, 60), pygame.SRCALPHA)
    hud.fill((0, 30, 80, 160))
    fenetre.blit(hud, (0, 0))
    pygame.draw.line(fenetre, "yellow", (0, 60), (700, 60), 3)

    blit_texte(fenetre, police,       f"Score : {score}",     "yellow", (90,  30))
    blit_texte(fenetre, police_petit, f"Best score : {best_score}", "green",  (350, 30))

    # Affichage des étoiles (vies)
    for i in range(3):
        if i < vies:
            fenetre.blit(etoile_img,      (650 - 50 - i * 44, 12))
        else:
            fenetre.blit(etoile_vide_img, (650 - 50 - i * 44, 12))

    # Affichage des objets et personnages
    for m in moneys:    m.affiche(fenetre)
    for o in obstacles: o.affiche(fenetre)
    mr.affiche(fenetre)
    fenetre.blit(sponge_img, spongeRect)

    pygame.display.update()

# Fermeture
pygame.quit()