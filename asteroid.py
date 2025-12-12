import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape) :
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)
	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
	def update(self, dt):
		self.position += self.velocity * dt
	def split(self) :
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS :
			return
		else :
			log_event("asteroid_split")
			angle = random.uniform(20, 50)
			radius = self.radius - ASTEROID_MIN_RADIUS
			asteroid_split1 = Asteroid(self.position.x, self.position.y, radius)
			asteroid_split1.velocity = self.velocity.rotate(angle) * 1.2
			asteroid_split2 = Asteroid(self.position.x, self.position.y, radius)
			asteroid_split2.velocity = self.velocity.rotate(-angle) * 1.2
