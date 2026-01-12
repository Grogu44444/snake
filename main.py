import random
import time

import pygame, sys
from pygame.math import Vector2


class FRUIT:
    def __init__(self):
        self.randomize()

    def draw(self):
        x = self.x * cell_size
        y = self.y * cell_size
        fruit_rect = pygame.Rect(x, y, cell_size, cell_size)
        fruit_img = pygame.image.load('images/cherry.png').convert_alpha()
        fruit_img = pygame.transform.scale(fruit_img,(cell_size,cell_size))
        screen.blit(fruit_img,fruit_rect)

    def randomize(self):
        self.x = random.randint(0, cell_number - 1)
        self.y = random.randint(0, cell_number - 1)
        self.pos = Vector2(self.x, self.y)


class SNAKE:
    def __init__(self):
        self.body = [Vector2(9, 10), Vector2(8, 10), Vector2(7, 10)]
        self.direction = Vector2(1, 0)
        self.new_block = False
        self.sound = pygame.mixer.Sound('music/crunch.wav')

        self.head_up = pygame.image.load('Graphics/head_up.png').convert_alpha()
        self.head_down = pygame.image.load('Graphics/head_down.png').convert_alpha()
        self.head_left = pygame.image.load('Graphics/head_left.png').convert_alpha()
        self.head_right = pygame.image.load('Graphics/head_right.png').convert_alpha()

        self.tail_up = pygame.image.load('Graphics/tail_up.png').convert_alpha()
        self.tail_down = pygame.image.load('Graphics/tail_down.png').convert_alpha()
        self.tail_left = pygame.image.load('Graphics/tail_left.png').convert_alpha()
        self.tail_right = pygame.image.load('Graphics/tail_right.png').convert_alpha()

        self.body_vertical = pygame.image.load('Graphics/body_vertical.png').convert_alpha()
        self.body_horizontal = pygame.image.load('Graphics/body_horizontal.png').convert_alpha()

        self.body_tr = pygame.image.load('Graphics/body_tr.png').convert_alpha()
        self.body_tl = pygame.image.load('Graphics/body_tl.png').convert_alpha()
        self.body_br = pygame.image.load('Graphics/body_br.png').convert_alpha()
        self.body_bl = pygame.image.load('Graphics/body_bl.png').convert_alpha()


    def play_crunch(self):
        self.sound.set_volume(0.09)
        self.sound.play()

    def draw(self):
        self.update_head()
        self.update_tail()
        for index,block in enumerate(self.body):
            x = block.x * cell_size
            y = block.y * cell_size
            block_rect = pygame.Rect(x, y, cell_size, cell_size)
            if index == 0:
                screen.blit(self.head,block_rect)
            elif index == len(self.body) - 1:
                screen.blit(self.tail,block_rect)
            else:
                next_block = self.body[index-1] - block
                prev_block = self.body[index+1] - block
                if next_block.y == prev_block.y:
                    screen.blit(self.body_horizontal,block_rect)
                elif next_block.x == prev_block.x:
                    screen.blit(self.body_vertical,block_rect)
                else:
                    if next_block.y == -1 and prev_block.x == -1 or next_block.x == -1 and prev_block.y == -1:
                        screen.blit(self.body_tl,block_rect)
                    elif next_block.y == -1 and prev_block.x == 1 or next_block.x == 1 and prev_block.y == -1:
                        screen.blit(self.body_tr,block_rect)
                    elif next_block.y == 1 and prev_block.x == -1 or next_block.x == -1 and prev_block.y == 1:
                        screen.blit(self.body_bl,block_rect)
                    elif next_block.y == 1 and prev_block.x == 1 or next_block.x == 1 and prev_block.y == 1:
                        screen.blit(self.body_br, block_rect)

    def update_head(self):
        head_relation = self.body[1] - self.body[0]
        if head_relation == Vector2(-1,0):
            self.head = self.head_right
        elif head_relation == Vector2(1,0):
            self.head = self.head_left
        elif head_relation == Vector2(0,1):
            self.head = self.head_up
        elif head_relation == Vector2(0,-1):
            self.head = self.head_down

    def update_tail(self):
        tail_relation = self.body[-2] - self.body[-1]
        if tail_relation == Vector2(-1,0):
            self.tail = self.tail_right
        elif tail_relation == Vector2(1,0):
            self.tail = self.tail_left
        elif tail_relation == Vector2(0,1):
            self.tail = self.tail_up
        elif tail_relation == Vector2(0,-1):
            self.tail = self.tail_down

    def move_snake(self):
        if self.new_block is False:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
        else:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False


class GENERAL:
    def __init__(self):
        self.fruit = FRUIT()
        self.snake = SNAKE()

    def draw_elements(self):
        self.fruit.draw()
        self.snake.draw()
        self.draw_score()

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()

    def check_collision(self):
        if self.snake.body[0] == self.fruit.pos:
            self.fruit.randomize()
            self.snake.new_block = True
            self.snake.play_crunch()

    def check_fail(self):
        if not 0 <= self.snake.body[0].x <= cell_number or not 0 <= self.snake.body[0].y <= cell_number:
            self.game_over()
        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        draw_text()
        time.sleep(3)
        pygame.quit()
        sys.exit()

    def draw_score(self):
        game_font2 = pygame.font.Font('fonts/Minecraft_1.1.ttf', 50)
        score_text = str(len(self.snake.body) - 3)
        over_surface = game_font2.render(score_text, True, BLACK)
        over_rect = over_surface.get_rect(center=(400, 26))
        screen.blit(over_surface, over_rect)



def draw_text():
    texti = 'GAME OVER!('
    over_surface = game_font.render(texti,True,RED)
    over_rect = over_surface.get_rect(center=(400,400))
    screen.fill(BLACK)
    screen.blit(over_surface,over_rect)
    pygame.display.update()

pygame.init()
cell_size = 40
cell_number = 20
screen = pygame.display.set_mode((cell_size * cell_number, cell_size * cell_number))
pygame.display.set_caption('snake)')
clock = pygame.time.Clock()
FPS = 120

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 179, 0)
BLUE = (0, 0, 255)
DARK_GREEN = (0, 90, 0)

game_font = pygame.font.Font('fonts/Minecraft_1.1.ttf',100)

grass_img = pygame.image.load('images/grass.jpg').convert_alpha()
grass_img = pygame.transform.scale(grass_img,(cell_size*cell_number,cell_size*cell_number))
grass_rect = pygame.Rect(0,0,cell_size*cell_number,cell_size*cell_number)

pygame.mixer.music.load('music/Ultimate.mp3')
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play(loops=-1)

general = GENERAL()

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE, 150)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == SCREEN_UPDATE:
            general.update()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if general.snake.direction.y != 1:
                    general.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_DOWN:
                if general.snake.direction.y != -1:
                    general.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_RIGHT:
                if general.snake.direction.x != -1:
                    general.snake.direction = Vector2(1, 0)
            if event.key == pygame.K_LEFT:
                if general.snake.direction.x != 1:
                    general.snake.direction = Vector2(-1, 0)

    screen.blit(grass_img,grass_rect)
    general.draw_elements()
    pygame.display.update()
    clock.tick(FPS)
