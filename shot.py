
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS
import pygame

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)  # Assuming a radius of 2 for the shot


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)  
        
    def update(self, dt):
        self.position += self.velocity * dt