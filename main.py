# 2D Platformer
import pygame
import math
import time
import random

pygame.init()
width = 1000
height = 600
velocity_y = 0
gravity = 0.5
ground_y = 500
player_health = 3 
screen_shake = 10
player_state = "small"
game_state = "menu"
screen = pygame.display.set_mode((width,height),pygame.RESIZABLE)
# screen = pygame.display.set_mode((screen.get_width()))
clock = pygame.time.Clock()

pygame.display.set_caption("Mario")
running = True
camera_x = 0
player_rect= {
    "rect" : pygame.Rect(100,300,50,50),
    "flip" : False
}


mario_sheet = pygame.image.load("Mario1/Characters/Mario.png")


frame_index = 0 
animation_speed = 0.1
mario_sheet_height = mario_sheet.get_height()
mario_sheet_width = mario_sheet.get_width()

big_idle_frame1 = mario_sheet.subsurface(32*17,0,32,32)
big_idle_frame1 = pygame.transform.scale(
    big_idle_frame1,
    (80,80)
)
big_idle_frames = [big_idle_frame1]
idle_frame1 = mario_sheet.subsurface(32*8,0,32,32)
idle_frame1 = pygame.transform.scale(
                        idle_frame1,
                        (50,50))
idle_frames = [idle_frame1]

run_frames = []
big_run_frames = []
firing_frames = []
fire_movement = 2

big_jump_frame2 = mario_sheet.subsurface(32*24, 0,32,32)
big_jump_frame2 = pygame.transform.scale(big_jump_frame2,
                                         (80,80))
big_jump_frames = [big_jump_frame2,big_jump_frame2]
jump_frame2 = mario_sheet.subsurface(32*15 ,0,32,32)
jump_frame2 = pygame.transform.scale(jump_frame2,(50,50))
jump_frames = [jump_frame2,jump_frame2]
frame_width = 32
frame_height = 32
total_frames = mario_sheet_width // 32
current_animation = []


for i in range(9,12):
    
    frame = mario_sheet.subsurface(
        (
            i*frame_width,
            0,
            frame_width,
            frame_height
        )
    )
    frame = pygame.transform.scale(
        frame,
        (50,50)
    )

    run_frames.append(frame)

for i in range(18,21):
    frame = mario_sheet.subsurface(
       (
        i*frame_width,
        0,
        frame_width,
        frame_height
       )
    )
    frame = pygame.transform.scale(
        frame,
        (80,80)
    )
    big_run_frames.append(frame)


OverWorld_image = pygame.image.load("Mario1\Tilesets\OverWorld.png")
items_images = pygame.image.load("Mario1\Misc\Items.png")
pipe_image = pygame.image.load("Mario1\Tilesets\pipe.png")
pipe_image = pipe_image.subsurface(805,200,500,850)
background_small_grass_image = OverWorld_image.subsurface((8,96,32,16))
background_small_grass_image = pygame.transform.scale(
    background_small_grass_image,
    (50,50)
)
background_big_grass_image  = OverWorld_image.subsurface((48,80,80,32))
background_big_grass_image = pygame.transform.scale(
    background_big_grass_image,
    (150,100)
)
teleport_image = pygame.image.load("Mario1\Tilesets\eleport.jpg")
bigoo_pipe_image = pygame.transform.scale(
    pipe_image,
    (150,150)
)
big_pipe_image = pygame.transform.scale(
    pipe_image,
    (100,100)
)
teleport_image = pygame.transform.scale(
    teleport_image,
    (100,100)
)
OverWorld_image_height = OverWorld_image.get_height()
OverWorld_image_width = OverWorld_image.get_width()
tile_size = 50
grass_image = pygame.image.load("Mario1\Tilesets\grass_tile.png")
grass_tile = pygame.transform.scale(
    grass_image,
    (50,50)
)
dirt_tile1 = OverWorld_image.subsurface((0, 0, 16, 16))
dirt_tile2 = OverWorld_image.subsurface((16, 0, 16, 16))
dirt_tile3 = OverWorld_image.subsurface((32, 0, 16, 16))
dirt_tile4= OverWorld_image.subsurface((48,0,16,16))
question_block_image = OverWorld_image.subsurface((64, 0, 16, 16))

mushroom_image1 = items_images.subsurface((0,0,16,16))
mushroom_image1 = pygame.transform.scale(
    mushroom_image1,
    (50,50)
)
fire_image = pygame.image.load("Mario1\Tilesets\Fireball1.png")
fire_image = pygame.transform.scale(
    fire_image,
    (50,50)
)
dirt_tile1 = pygame.transform.scale(
    dirt_tile1,
    (50,50)
)

dirt_tile2 = pygame.transform.scale(
    dirt_tile2,
    (50,50)
)
dirt_tile3 = pygame.transform.scale(
    dirt_tile3,
    (50,50)
)

dirt_tile4 = pygame.transform.scale(
    dirt_tile4,
    (50,50)
)

question_block_image = pygame.transform.scale(
    question_block_image,
    (50,50)
)
grass_image = pygame.transform.scale(
    grass_image,
    (50,50)
)

heart_image = pygame.image.load("Mario1\Tilesets\heart_image.png")
heart_image = pygame.transform.scale(
    heart_image,
    (32,32)
)

