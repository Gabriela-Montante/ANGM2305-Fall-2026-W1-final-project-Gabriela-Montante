import random
import pygame

class Creature():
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
        rotated = self.choices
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
        if direction != "":
            if direction == "left":
                self.body.insert(0, (self.body[0][0]-20, self.body[0][1]))
            elif direction == "right":
                self.body.insert(0, (self.body[0][0]+20, self.body[0][1]))
            elif direction == "up":
                self.body.insert(0, (self.body[0][0], self.body[0][1]-20))            
            elif direction == "down":
                self.body.insert(0, (self.body[0][0], self.body[0][1]+20))
            if not self.body[0] == food.body[0]:
                self.body.pop()
class Food():
    def __init__(self, color, pos=(0,0), size=20, life=1000):
            self.body = [pos]
            self.size = size
            self.color = color
            self.age = 0 
            self.life = life 
            self.dead = False
        
    def draw(self, surface):
            for segment in self.body:
                pygame.draw.rect(surface, self.color, (segment[0], segment[1], self.size, self.size))

    def respawn(self, resolution):
        self.body = [(random.randint(0, (resolution[0] - self.size) // self.size) * self.size,
                        random.randint(0, (resolution[1] - self.size) // self.size) * self.size)]


def text_creation():
    score_font = pygame.font.SysFont("Comic Sans MS", 20)
    game_over_font = pygame.font.SysFont("Comic Sans MS", 50)
    game_over_display = game_over_font.render("Game over!", antialias=True, color=(255,0,0))
    game_over_pos = game_over_display.get_rect(center=(250,250))
    return score_font, game_over_pos, game_over_display


def main():
    pygame.init()
    resolution = (500, 500)
    screen = pygame.display.set_mode(resolution)
  #  score_font = pygame.font.SysFont("Comic Sans MS", 20)
    score = 0
   # game_over_font = pygame.font.SysFont("Comic Sans MS", 50)
  #  game_over_display = game_over_font.render("Game over!", antialias=True, color=(255,0,0))
   # game_over_pos = game_over_display.get_rect(center=(250,250))
    print("Creatures:\nSnake\nEel\nWorm")
    choice = input("Choose Your Creature! ").lower()
    print(choice)
    running = True
    foods = []
    colors = {"worm": (80,167,71), "snake": (128,128,128), "eel": (255,165,0)}
    creature_size = 20
    creatures = Creature(choice, pos = (random.randint(0, (resolution[0] - creature_size) // creature_size) * creature_size,
                        random.randint(0, (resolution[1] - creature_size) // creature_size) * creature_size))
    assigned_color = colors[choice]
    food = Food(assigned_color, pos = (random.randint(0, (resolution[0] - creature_size) // creature_size) * creature_size,
                        random.randint(0, (resolution[1] - creature_size) // creature_size) * creature_size))
    foods.append(food)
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
        if creatures.dead == False:
            creatures.movement(direction, food)
        if creatures.body[0][0] < 0 or creatures.body[0][0] >= 481:
            creatures.dead = True
        if creatures.body[0][1] < 0 or creatures.body[0][1] >= 481:
            creatures.dead = True
        for segment in creatures.body[1:]:
                if creatures.body[0] == segment:
                    creatures.dead = True
        screen.fill((0,0,0))
        creatures.draw(screen)
        foods[0].color = assigned_color
        food.draw(screen)
        score_display = score_font.render("Score: "+str(score), antialias=True, color=(255,255,255))
        screen.blit(score_display, (0,0))
        if creatures.dead == True:
            screen.blit(game_over_display, game_over_pos)
            pygame.display.update()
            creatures.dead = True
        if creatures.body[0] == food.body[0]:
            food.respawn(resolution)
            score = score + 1
        pygame.display.update()


if __name__ == "__main__":
    main()