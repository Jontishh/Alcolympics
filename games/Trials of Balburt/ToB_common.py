import pygame
import math
import random
import sys
import os
from pathlib import Path

caller = os.path.basename(sys.argv[0])  # name of the running script
    
current_file_path = Path(__file__).resolve()
current_dir = current_file_path.parent

IMAGE_DIR = current_dir / "bilder"
SOUND_DIR = current_dir / "ljud"

S_chew:pygame.mixer.Sound
S_yoda:pygame.mixer.Sound
S_goblin:pygame.mixer.Sound
S_sword:pygame.mixer.Sound

WINDOW_MARGIN_X = 100
WINDOW_MARGIN_y = 200

ENEMY_DISTANCE_THRESHOLD = 200
ENEMY_SPEED = 20

ENEMY_SPAWN_RATE = 0.8 # Higher number -> lower spawn rate (max 1)
ENEMY_SPAWN_FREQ = 400

COMBAT_WIN_PERCENTAGE = 0.982

# difficulty indicates the amount of enemies that spawns each second. The difficulty ramps up until the game ends 
difficulty:int
INCREASE_DIFFICULTY_FREQ:int = 3000 # milliseconds

screen: pygame.Surface
DISPLAY_W: int
DISPLAY_H: int

fonts = []

def ToBinit() -> pygame:
    global DISPLAY_W, DISPLAY_H, screen, difficulty
    pygame.init()    
    # Set up display
    DISPLAY_W, DISPLAY_H = pygame.display.Info().current_w - WINDOW_MARGIN_y, pygame.display.Info().current_h - WINDOW_MARGIN_X
    screen = pygame.display.set_mode((DISPLAY_W, DISPLAY_H))
    pygame.display.set_caption("Trials Of Balburt")
    difficulty = 0
    
    fonts.append(pygame.font.Font(None, 24))
    font_path = current_dir / "misc" / "OldLondon.ttf" 
    fonts.append(pygame.font.Font(font_path, 80))
    fonts.append(pygame.font.Font(font_path, 32))
    
    return pygame

def setupSound(pygame:pygame) -> pygame.mixer:
    global S_chew, S_yoda, S_goblin, S_sword
    pygame.mixer.init()
    
    pygame.mixer.set_num_channels(32)

    S_chew = pygame.mixer.Sound(SOUND_DIR / "chew.wav")
    S_yoda = pygame.mixer.Sound(SOUND_DIR / "yoda.wav")
    S_yoda.set_volume(0.3)  
    S_goblin = pygame.mixer.Sound(SOUND_DIR / "goblin.wav")
    
    S_sword = pygame.mixer.Sound(SOUND_DIR / "sword.wav")

    return(pygame.mixer)

# Balburt stuff
balburt_pos:tuple[int,int]
balburt_angle:int
balburt_rotating:bool = False
I_balburt_original:pygame.surface
IR_balburt:pygame.rect
balburt_killcount:int
balburt_alive:bool

def scale_my_entity(I_entity: pygame.Surface, scale_factor: float):
    original_width, original_height = I_entity.get_size()
    scaled_width = int(original_width * scale_factor)
    scaled_height = int(original_height * scale_factor)
    return pygame.transform.scale(I_entity, (scaled_width, scaled_height))

