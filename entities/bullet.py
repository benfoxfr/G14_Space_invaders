import pygame
from pygame import mixer
from pygame.event import Event
from pygame.surface import SurfaceType
from entities.entity import Entity
import math


class Bullet(Entity):

    def __init__(self, position: list[int], sprite: str, position_change: list[int], state: str):
        """
        Initialisation des variables intiales du projet
        """
        super().__init__(position, sprite, position_change)
        self.state = state

    def get_state(self) -> str:
        """
        Accesseur de la variable d'instance state
        """

        return self.state

    def set_state(self, new_state: str) -> None:
        """
        Changer la variable d'instance state à new_state

        : param new_state: le nouvel état assigné à l'instance Bullet
        """

        self.state = new_state

    def shoot(self, event: Event, sound: str) -> None:
        """
        Tire des bullets lorsque le joueur appuye sur la touche ESPACE

        :param sound: le son lorsque le héro tire
        :param event:  une action réalisé par le joueur
        """

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if self.state == "ready":
                bullet_sound = mixer.Sound(sound)
                bullet_sound.set_volume(0.4)
                bullet_sound.play()
                self.state = "fire"

    def move(self, screen: SurfaceType, pos_hero: list[int]) -> None:
        """
        Permet à l'instance bullet de se déplacer dans le jeu

        :param screen: l'objet écran qui va permettre d'affiche l'image de l'instance Bullet
        :param pos_hero: Position X et Y du héro
        """
        if self.get_position[self.Y] <= 0:
            self.get_position[self.Y] = pos_hero[self.Y]
            self.state = 'ready'
        elif self.state == "fire":
            self.position[self.X] = pos_hero[self.X]
            screen.blit(self.load_sprite, (self.get_position[self.X] + 16, self.get_position[self.Y] - 16))
            self.get_position[self.Y] -= self.get_position_change[self.Y]

    def is_collision(self, pos: list[int], seuil_collision=40) -> bool:
        """
        Détermine s'il y a une collision entre un autre joueur que le héro et un projectile (bullet dans ce cas-ci)

        :param seuil_collision: le seuil de la collision qui est mis à 27 par défaut
        :param pos: la position de l'autre joueur
        :return: True ssi la distance euclidienne entre les coordonnées du projectile et ceux de l'autre joueur est strictement inférieure à 27
        """
        return math.sqrt(math.pow(pos[self.X] - self.position[self.X], 2)
                         + (math.pow(pos[self.Y] - self.position[self.Y], 2))) < seuil_collision