castle_image = pygame.image.load("Mario1\Tilesets\Castle.png") 
castle_image = pygame.transform.scale(
    castle_image,
    (200,200)
)


cloud_image = pygame.image.load("Mario1\Tilesets\cloud11.png")
cloud_image1 = pygame.transform.scale(
    cloud_image,
    (200,100)
)
cloud_image = pygame.transform.scale(
    cloud_image,
    (100,100)
)
flag_image = pygame.image.load("Mario1\Tilesets\dflag.png")
flag_image = pygame.transform.scale(flag_image,
                                     (100,100))
coin_frame = []
coin_image1 = pygame.image.load("Mario1\goldCoin\goldCoin1.png")
coin_image2 = pygame.image.load("Mario1\goldCoin\goldCoin2.png")
coin_image3 = pygame.image.load("Mario1\goldCoin\goldCoin3.png")
coin_image4 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_image5 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_image6 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_image7 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_image8 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_image8 = pygame.image.load("Mario1\goldCoin\goldCoin4.png")
coin_frames = [coin_image1,coin_image2,coin_image3,coin_image4,coin_image5,coin_image6,coin_image7,coin_image8]
coin_frames = [
    pygame.transform.scale(img, (50, 50))
    for img in [
        coin_image1,
        coin_image2,
        coin_image3,
        coin_image4,
        coin_image5,
        coin_image6,
        coin_image7,
        coin_image8
    ]
]
coin_frame_index = 0
coin_animation_speed = 0.15
ground_rect = pygame.Rect(0,500,12000,100)
count = 0
enemies_images = []
enemies = []
damage_cooldown = 0
firing_cooldown = 0
enemy_sheet = pygame.image.load("Mario1\Characters\Enemies.png")
for i in range(1,10):
    frame = enemy_sheet.subsurface(
        i*frame_width,
        0,
        frame_width,
        frame_height
    )
    frame = pygame.transform.scale(
        frame,
        (80,80)
    )
    enemies_images.append(frame)
enemy_image = pygame.image.load("Mario1\Characters\little_gomba.png")
enemy_image = pygame.transform.scale(
    enemy_image,
    (80,80)
)
enemies_images.append(enemy_image)
tile_images = {

    "g": grass_tile,
    "d": dirt_tile3,
    "c": cloud_image,
    "k": castle_image,
    # "o": coin_image, 
    "q" : question_block_image,
    "P" : big_pipe_image,
    # "e" : enemy_image,
    "r" : heart_image,
    # "h" : ground_grass_tile,
    # "D" : decorative_tiles1,
     
}
world_map2 = [
    
"......c.........c.....c.....c.....c......c...........c........c.........c.........c...c....c........QQQQQcQQQQQcQQQQQQcQQQQQQQQQQQQQQQQQQ",

"....................................................................................................",

"....................................................................................................",

"......eo.................o........o.......e..........o.......o...e....o.............o.......o........o..",

"....bbbbb......o........bbbbbb....o......bgbgb................bbbbbb....o.........mmmme.........bbbbbbb....o.....gggqqe..........",

".............bgbgbb..............................bqbqbq................bqbqbqb......o........bqbqbqe...............mmmm....o......bqbqbe......bqbq.......ggggqe........or..",

".........................................................................................................................",

"..............................................................................................................................",

"........P......P..................P..o........P........o.k...........P......o....k..oP......P.....f",

".....................................e..............e.........................e..........e..........e...........e........e....e..",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

]


world_map3 = [
    
"......c...............c....................c....................c.............c..............c........QQQQQcQQQQQcQQQQQQcQQQQQQQQQQQQQQQQQQ.................................................................................................................",

"...........................................................................e..e...........................................................................................................................................................................",

"....................q......................................................bbbbbbbb.....bbbbq.........................................bbbb.....bqqb......................................................................................................",

"..........................................................................................................................................................................................................................DD...........................",

".........................................................................................................................................................................................................................DDD..............................",

"........................................................................................................................................................................................................................DDDD................................",

"k............q....bqbqb................................................bqb....................q..........bq......q...q..q.........b.............bbb.......D..D..........DD..D.............bbbqb........................DDDDD..................k....................",

"..........................................p...........p..................................................................................................DD..DD........DDD..DD........................................DDDDDD...............................",

"..........G................P........P...............................o.......oP......P...................................................................DDD..DDD......DDDD..DDD......P............................P.DDDDDDDD..........f.............",

".............h......e.................e........ee..................................................e.e.......................e.e...........e.e..e.e....DDDD..DDDD....DDDDD..DDDD........................e.e........DDDDDDDDD........................",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

]
print(len(world_map3[8]))