def initBalburt():
    global balburt_pos, balburt_angle, balburt_rotating, I_balburt_original, IR_balburt, balburt_killcount, balburt_alive
    balburt_pos = (DISPLAY_W // 2, DISPLAY_H // 2)
    balburt_angle = 0
    balburt_killcount = 0
    balburt_alive = True
    balburt_rotating = False
    

    I_balburt_original = pygame.image.load(IMAGE_DIR / "balburt.png").convert_alpha()
    scale_factor = 1.3
    I_balburt_original = scale_my_entity(I_balburt_original, scale_factor)
    IR_balburt = I_balburt_original.get_rect(center=balburt_pos)

# Enemies and swords
global enemies
enemies = []
I_enemies_org = []
swords = []
I_sword_org:pygame.surface

def initEntities():
    global I_enemies_org, I_sword_org

    I_e = pygame.image.load(IMAGE_DIR / "marsvin.png").convert_alpha()    
    I_e = scale_my_entity(I_e, 0.1)
    I_enemies_org.append(I_e)

    I_e = pygame.image.load(IMAGE_DIR /  "peter.png").convert_alpha()
    I_e = scale_my_entity(I_e, 0.8)
    I_enemies_org.append(I_e)
    
    I_e = pygame.image.load(IMAGE_DIR / "KangaSpock.png").convert_alpha()
    I_e = scale_my_entity(I_e, 0.6)
    I_enemies_org.append(I_e)
    
    I_e = pygame.image.load(IMAGE_DIR / "nahajajanaina.png").convert_alpha()
    I_e = scale_my_entity(I_e, 0.8)
    I_enemies_org.append(I_e)
    
    I_sword_org = pygame.image.load(IMAGE_DIR / "sword.png").convert_alpha()

def add_enemy(angle_degrees: float, distance: float, center: tuple[float, float]):
    global difficulty
    angle_radians = math.radians(angle_degrees)
    
    center_x, center_y = center

    offset_x = distance * math.cos(angle_radians)
    offset_y = distance * math.sin(angle_radians)
    
    enemy_spawn_x = center_x + offset_x
    enemy_spawn_y = center_y + offset_y
    
    enemy_spawn = (enemy_spawn_x, enemy_spawn_y)

    random_type = random.random()
    
    enemy_type:int = -1
    
    if difficulty > 12:
        enemy_type = 3
    elif random_type > 0.95 and difficulty > 8:
        enemy_type = 2    
    elif random_type > 0.9 and difficulty > 5:
        enemy_type = 1
    else:
        enemy_type = 0
    
    enemies.append([enemy_spawn,enemy_type])


def move_enemies():
    global balburt_killcount
    for i in range(len(enemies) - 1, -1, -1):
        e = enemies[i]
        current_pos_tuple = e[0]

        new_pos_tuple = move_towards(current_pos_tuple, balburt_pos, ENEMY_SPEED)

        enemies[i][0] = new_pos_tuple
        
        I_type = I_enemies_org[e[1]]
        
        IR_e = I_type.get_rect(center=new_pos_tuple)
        screen.blit(I_type, IR_e)

        if distance(new_pos_tuple,balburt_pos) <= ENEMY_DISTANCE_THRESHOLD:
            combat = random.random()            
            if e[1] == 3 or combat > COMBAT_WIN_PERCENTAGE:
                kill_balburt()
            else:
                S_goblin.play()
                S_sword.play()
                balburt_killcount += 1
                swords.append([e, 0])  # pos and angle of sword
        
            enemies.pop(i)
            
def spin_swords():
    # renders swords AND enemies when they are being struck
    for i in range(len(swords) - 1, -1, -1):
        pos = swords[i][0][0]
        I_type = I_enemies_org[swords[i][0][1]]
        angle = swords[i][1]
        
        IR_e = I_type.get_rect(center=pos)
        screen.blit(I_type, IR_e)
        
        # increment angle
        swords[i][1] = angle+10
        I_rotated_s = pygame.transform.rotate(I_sword_org, angle)
        IR_rotated_s = I_rotated_s.get_rect(center=pos)
        screen.blit(I_rotated_s, IR_rotated_s)
        
        if angle >= 360:
            swords.pop(i)
        

def distance(a:tuple[float, float],b:tuple[float, float]):
    x1, y1 = a
    x2, y2 = b

    dx = x2 - x1
    dy = y2 - y1
    
    return(dx ** 2 + dy ** 2) ** 0.5
    
def move_towards(to_move: tuple[float, float], target: tuple[int, int], step_size: int) -> tuple[float, float]:    
    x1, y1 = float(to_move[0]), float(to_move[1])
    x2, y2 = target

    dx = x2 - x1
    dy = y2 - y1
    
    d = (dx ** 2 + dy ** 2) ** 0.5
    
    if d < ENEMY_DISTANCE_THRESHOLD or step_size == 0:
        return to_move
        
    ratio = min(step_size / d, 1.0)
        
    new_x = x1 + dx * ratio
    new_y = y1 + dy * ratio
    
    return (new_x, new_y)

def kill_balburt():
    global balburt_alive, balburt_rotating
    S_yoda.play() # this sound does not always play
    balburt_rotating = True  # start rotating
    balburt_alive = False