import random
import pygame


class Snake():
    def __init__(self, pos=(0,0), size=15, life=1000):
        self.body = [pos]
        self.size = size
        self.color = pygame.Color(0,255, 0)
        self.age = 0 # in milliseconds
        self.life = life # in milliseconds
        self.dead = False

    def draw(self, surface):
        for segment in self.body:
            pygame.draw.rect(surface, self.color, (segment[0], segment[1], self.size, self.size))


class Food():
    def __init__(self, pos=(0,0), size=15, life=1000):
            self.body = [pos]
            self.size = size
            self.color = pygame.Color(255,0, 0)
            self.age = 0 # in milliseconds
            self.life = life # in milliseconds
            self.dead = False

    def draw(self, surface):
            for segment in self.body:
                pygame.draw.rect(surface, self.color, (segment[0], segment[1], self.size, self.size))



def main():
    pygame.init()
    resolution = (500, 500)
    screen = pygame.display.set_mode(resolution)
    info = pygame.display.Info()
    # full_screen = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
    running = True
    snake_size = 15
    snake = Snake(pos = (random.randint(0, (resolution[0] - snake_size) // snake_size) * snake_size,
                        random.randint(0, (resolution[1] - snake_size) // snake_size) * snake_size))
    food = Food(pos = (random.randint(0, (resolution[0] - snake_size) // snake_size) * snake_size,
                        random.randint(0, (resolution[1] - snake_size) // snake_size) * snake_size))
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        snake.draw(screen)
        food.draw(screen)
        pygame.display.update()
    # if body[-1] == 


if __name__ == "__main__":
    main()