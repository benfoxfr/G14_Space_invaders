from pygame.event import Event
from entities.entity import Entity
import pygame


class Hero(Entity):

    def __init__(self, position: list[int], position_change: list[int], sprite: str):
        """
        Initialise les paramètres de la classe Héro
        """
        super().__init__(position, sprite, position_change)

    def move_limits(self, limitation=736) -> None:
        """
        Garde le héro dans le cadre du jeu lors de son déplacement  (appel à la fonction move)

        :param limitation: la limite max en position X du cadre du jeu
        """
        self.position[self.X] += self.position_change[self.X]
        if self.position[self.X] <= 0:
            self.position[self.X] = 0
        elif self.position[self.X] >= limitation:
            self.position[self.X] = limitation

    def move(self, speed=6) -> None:
        """
        Déplace le héro dans le cadre du jeu

        :param speed: la vitesse par défaut qui est 5 d'une instance Hero
        """
        # La gestion des touches utilisateurs pour se déplacer
        keys = pygame.key.get_pressed()
        move_x = 0

        if keys[pygame.K_LEFT]:
            move_x -= speed
        if keys[pygame.K_RIGHT]:
            move_x += speed

        self.position_change[self.X] = move_x