world_map1 = [
    
"......c...............c....................c....................c.............c..............c........QQQQQcQQQQQcQQQQQQcQQQQQQQQQQQQQQQQQQ.................................................................................................................",

".......................................................................e..e...........................................................................................................................................................................",

"................q......................................................bbbbbbbb.....bbbbq.........................................bbbb.....bqqb......................................................................................................",

"......................................................................................................................................................................................................................DD...........................",

".....................................................................................................................................................................................................................DDD..............................",

"....................................................................................................................................................................................................................DDDD................................",

"k........q....bqbqb................................................bqb....................q..........bq......q...q..q.........b.............bbb.......D..D..........DD..D.............bbbqb........................DDDDD......................k....................",

"......................................p...........p..................................................................................................DD..DD........DDD..DD........................................DDDDDD...............................",

"..........G............P........P...............................o.......oP....P.....................................................................DDD..DDD......DDDD..DDD......P..........................P...DDDDDDDD..........f.............",

".............h..e..........h......e........ee................h.......................h.........e.e..........h............e.e...........e.e..e.e....DDDD..DDDD....DDDDD..DDDD........................e.e........DDDDDDDDD........................",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

"DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD  DDDDDDDDDDDDDDDDDDD    DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",

]
    







c = 0
score = 0
coins = []
hearts = []
solid_tiles = []
solid_pipe_tiles = []
decorative_tiles = []
interactive_tiles = []
moving_tiles = []
flying_coins = []
mushrooms = []
breakable_tiles = []
brick_particles = []

goal_rect = None
current_enemy_frame = enemies_images[-1]
player_speed = 5
countdown = 0
facing_right = True
platforms = []

world_offset_y = 0
world_offset_x = 0
row_gap =  50
invincible_timer = 0
current_level = 0
level_complete = False
def load_level(world_map):
    global goal_rect
    goal_rect = None
    global level_complete
    level_complete = False
    global velocity_y
    global move_x
    global move_y
    global spawn_x
    global spawn_y
    global is_grounded
    global player_health
    global invincible_timer
    global maximum_movement
    maximum_movement = 20
    invincible_timer = 0
    player_health = 3
    velocity_y = 0
    move_x = 0
    is_grounded = False
    level_complete = False
    player_rect["rect"].x = spawn_x
    player_rect["rect"].y = spawn_y

    solid_tiles.clear()
    interactive_tiles.clear()
    enemies.clear()
    decorative_tiles.clear()
    coins.clear()
    hearts.clear()
    solid_pipe_tiles.clear()
    moving_tiles.clear()
    flying_coins.clear()
    mushrooms.clear()
    breakable_tiles.clear()
    brick_particles.clear()
    firing_frames.clear()
    for row_index, row in enumerate(world_map):
        for col_index, tile in enumerate(row):

            
            if tile == "b":

                x = col_index * tile_size + world_offset_x

                y = row_index * row_gap + world_offset_y 

                solid_tiles.append(("b",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size)
                    ))
                breakable_tiles.append(("b",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size)
                    ))
            
            elif tile == "g":
            
                x = col_index * tile_size + world_offset_x

                y = row_index * row_gap + world_offset_y 
                # print(y)
                solid_tiles.append(("g",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size)

                ))  

            elif tile == "k":
                
                x = col_index * tile_size
                y = row_index * row_gap + world_offset_y
                decorative_tiles.append(("k",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size)

                ))
            elif tile == "P":

                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                solid_pipe_tiles.append(("P",
                        pygame.Rect(
                            x,
                            y,
                            tile_size+50,
                            tile_size+50)
                        ))
            elif tile == "p":

                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                solid_pipe_tiles.append(("p",
                        pygame.Rect(
                            x,
                            y,
                            tile_size+100,
                            tile_size+100)
                        ))

            elif tile == "c":
                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                decorative_tiles.append(("c",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size+50)

                ))
            elif tile == "o":

                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y

                coins.append(
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size
                    )
                )
            elif tile == "e":
                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                enemy = {
                    "rect":pygame.Rect(
                        x,y-80,80,80
                    ),
                    "speed": 2,
                    "direction":-1,
                    "velocity_y":0,
                    "is_grounded":False,
                    "image":current_enemy_frame,
                    "facing_right" : True
                }
                enemies.append(enemy)

            
            elif tile == "h":
                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                decorative_tiles.append(("h",
                    pygame.Rect(
                        x,
                        y,
                        tile_size,
                        tile_size)

                ))  
            elif tile == "r":
                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                hearts.append((pygame.Rect(
                                x,
                                y,
                                tile_size,
                                tile_size
                            )))

            elif tile == "q":
                x = col_index * tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                rect = pygame.Rect(
                    x,
                    y,
                    tile_size,
                    tile_size
                )
                interactive_tiles.append(
                    {
                        "type": "q",
                        "rect": rect,
                        "used": False
                    }
                )

            elif tile == "m":
                x = col_index*tile_size + world_offset_x
                y = row_index * row_gap + world_offset_y
                rect = pygame.Rect(
                    x,
                    y,
                    tile_size,
                    tile_size
                )
                moving_tiles.append(
                    {
                    "type" : "m",
                    "rect" : rect,
                    "moving_platform_velocity_x" : 0,
                    "platform_movement" : 1
                    }
                )
            elif tile == "f":
                x = col_index * tile_size+ world_offset_x
                y = row_index * row_gap + world_offset_y
                print(y)
                goal_rect = pygame.Rect(
                    x,
                    y,
                    tile_size+50,
                    tile_size+50

                )
            elif tile == "D":
                x = col_index * tile_size 
                y = row_index * tile_size + world_offset_y
                
                solid_tiles.append(
                    ("D",
                     pygame.Rect(
                    x,
                    y,
                    tile_size,
                    tile_size
                ))
                )
            elif tile == "G":
                x = col_index * tile_size + world_offset_x
                y = row_index * tile_size + world_offset_y

                decorative_tiles.append(
                    ("G",
                     pygame.Rect(
                         x,
                         y,
                         100,
                         150
                     ))
                )
            

