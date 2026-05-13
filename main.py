import pygame
import math
import time

pygame.init()
width = 1000
height = 600

screen = pygame.display.set_mode((width,height),pygame.RESIZABLE)

clock = pygame.time.Clock()

pygame.display.set_caption("Mario")
running = True
camera_x = 0
player_rect = pygame.Rect(100,300,50,50)
player_rect.y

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

# jump_frame1 = mario_sheet.subsurface(16*14,0,32,32)
jump_frame2 = mario_sheet.subsurface(32*15 ,0,32,32)
# jump_frame1 = pygame.transform.scale(
#                                 jump_frame1,
#                                 (50,50))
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
ground_rect = pygame.Rect(0,500,5000,100)


world_map = [
"XXX...........XXXXXXXX..............XXXXXXXX...............XXXXXXXX...XXXXXXXXXXXXXXX...........................XXXXXXXXXXXX....XXXXXXXXXXXXXXXXX...XXXXXXXXXXXXXX",

".....XXXX..XXXXX....XXXXXXX.......XXX"

# "........................",

# "...........XX...........",

# "......XXX...............",
]
print(len(world_map[0]))


player_speed = 5
facing_right = True
platforms = []
# platforms = [
#     pygame.Rect(200,400,200,30),
#     pygame.Rect(500,350,200,30),
#     pygame.Rect(800,250,150,30),
#     pygame.Rect(1000, 200, 300, 30)
# ]

# x,y = 0,0
# for  row_index, row in enumerate(world_map):
#     for col_index,tile  in enumerate(row):
#         if tile == "X":
#             x = col_index * tile_size + 1000
#             y = 200
#             platforms.append(pygame.Rect(x,y,tile_size,tile_size))
#         else:
#             x += 100
#         x+=50
world_offset_y = 400
world_offset_x = 200
for row_index, row in enumerate(world_map):
    world_offset_y -= 10
    for col_index, tile in enumerate(row):

        if tile == "X":

            x = col_index * tile_size + world_offset_x

            y = row_index * tile_size +world_offset_y

            platforms.append(
                pygame.Rect(
                    x,
                    y,
                    tile_size,
                    tile_size
                )
            )

velocity_y = 0
gravity = 0.7
ground_y = 500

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

    if keys[pygame.K_UP]:
        player_rect.y -= player_speed

    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed

    
     
    # if keys[pygame.K_UP]:
    #     player_y -= player_speed

    # if keys[pygame.K_DOWN]:
    #     player_y += player_speed
    
    # for platform in platforms:
    #     if player_rect.colliderect(platform):
    #         #moving right
    #         if move_x > 0:

    #             player_rect.right = platform.left

    #         #moving left
    #         elif move_x < 0:

    #             player_rect.left = platform.right

    
    
    
    
    # player_rect.y += velocity_y
    for platform in platforms:

        if player_rect.colliderect(platform):
            # Falling onto platform
            if velocity_y > 0:
                player_rect.bottom = platform.top
                velocity_y = 0
                is_grounded = True

            #hitting underside
            elif velocity_y <0 and player_rect.top < platform.bottom:
                player_rect.top = platform.bottom
                velocity_y = 0
    
    if keys[pygame.K_SPACE] and is_grounded:
        velocity_y = -12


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
    screen.blit(
        current_frame,
        (player_rect.x-camera_x,
        player_rect.y)
    )
   

    # for platform in platforms:
    #     for x in range(
    #         platform.x,
    #         platform.right,
    #         tile_size
    #     ):
    #         screen.blit(
    #             dirt_tile3,
    #             (
    #                 x-camera_x,
    #                 platform.y
    #             )
    #         )

    for platform in platforms:

        screen.blit(

            dirt_tile3,

            (
                platform.x - camera_x,
                platform.y
            )
    )

    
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
