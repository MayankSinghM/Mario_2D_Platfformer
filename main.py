import pygame
import math
import time

pygame.init()
width = 1000
height = 600
velocity_y = 0
gravity = 0.5
ground_y = 500
player_health = 3
player_state = "small"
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
teleport_image = pygame.image.load("Mario1\Tilesets\eleport.jpg")
small_pipe_image = pygame.transform.scale(
    pipe_image,
    (50,50)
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
    (100,100)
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
                                     (110,110))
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
ground_rect = pygame.Rect(0,500,5000,100)
count = 0
enemies_images = []
enemies = []
damage_cooldown = 0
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
     
}
world_map = [
    
"......c.........c...........c............c...........c..................c.........c........c.....",

".......o.....o.....o........o.......o........o......o....o...o.......o........o..........o...o...o",

"mmm.......or............bbbbbb....o.....bgbgb....bbbbbb....o.......ggggggger.........bbbbbbb....o.....gggqq..........",

".....bqqqbe.......................ggggge................bqbqbqb......o.......................mmmm....o......bqbqbe......bqbq.......ggggqe........or..",

".......o....P.........P..o.....P........o.k...........P......o....k..oP......P....o..........k........P......P.....f.k.",

"........e....e.......................e..............e.........................e..........e.........................",

"hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

"hhhhhhhhhhhhhhhhhhhhhhh"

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

print(len(world_map[0]))
goal_rect = None
current_enemy_frame = enemies_images[2]
player_speed = 5
countdown = 0
facing_right = True
platforms = []

world_offset_y = 350
world_offset_x = 200

world_offset_y = 0
world_offset_x = 200
row_gap =  100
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
            
            x = col_index * tile_size + world_offset_x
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
            # print(y)
            solid_pipe_tiles.append(("P",
                    pygame.Rect(
                        x,
                        y,
                        tile_size+50,
                        tile_size+50)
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
            x = col_index * tile_size
            y = ground_rect.y
            solid_tiles.append(("h",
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
            goal_rect = pygame.Rect(
                x,
                y,
                tile_size,
                tile_size+50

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





while running:
    if player_health<=0:
        player_rect["rect"].x = spawn_x
        player_rect["rect"].y = spawn_y
        velocity_y = 0
        player_health = 3
    width = screen.get_width()
    height = screen.get_height()
    # print(player_rect["rect"].bottom)
    move_x = 0
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        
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

    # target_camera_x = player_rect["rect"].centerx - width // 2
    #falling death
    if player_rect["rect"].y > height+200:
        player_rect["rect"].x = spawn_x
        player_rect["rect"].y = spawn_y
        velocity_y = 0
        player_health = 3
    

    keys = pygame.key.get_pressed()
    # if player_rect["rect"].bottom >= ground_y:
    #     player_rect["rect"].bottom = ground_y
        
    #     velocity_y = 0
    #     is_grounded = True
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

    for platform in interactive_tiles:
        
        if player_rect["rect"].colliderect(platform["rect"]):
            # print("true")
            # print(player_rect["rect"])
            # print(platform["rect"])
            rect = platform["rect"]
            if velocity_y > 0:
                player_rect["rect"].bottom = platform["rect"].top
                velocity_y = 0
                is_grounded = True
            if velocity_y < 0 and player_rect["rect"].top < platform["rect"].bottom:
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
        rect = platform[1]
        # print(player_rect["rect"].bottom)
        if player_rect["rect"].colliderect(rect):
            # print("solid_tiles")
            if velocity_y < 0 and player_rect["rect"].top < rect.bottom:
                player_rect["rect"].top = rect.bottom
                velocity = 0
                if player_state == "big":
                    if platform in breakable_tiles:
                        solid_tiles.remove(platform)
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
                    elif move_x < 0 and player_rect["rect"].left <= rect.right:
                        player_rect["rect"].left = rect.right
                        velocity_y = 0
  
    
    #solid pipe tiles vertical movement
    for platform in solid_pipe_tiles:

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


    if player_rect["rect"].colliderect(goal_rect):
        print("Level Complete")
    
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
                else:
                    if damage_cooldown == 0:
                        
                        # print(f"player damaged")
                        player_health-=1
                        # print(player_health)
                        damage_cooldown = 49
                    # damage_sound.play()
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

   
    if player_health <= 0:

        print("GAME OVER")
        score = 0 
        # game_over_sound.play()
    
    
    

    
    #player animation
    if keys[pygame.K_SPACE] and is_grounded:
        if player_state == "big":
            velocity_y = -15
        else:
           
            velocity_y = -13
                    # jump_sound.play()

    if keys[pygame.K_UP] and is_grounded:
      
        velocity_y = -10
       
    velocity_y += gravity
    player_rect["rect"].y += velocity_y
    
    
    

    # velocity_y += gravity
    # player_rect["rect"].y += velocity_y
    # print(a-player_rect["rect"].y)
    if player_rect["rect"].x < 0:
        player_rect["rect"].x = 0

    if player_rect["rect"].right > ground_rect.width+1080:
        for i in range(3000):
            print(i)
        player_rect["rect"].right = 0
        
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

        elif platform[0] == "h":
            screen.blit(

                grass_tile,
                (
                    platform[1].x - camera_x,
                    platform[1].y 
                )
            )
        elif platform[0] == "P":
            # print(platform[1].y)
            screen.blit(
                big_pipe_image,
                (
                    platform[1].x - camera_x,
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
    
    for x in range(0, 5000, tile_size):

        for y in range(
            ground_rect.y + tile_size,
            height,
            tile_size
        ):

            screen.blit(

                dirt_tile1,

                (
                    x - camera_x,
                    y
                )
            )
    font = pygame.font.SysFont(None,40)
    
    for i in range(player_health):

        screen.blit(
            heart_image,
            (
                20 + i * 40,
                50
            )
        )
    

    pygame.display.update()


    clock.tick(60)
