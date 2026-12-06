import random
import pygame

class Snake():
    def __init__(self, choices, pos=(0,0), size=20, life=1000):
        self.body = [pos]
        self.size = size
        self.color = pygame.Color(0,255, 0)
        self.age = 0
        self.life = life 
        self.dead = False
        self.speed = 20
        creatures = {"snake":pygame.image.load("assets/Snake.png"), "eel":pygame.image.load("assets/Eel.png"),
                    "worm":pygame.image.load("assets/Worm.png")}
        self.choices = creatures[choices]
       

    def draw(self, surface):
        rotated = pygame.transform.rotate(self.choices, self.direction)
        if self.direction == "up":
            rotated = pygame.transform.rotate(self.choices, 90)
        elif self.direction == "right":
            rotated = pygame.transform.rotate(self.choices, 180)
        elif self.direction == "down":
            rotated = pygame.transform.rotate(self.choices, 270)
        elif self.direction == "left":
            rotated = pygame.transform.rotate(self.choices, 360) 
        for segment in self.body:
            surface.blit(source=rotated, dest=segment)


    def movement(self, direction, food):
        self.direction = direction
        if direction == "left":
            self.body.insert(0, (self.body[0][0]-20, self.body[0][1]))
            print(self.body)
        elif direction == "right":
            self.body.insert(0, (self.body[0][0]+20, self.body[0][1]))
            print(self.body)      
        elif direction == "up":
            self.body.insert(0, (self.body[0][0], self.body[0][1]-20))            
            print(self.body)
        elif direction == "down":
            self.body.insert(0, (self.body[0][0], self.body[0][1]+20))
            print(self.body)
        if self.body[0] == food.body[0]:
            pass
        if not self.body[0] == food.body[0]:
            self.body.pop()
        print(self.body)
class Food():
    def __init__(self, pos=(0,0), size=20, life=1000):
            self.body = [pos]
            self.size = size
            self.color = pygame.Color(255,0, 0)
            self.age = 0 
            self.life = life 
            self.dead = False
        
    def draw(self, surface):
            for segment in self.body:
                pygame.draw.rect(surface, self.color, (segment[0], segment[1], self.size, self.size))

    def respawn(self, resolution):
        self.body = [(random.randint(0, (resolution[0] - self.size) // self.size) * self.size,
                        random.randint(0, (resolution[1] - self.size) // self.size) * self.size)]

def main():
    pygame.init()
    resolution = (500, 500)
    screen = pygame.display.set_mode(resolution)
    info = pygame.display.Info()
    print("Creatures:\nSnake\nEel\nWorm")
    choice = input("Choose Your Creature! ").lower()
    creature = Snake(choices=choice)
    print(choice)
    running = True
    snake_size = 20
    creatures = Snake(choice, pos = (random.randint(0, (resolution[0] - snake_size) // snake_size) * snake_size,
                        random.randint(0, (resolution[1] - snake_size) // snake_size) * snake_size))
    food = Food(pos = (random.randint(0, (resolution[0] - snake_size) // snake_size) * snake_size,
                        random.randint(0, (resolution[1] - snake_size) // snake_size) * snake_size))
    clock = pygame.time.Clock()
    direction = ""
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    direction = "left"
                if event.key == pygame.K_RIGHT:
                    direction = "right"
                if event.key == pygame.K_UP:
                    direction = "up"
                if event.key == pygame.K_DOWN:
                    direction = "down"
        clock.tick(10)
        creatures.movement(direction, food)
        print(creatures.body)
        if creatures.body[0][0] < 0 or creatures.body[0][0] >= 481:
            creatures.dead = True
            running = False
        if creatures.body[0][1] < 0 or creatures.body[0][1] >= 481:
            creatures.dead = True
            running = False
        for segment in creatures.body[1:]:
                if creatures.body[0] == segment:
                    creatures.dead = True
                    running = False
        screen.fill((0,0,0))
        creatures.draw(screen)
        food.draw(screen)
        if creatures.body[0] == food.body[0]:
            food.respawn(resolution)
        creatures.body[0][1] 
        pygame.display.update()


if __name__ == "__main__":
    main()