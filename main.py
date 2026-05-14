import pygame
import math
import time

pygame.init()
width = 1000
height = 600
velocity_y = 0
gravity = 0.5
ground_y = 500

screen = pygame.display.set_mode((width,height),pygame.RESIZABLE)

clock = pygame.time.Clock()

pygame.display.set_caption("Mario")
running = True
camera_x = 0
player_rect = pygame.Rect(100,300,50,50)


mario_sheet = pygame.image.load("Mario1/Characters/Mario.png")


frame_index = 0
animation_speed = 0.1
mario_sheet_height = mario_sheet.get_height()
mario_sheet_width = mario_sheet.get_width()


idle_frame1 = mario_sheet.subsurface(32*8,0,32,32)
idle_frame1 = pygame.transform.scale(
                        idle_frame1,
                        (50,50))
idle_frames = [idle_frame1]

run_frames = []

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




OverWorld_image = pygame.image.load("Mario1\Tilesets\OverWorld.png")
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
dirt_tile4 = OverWorld_image.subsurface((64, 0, 16, 16))

dirt_tile1 = pygame.transform.scale(
    dirt_tile1,
    (50,50)
)

dirt_tile3 = pygame.transform.scale(
    dirt_tile3,
    (50,50)
)
grass_image = pygame.transform.scale(
    grass_image,
    (50,50)
)


castle_image = pygame.image.load("Mario1\Tilesets\Castle.png") 
castle_image = pygame.transform.scale(
    castle_image,
    (100,100)
)

cloud_image = pygame.image.load("Mario1\Tilesets\cloud.jpg")
cloud_image1 = cloud_image.subsurface((150,250,850,300))
cloud_image1 = pygame.transform.scale(
    cloud_image1,
    (200,100)
)
cloud_image = pygame.transform.scale(
    cloud_image,
    (100,100)
)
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
coin_frame_index = 0
coin_animation_speed = 0.15
ground_rect = pygame.Rect(0,500,5000,100)

# enemies_images = []
# enemy_sheet = pygame.image.load("Mario1\Characters\Enemies.png")
# for i in range(1,10):
#     frame = enemy_sheet.subsurface(
#         i*frame_width,
#         0,
#         frame_width,
#         frame_height
#     )
#     frame = pygame.transform.scale(
#         frame,
#         (50,50)
#     )
#     enemies_images.append(frame)
# enemy = {
#     "rect": pygame.Rect(x,y,50,50),
#     "speed": 2,
#     "direction": -1
# }

world_map = [
    
"......c.........c...........c............c...........c..................c.........c........c.....",

".......o.....o.....o........o.......o........o......o....o...o.......o........o..........o...o...o",

"gg......o.....bbbbbb....o.........bbbbbb....o.......ggggggg.........bbbbbbb....o.....ggg..........",

"....bbbb..ggggg........bbbbbbbb......o......ggggg....o......bbbbbbbb.............ggggggg........o ..",

"..k...o.....k.....o......k....o......k..........o.......o......k........o.........k....................k.",





# "......XXX........... ....",
]

score = 0
coins = []
solid_tiles = []
decorative_tiles = []
tile_images = {

    "g": grass_tile,
    "d": dirt_tile3,
    "c": cloud_image,
    "k": castle_image,
    # "b": brick_tile,
    # "c": coin_tile,
    # "e": enemy_tile

}
print(len(world_map[0]))


player_speed = 10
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
        
        elif tile == "g":
        
            x = col_index * tile_size + world_offset_x

            y = row_index * row_gap + world_offset_y 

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

        elif tile == "c":
            x = col_index * tile_size + world_offset_x
            y = row_index * row_gap + world_offset_y
            decorative_tiles.append(("c",
                pygame.Rect(
                    x,
                    y,
                    tile_size,
                    tile_size)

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







while running:
    width = screen.get_width()
    height = screen.get_height()
    # print(player_rect.bottom)
    move_x = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        
            
    is_grounded = False
    is_moving = False

    camera_x = player_rect.centerx - width // 2


    keys = pygame.key.get_pressed()
    if player_rect.bottom >= ground_y:
        player_rect.bottom = ground_y
        
        velocity_y = 0
        is_grounded = True
    

    if keys[pygame.K_LEFT]:
        move_x = -player_speed
        is_moving = True
        facing_right = False

    if keys[pygame.K_RIGHT]:

        move_x = player_speed
        
        is_moving = True
        facing_right = True

    player_rect.x += move_x

    

    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed

    for platform in solid_tiles:
        # if platform[0]=="k" or platform[0]=="c":
        #     continue
        if player_rect.colliderect(platform[1]):
            # Falling onto platform
            if velocity_y > 0:
                player_rect.bottom = platform[1].top
                velocity_y = 0
                is_grounded = True

            #hitting underside
            elif velocity_y <0 and player_rect.top < platform[1].bottom:
                player_rect.top = platform[1].bottom
                velocity_y = 0
    
    

    if keys[pygame.K_SPACE] and is_grounded:
        velocity_y = -15
    if keys[pygame.K_UP] and is_grounded:
        player_rect.y -= player_speed

    velocity_y += gravity
    player_rect.y += velocity_y
    if player_rect.x < 0:
        player_rect.x = 0

    if player_rect.right > ground_rect.width:
        player_rect.right = ground_rect.width
        
    if velocity_y > 15:
         velocity_y = 15 
    camera_x = max(0, player_rect.centerx - width // 2)
    screen.fill((107,140,255))
    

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
    if player_rect.y<=0:
        player_rect.y = 0

    for platform in solid_tiles:
        
        if platform[0]=="b":

            screen.blit(

                dirt_tile3,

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

    screen.blit(
        current_frame,
        (player_rect.x-camera_x,
        player_rect.y)
    )
    coin_frame_index += coin_animation_speed
    if coin_frame_index >= len(coin_frames):
        coin_frame_index = 0
    current_coin_frame = coin_frames[int(coin_frame_index)]
    for coin in coins:
        screen.blit(
            current_coin_frame,
            (
                coin.x - camera_x,
                coin.y
            )
        )
    for coin in coins[:]:
        if player_rect.colliderect(coin):

            coins.remove(coin)
            score+=1
    font = pygame.font.SysFont(None,40)

    score_text = font.render(
        f"Score: {score}",
        True,
        (255,255,255)
    )
    screen.blit(score_text,(20,20))
    for  x in range(0,5000, tile_size):
        for y in range(
            ground_rect.y + tile_size,
            height,
            tile_size+50
        ):
            screen.blit(

                grass_tile,
                (
                    x-camera_x,
                    y-50
                )
            )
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


    pygame.display.update()


    clock.tick(60)
