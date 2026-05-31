import pygame

class Objet:

    def __init__(self, image_fichier, position, taille=(50, 50)):
        # Charger l'image et la redimensionner
        self.image = pygame.image.load(image_fichier).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, taille)

        # Créer le rectangle et le placer à la bonne position
        self.rect = self.image.get_rect()
        self.rect.topleft = position

    def affiche(self, fenetre):
        # Afficher l'image sur la fenêtre
        fenetre.blit(self.image, self.rect)