pygame.mixer.init()
jump_sound = pygame.mixer.Sound("Mario1\sounds\jump.mp3")
coin_sound = pygame.mixer.Sound("Mario1\sounds\coin_received.mp3")
stomp_sound = pygame.mixer.Sound("Mario1\sounds\stomp_sound.mp3")
damage_sound = pygame.mixer.Sound("Mario1\sounds\damage.mp3")
pygame.mixer.music.load(r"Mario1\sounds\background_sound.mp3")
# pygame.mixer.music.play(-1)


game_over_sound = pygame.mixer.Sound("Mario1\sounds\game_over.mp3")
font = pygame.font.SysFont(None,40)
spawn_x = 100
spawn_y = 300

levels = [
    world_map1,
    world_map2,
    world_map3
]
load_level(levels[current_level])

print(width,height)

screen.fill((0,0,0))

font = pygame.font.SysFont(None, 80)

small_font = pygame.font.SysFont(None, 40)
width = screen.get_width()
height = screen.get_height()
title_text = font.render(
    "SUPER MARIO BROS",
    True,
    (255,255,255)
)

start_text = small_font.render(
    "Press Enter to Start",
    True,
    (255,255,255)
)
title_rect = title_text.get_rect(
    center = (width//2, 200)
)

start_rect = start_text.get_rect(

    center=(width//2, 350)
)
screen.blit(
    title_text,
    (title_rect)
)

screen.blit(
    start_text,
    (start_rect)
)





while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            running = False 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                game_state = "playing"
            if event.key == pygame.K_r:
                player_health = 3
                current_level = 0
                load_level(levels[current_level])
                game_state = "playing"
            if event.key == pygame.K_ESCAPE:
                if game_state == "playing":
                    game_state = "paused"
                elif game_state == "paused":
                    game_state = "playing"
    width = screen.get_width()
    height = screen.get_height()
    title_rect = title_text.get_rect(
    center = (width//2, 200)
    )

    start_rect = start_text.get_rect(

        center=(width//2, 350)
    )
    screen.blit(
        title_text,
        (title_rect)
    )

    screen.blit(
        start_text,
        (start_rect)
    )
    
    if game_state=="playing":
        if player_health<=0:
            load_level(levels[current_level])   
        
        # print(width,height)
        # print(player_rect["rect"].bottom)
        move_x = 0
        shake_x = 0
        if screen_shake>0:
            shake_x = random.randint(-5,5)
            screen_shake -= 1
        for platform in moving_tiles:
            rect = platform["rect"]
        
            platform["moving_platform_velocity_x"] += platform["platform_movement"]
            rect.x += platform["platform_movement"]
            if platform["moving_platform_velocity_x"]  == 100:
                platform["platform_movement"] = -1
            elif platform["moving_platform_velocity_x"]  == 0:
                platform["platform_movement"] = 1
            
        is_grounded = False
        is_moving = False

        target_camera_x = player_rect["rect"].centerx - width // 2
        # falling death
        if player_rect["rect"].y > height+200:
            load_level(levels[current_level])

        keys = pygame.key.get_pressed()
        if player_rect["rect"].bottom >= ground_y+1000:
            # player_rect["rect"].bottom = ground_y
            
            # velocity_y = 0
            # is_grounded = True
            load_level[levels[current_level]]
        if keys[pygame.K_LEFT]:
            move_x = -player_speed
            is_moving = True
            facing_right = False
            player_rect["flip"] = True

            # print("True")


        if keys[pygame.K_RIGHT]:
            move_x = player_speed
            
            is_moving = True
            facing_right = True
            player_rect["flip"] = False
            # print("False")

        player_rect["rect"].x += move_x
        velocity_y += gravity
        player_rect["rect"].y += velocity_y

        for platform in interactive_tiles:
            if len(firing_frames)>0:
                for fire in firing_frames[:]:
                    if fire["rect"].colliderect(platform["rect"]):
                        firing_frames.remove(fire)

            
            if player_rect["rect"].colliderect(platform["rect"]):
                rect = platform["rect"]
                if velocity_y > 0:
                    player_rect["rect"].bottom = platform["rect"].top
                    velocity_y = 0
                    is_grounded = True
                elif velocity_y < 0 and player_rect["rect"].top < platform["rect"].bottom:
                    player_rect["rect"].top = platform["rect"].bottom
                    velocity_y = 0
                    if platform["type"] == "q":
                        count+=1
                        if not platform["used"]:
                            platform["used"] = True
                            if count % 2==0:
                                flying_coins.append({
                                    "x" : rect.x,
                                    "y" : rect.y,
                                    "velocity_y": -8,
                                    "timer" : 30
                                })
                                score+=1
                            else:
                                mushrooms.append({
                                    "x" : rect.x,
                                    "y" : rect.y-50,
                                    "velocity_y" : -8,
                                    "rect" : (
                                        rect.x,
                                        rect.y-50,
                                        tile_size,
                                        tile_size
                                    )
                                    }
                                )

                        platform["used"]= True
                        platform["type"] = "d3"


        #solid tiles vertical movement
        for platform in solid_tiles:
            if len(firing_frames)>0:
                for fire in firing_frames[:]:
                    if fire["rect"].colliderect(platform[1]):
                        firing_frames.remove(fire)

            rect = platform[1]
            # print(player_rect["rect"].bottom)
            if player_rect["rect"].colliderect(rect):
                # print("solid_tiles")
                if velocity_y < 0 and player_rect["rect"].top < rect.bottom:
                    player_rect["rect"].top = rect.bottom
                    velocity_y = 0
                    if player_state == "big":
                        if platform in breakable_tiles:
                            solid_tiles.remove(platform)
                            screen_shake = 10
                            brick_particles.append({
                                "x":rect.x,
                                "y":rect.y,
                                "vx":-3,
                                "vy":-8
                            })
                            brick_particles.append({
                                "x":rect.x+20,
                                "y":rect.y,
                                "vx":3,
                                "vy":-8
                            })
                            brick_particles.append({
                                "x":rect.x,
                                "y":rect.y+20,
                                "vx":-2,
                                "vy":-5
                            })
                            brick_particles.append({
                                "x":rect.x+20,
                                "y":rect.y+20,
                                "vx":-2,
                                "vy":-5
                            })
                            
                            break
                
                elif velocity_y > 0:
                    player_rect["rect"].bottom = rect.top
                    velocity_y = 0
                    is_grounded = True
        
        #solid tiles horizontal movement
                elif player_rect["rect"].colliderect(rect):
                    if is_grounded==False:
                        if move_x > 0 and player_rect["rect"].right >= rect.left:
                            player_rect["rect"].right = rect.left
                            velocity_y = 0
                        elif move_x < 0 and player_rect["rect"].left >= rect.right:
                            player_rect["rect"].left = rect.right
                            velocity_y = 0
    
                    if is_grounded==True:
                        if move_x > 0 and player_rect["rect"].right >= rect.left:
                            player_rect["rect"].right = rect.left
                            velocity_y = 0
                        elif move_x < 0 and player_rect["rect"].left >= rect.right:
                            player_rect["rect"].left = rect.right
                            velocity_y = 0
        #solid pipe tiles vertical movement
        for platform in solid_pipe_tiles:
            if len(firing_frames)>0:
                for fire in firing_frames[:]:
                    if fire["rect"].colliderect(platform[1]):
                        firing_frames.remove(fire)


            rect = platform[1]

            if player_rect["rect"].colliderect(rect):
                if velocity_y > 0:

                    player_rect["rect"].bottom = rect.top

                    velocity_y = 0

                    is_grounded = True

        #solid_pipe horizontal movement
        for platform in solid_pipe_tiles:
            
            rect = platform[1]
            
            if player_rect["rect"].colliderect(rect):
                # print("True")
                # print(is_grounded)
                # print(move_x)
                if move_x > 0 and player_rect["rect"].right>=rect.left and is_grounded:
                    # print("true")
                    player_rect["rect"].right = rect.left
                
                elif move_x < 0 and player_rect["rect"].left<=rect.right and is_grounded:
                    # print("false")
                    player_rect["rect"].left = rect.right
    

        #moving tiles vertical movement
        for platform in moving_tiles:
            if len(firing_frames)>0:
                for fire in firing_frames[:]:
                    if fire["rect"].colliderect(platform["rect"]):
                        firing_frames.remove(fire)

            rect = platform["rect"]

            if player_rect["rect"].colliderect(rect):
                if velocity_y < 0 and player_rect["rect"].top< rect.bottom:
                    player_rect["rect"].top = rect.bottom
                    velocity_y = 0
                elif velocity_y > 0:
                    player_rect["rect"].bottom = rect.top
                    player_rect["rect"].x += platform["platform_movement"]
                    velocity_y = 0
                    is_grounded = True
        
        #moving tiles horizontal movement
        # for platform in moving_tiles:
        #     rect = platform["rect"]
        #     if is_grounded == False:
        #         if move_x > 0 and player_rect["rect"].right >=rect.left:
        #             player_rect["rect"].right = rect.left
        #         elif move_x < 0 and player_rect["rect"].left <= rect.right:
        #             player_rect["rect"].left = rect.right


        if player_rect["rect"].colliderect(goal_rect) and not level_complete:
            if player_rect["rect"].x>=goal_rect.x:
                print("Level Complete")
                level_complete = True
                current_level+=1
            
            
        
        for particle in brick_particles[:]:
            particle["x"] += particle["vx"]
            particle["y"] += particle["vy"]
            particle["vy"]+=0.3
            if particle["y"] > height:
                brick_particles.remove(particle)
        for coin in flying_coins[:]:
            
            coin["y"] += coin["velocity_y"]   
            coin["velocity_y"] += 0.5
            coin["timer"] -= 1
            if coin["timer"] <= 0:
                flying_coins.remove(coin) 

        for mushroom in mushrooms[:]:
            
            if player_rect["rect"].colliderect(mushroom["rect"]):
            
                player_state = "big"
                player_rect["rect"].height = 100
                countdown = 50
                mushrooms.remove(mushroom)
            
    
        if damage_cooldown > 0:
                damage_cooldown-=1


        for enemy in enemies[:]:  

            #fire-enemy collision
            if len(firing_frames)>0:
                for fire in firing_frames[:]:
                    if fire["rect"].colliderect(enemy["rect"]):
                        enemies.remove(enemy)
                        firing_frames.remove(fire)
                        continue
            # EDGE DETECTION
            if enemy["direction"] > 0:
                check_x = enemy["rect"].right + 1
            else:
                check_x = enemy["rect"].left - 1
            check_y = enemy["rect"].bottom + 1

            ground_found = False
    
            for platform in solid_tiles:
                rect = platform[1]
                if rect.collidepoint(check_x, check_y):
                    ground_found = True
                    break
            for platform in solid_pipe_tiles:
                rect = platform[1]
                if rect.collidepoint(check_x, check_y):
                    ground_found = True 
                    break
            for platform in interactive_tiles:
                rect = platform["rect"]
                if rect.collidepoint(check_x,check_y):
                    ground_found = True
                    break
            if not ground_found:
                enemy["direction"] *= -1
                
            old_x = enemy["rect"].x 

            #move enemy  #horizontal movement
            enemy["rect"].x += (
                enemy["speed"] * enemy["direction"])       
                    
            #horizontal collision
            for platform in solid_tiles:
                rect = platform[1]
                if enemy["rect"].colliderect(rect) and abs(enemy["rect"].bottom - rect.top) > 10:
                    #moving right
                    if enemy["direction"] > 0:
                        #stop enemy at wall
                        enemy["rect"].right = rect.left
                        #enemy_facing_right = True
                    #moving left
                    else:
                        #stop enemy at wall
                        enemy["rect"].left = rect.right
                        #enemy_facing_right = False

                    #turn around
                    enemy["direction"] *= -1
                    break
        
            for platform in solid_pipe_tiles:
                rect = platform[1]
                if enemy["rect"].colliderect(rect) and abs(enemy["rect"].bottom - rect.top) > 10:
                    #moving right
                    if enemy["direction"] > 0:
                        #stop enemy at wall
                        enemy["rect"].right = rect.left
                        enemy["facing_right"] = True
                        ##enemy_facing_right = True
                    #moving left
                    else:
                        #stop enemy at wall
                        enemy["rect"].left = rect.right
                        enemy["facing_right"] = False
                        #enemy_facing_right = False

                    #turn around
                    enemy["direction"] *= -1
                    break
            for platform in interactive_tiles:
                rect = platform["rect"]
                if enemy["rect"].colliderect(rect) and abs(enemy["rect"].bottom - rect.top) > 10:
                    #moving right
                    if enemy["direction"] > 0:
                        #stop enemy at wall
                        enemy["rect"].right = rect.left
                        #enemy_facing_right = True
                    #moving left
                    else:
                        #stop enemy at wall
                        enemy["rect"].left = rect.right
                        #enemy_facing_right = False

                    #turn around
                    enemy["direction"] *= -1
                    break
        
                #apply gravity
            enemy["velocity_y"]+=gravity

                #vertical movement
            enemy["rect"].y += enemy["velocity_y"]

                #reset grounded
            enemy["is_grounded"]=False

        #     #vertical collision

            for platform in solid_tiles:
                rect = platform[1]
                if enemy["rect"].colliderect(rect):

                    #falling down
                    if enemy["velocity_y"]>0:

                        #place enemy top
                        enemy["rect"].bottom = rect.top

                        #stop failing
                        enemy["velocity_y"] = 0

                        #enemy stading on surface
                        enemy["is_grounded"] = True

                    #Hitting ceiling

                    elif enemy["velocity_y"] < 0:
                        #place enemy below block
                        enemy["rect"].top = rect.bottom

                        #stop upward movement
                        enemy["velocity_y"] = 0

            #     #vertical collision

            for platform in solid_pipe_tiles:
                rect = platform[1]
                if enemy["rect"].colliderect(rect):

                    #falling down
                    if enemy["velocity_y"]>0:

                        #place enemy top
                        enemy["rect"].bottom = rect.top

                        #stop failing
                        enemy["velocity_y"] = 0

                        #enemy stading on surface
                        enemy["is_grounded"] = True

                    #Hitting ceiling

                    elif enemy["velocity_y"] < 0:
                        #place enemy below block
                        enemy["rect"].top = rect.bottom

                        #stop upward movement
                        enemy["velocity_y"] = 0

            for platform in interactive_tiles:
                rect = platform["rect"]
                if enemy["rect"].colliderect(rect):

                    #falling down
                    if enemy["velocity_y"]>0:

                        #place enemy top
                        enemy["rect"].bottom = rect.top

                        #stop failing
                        enemy["velocity_y"] = 0

                        #enemy stading on surface
                        enemy["is_grounded"] = True

                    #Hitting ceiling

                    elif enemy["velocity_y"] < 0:
                        #place enemy below block
                        enemy["rect"].top = rect.bottom

                        #stop upward movement
                        enemy["velocity_y"] = 0
            #player - enemy collision
            if player_rect["rect"].colliderect(enemy["rect"]):

                #player stomps enemy
                if (velocity_y > 0 and player_rect["rect"].bottom < enemy["rect"].centery): 
                    enemies.remove(enemy)
                    #bounce player upward
                    velocity_y = -10
                    # stomp_sound.play()


                #player take damage
                else:
                    if player_state == "big":
                        player_state = "small"
                        damage_cooldown = 49
                        screen_shake = 10
                    else:
                        # if damage_cooldown == 0:
                        if invincible_timer == 0:
                            
                            player_health-=1
                            invincible_timer = 120
                    
            # print(enemy["direction"])
            if enemy["direction"]==-1:
                enemy["facing_right"] = False
            elif enemy["direction"]==1:
                enemy["facing_right"] = True
            # if not enemy["facing_right"]:
                # enemy["image"] = pygame.transform.flip(
                #         enemy["image"],
                #         True,
                #         False
                #         )

        if invincible_timer > 0:
            invincible_timer -= 1
        if player_health <= 0:
            game_state = "game_over"
            print("GAME OVER")
            score = 0 
            # load_level(levels[current_level])
            # game_over_sound.play()
        
       
        #player animation
        if keys[pygame.K_SPACE] and is_grounded:
            if player_state == "big":
                velocity_y = -15
            else:
            
                velocity_y = -12 
                        # jump_sound.play()
        
        #variable jump height
        if not keys[pygame.K_SPACE]:
            if velocity_y < -5:
                velocity_y = -5

        if keys[pygame.K_UP] and is_grounded:
        
            velocity_y = -10
        
        if keys[pygame.K_f] and firing_cooldown==0:
            if firing_cooldown == 0:
                if facing_right:
                    firing = {
                        "movement" : 10,
                        "x" : player_rect["rect"].right,
                        "y" : player_rect["rect"].y,
                        "maximum_movement" : 0,
                        "rect" : pygame.Rect(
                            player_rect["rect"].right,
                            player_rect["rect"].y,
                            50,
                            50
                        )
                    }
                if not facing_right:
                    firing = {
                        "movement" : -10,
                        "x" : player_rect["rect"].left,
                        "y" : player_rect["rect"].y,
                        "maximum_movement" : 0,
                        "rect" : pygame.Rect(
                            player_rect["rect"].left,
                            player_rect["rect"].y,
                            50,
                            50
                        )
                    }
                    
                firing_frames.append(firing)
            firing_cooldown = 20
        print(firing_cooldown)
        if firing_cooldown > 0:
            firing_cooldown -= 1
        for fire in firing_frames[:]:
            if fire["maximum_movement"] > 350:
                firing_frames.remove(fire)
            elif fire["maximum_movement"] < -350:
                firing_frames.remove(fire)
            else:
                fire["x"] = fire["x"]+fire["movement"]
                fire["rect"].x = fire["rect"].x+fire["movement"]
                fire["maximum_movement"] += fire["movement"]

        if player_rect["rect"].right >= ground_rect.width:
            print(True)
            player_rect["rect"].right = ground_rect.width
            load_level(levels[current_level])
            
        if velocity_y > 15:
            velocity_y = 15 

        
        target_camera_x = max(0, player_rect["rect"].centerx - width // 2)  
        camera_x += (target_camera_x - camera_x ) * 0.1
        camera_x = int(camera_x)
        screen.fill((107,140,255))
        if countdown >= 0:
            countdown -= 0.1
        else:
            player_state = "small"
        if player_state == "big":
            old_bottom = player_rect["rect"].bottom
            player_rect["rect"].height = 80
            player_rect["rect"].bottom = old_bottom
            if not is_grounded:
                frame_index = 0
                current_animation = big_jump_frames

            elif is_moving:
                current_animation = big_run_frames
                frame_index += animation_speed
                if frame_index >= len(current_animation):
                    frame_index = 0

            else:
                frame_index = 0
                current_animation = big_idle_frames
            current_frame = current_animation[int(frame_index)]
        else:
            old_bottom = player_rect["rect"].bottom
            player_rect["rect"].height = 50
            player_rect["rect"].bottom = old_bottom

            if not is_grounded:
                frame_index = 0
                current_animation = jump_frames

            elif is_moving:
                current_animation = run_frames
                frame_index += animation_speed
                if frame_index >= len(current_animation):
                    frame_index = 0

            else:
                frame_index = 0
                current_animation = idle_frames
            current_frame = current_animation[int(frame_index)]


        if not facing_right:
            current_frame = pygame.transform.flip(
                    current_frame,
                    True,
                    False
                    )
            
        if player_rect["rect"].y<=0:
            player_rect["rect"].y = 0



        for platform in solid_pipe_tiles:
            if platform[0]=="P":
                screen.blit(
                    big_pipe_image,
                    (
                        platform[1].x-camera_x,
                        platform[1].y 
                    )
                )
            elif platform[0] == "p":
                screen.blit(
                    bigoo_pipe_image,
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )
        
        for platform in solid_tiles:
            
            if platform[0]=="b":

                screen.blit(

                    dirt_tile4,

                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                        )
            
            elif platform[0]=="g":

                screen.blit(

                    grass_tile,
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )

            elif platform[0] == "P":
                screen.blit(
                    big_pipe_image,
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )
            elif platform[0] == "p":
                screen.blit(
                    bigoo_pipe_image,
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )
            elif platform[0]=="D":
                screen.blit(
                    dirt_tile1,
                    (
                        platform[1].x-camera_x,
                        platform[1].y
                    )
                )
            elif platform[0]=="e":
                rect = platform[1]
                if enemy["rect"].colliderect(rect):
                    enemy["direction"] *= -1
                    break

        speed = -10

        
        for platform in interactive_tiles:
            if platform["type"] == "q":
                if not platform["used"]:
                    screen.blit(
                        question_block_image,
                        (
                            platform["rect"].x - camera_x,
                            platform["rect"].y
                        )
                    )
                else:
                    screen.blit(
                        question_block_image,
                        (
                            platform["rect"].x - camera_x,
                            platform["rect"].y
                        )
                    )
            if platform["type"] == "d3":
                
                screen.blit(
                    dirt_tile3,
                    (
                        platform["rect"].x - camera_x,
                        platform["rect"].y
                    )
                )
            
                

        for platform in decorative_tiles:

            if platform[0]=="k":

                screen.blit(

                    tile_images["k"], 
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )
            elif platform[0]=="c":
        
                screen.blit(

                    cloud_image1,
                    (
                        platform[1].x - camera_x * 0.2,
                        platform[1].y
                    )
                )
            elif platform[0] == "h":
                screen.blit(

                    background_small_grass_image,
                    (
                        platform[1].x - camera_x,
                        platform[1].y 
                    )
                )
            elif platform[0] == "G":
                screen.blit(
                    background_big_grass_image,
                    (
                        platform[1].x - camera_x,
                        platform[1].y
                    )
                )
        for platform in moving_tiles:
            if platform["type"]=="m":
                screen.blit(

                    dirt_tile2,
                    (
                        platform["rect"].x-camera_x,
                        platform["rect"].y                
                    )
                )
        
        screen.blit(
            flag_image,
            (
                goal_rect.x - camera_x,
                goal_rect.y
            )
        )

        draw_player = True

        if invincible_timer > 0:
            if invincible_timer % 10 < 5:
                draw_player = False


        #draw player
        if draw_player:
            screen.blit(
                current_frame,
                (player_rect["rect"].x-camera_x,
                player_rect["rect"].y)
            )
        
    

        for enemy in enemies:
            screen.blit(
                enemy["image"],
                (
                    enemy["rect"].x - camera_x,
                    enemy["rect"].y
                )
            )
    


        for heart in hearts:
            screen.blit(
                heart_image,
                (
                    heart.x - camera_x,
                    heart.y
                    
                ) 
            )
        for heart in hearts[:]:
            if player_rect["rect"].colliderect(heart):

                hearts.remove(heart)
                player_health += 1


        coin_frame_index += coin_animation_speed
        if coin_frame_index >= len(coin_frames):
            coin_frame_index = 0
        current_coin_frame = coin_frames[int(coin_frame_index)]


        for coin in flying_coins:
            screen.blit(
                current_coin_frame,
                (
                    coin["x"] - camera_x,
                    coin["y"]
                )
            )

            
        for coin in coins:
            screen.blit(
                current_coin_frame,
                (
                    coin.x - camera_x,
                    coin.y
                )
            )
        for coin in coins[:]:
            if player_rect["rect"].colliderect(coin):

                coins.remove(coin)
                score+=1
                # coin_sound.play()


        for mushroom in mushrooms:
            screen.blit(
                mushroom_image1,
                (
                    mushroom["x"]-camera_x,
                    mushroom["y"]
                )
            )
        for particle in brick_particles:
            pygame.draw.rect(
                screen,
                (150,75,0),
            (
                particle["x"]-camera_x,
                particle["y"],
                10,
                10   
        )
        )
        score_text = font.render(
            f"Score: {score}",
            True,
            (255,255,255) 
        )
    
        screen.blit(score_text,(20,20))
        
        font = pygame.font.SysFont(None,40)
        
        for i in range(player_health):

            screen.blit(
                heart_image,
                (
                    20 + i * 40,
                    50
                )
            )
        for fire in firing_frames:
            screen.blit(
                fire_image,
                (
                    fire["x"]-camera_x ,
                    fire["y"]
                )
            )


    if game_state == "paused":
        screen.fill((20,20,20))
        pause_text = font.render(
            "PAUSED",
            True,
            (255,255,255)
        )

        resume_text = small_font.render(
            "Press ESC to Resume",
            True,
            (255,255,255)
        )
        
        pause_rect = pause_text.get_rect(
            center=(width//2,250)
        )
        resume_rect = resume_text.get_rect(
            center = (width//2,350)
        )
        screen.blit(pause_text,pause_rect)
        screen.blit(resume_text,resume_rect)
    if game_state == "game_over":
        screen.fill((0,0,0))
    
        game_over_text = font.render(
            "Game Over",
            True,
            (255,0,0)
        )
        
        restart_text = small_font.render(
            "Press R to Restart",
            True,
            (255,255,255)
        )
        
        game_over_rect = game_over_text.get_rect(
            center=(width//2,250)
        )

        restart_rect = restart_text.get_rect(
            center = (width//2,350)
        )
        
        screen.blit(game_over_text, game_over_rect)
        screen.blit(restart_text, restart_rect)
    pygame.display.update()


    clock.tick(60)
