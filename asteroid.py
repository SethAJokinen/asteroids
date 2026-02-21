import circleshape, constants, pygame, random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
       self.position += dt * self.velocity

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        random_angle = random.uniform(20, 50)
        new_angle = self.velocity.rotate(random_angle)
        second_new_angle = self.velocity.rotate(-random_angle)
        new_asteroid_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        asteroid_two = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
        asteroid_one.velocity = new_angle * 1.2
        asteroid_two.velocity = second_new_angle * 1.2
