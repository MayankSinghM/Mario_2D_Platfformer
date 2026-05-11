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


# player_image = pygame.image.load("assests/player.png")
# player_image = pygame.transform.scale(
#     player_image,
#     (player_rect.width, player_rect.height)
# )


mario_sheet = pygame.image.load("Mario1/Characters/Mario.png")


# mario_frame = mario_sheet.subsurface((0,0,32,32))
# mario_frame = pygame.transform.scale(
#     mario_frame,
#     (player_rect.width,player_rect.height)
# )


frame_index = 0
animation_speed = 0.1
mario_sheet_height = mario_sheet.get_height()
mario_sheet_width = mario_sheet.get_width()
run_frames = []
frame_width = 32
frame_height = 32
total_frames = mario_sheet_width // 32

for i in range(total_frames):
    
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
original_ground_image = pygame.image.load("assests/ground.png")

# player_x = 100
# player_y = 300

# player_width = 50
# player_height = 50


player_speed = 5

platforms = [
    pygame.Rect(200,400,200,30),
    pygame.Rect(500,350,200,30),
    pygame.Rect(800,250,150,30),
    pygame.Rect(1000, 200, 300, 20)
]

velocity_y = -15
gravity = 0.7
ground_y = 500
ground_image = pygame.transform.scale(
    original_ground_image,
    (5000,height-ground_y)
)

while running:
    width = screen.get_width()
    height = screen.get_height()
     
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        # if event.type == pygame.VIDEORESIZE:
        #     ground_image = pygame.transform.scale(
        #             original_ground_image,
        #             (5000,height-ground_y)
        #         )
            
    is_grounded = False
    is_moving = False
    velocity_y += gravity
    player_rect.y += velocity_y

    camera_x = player_rect.centerx - width // 2

    for platform in platforms:
        if player_rect.colliderect(platform):
            if velocity_y > 0:
                player_rect.bottom = platform.top
                velocity_y = 0

    keys = pygame.key.get_pressed()

    if player_rect.bottom >= ground_y:
        player_rect.bottom = ground_y
        velocity_y = 0
        is_grounded = True

    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
        is_moving = True

    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
        is_moving = True
        

    if keys[pygame.K_UP]:
        player_rect.y -= player_speed

    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed

    if keys[pygame.K_SPACE] and is_grounded:
        velocity_y = -12

    # if keys[pygame.K_UP]:
    #     player_y -= player_speed

    # if keys[pygame.K_DOWN]:
    #     player_y += player_speed
    
    if player_rect.x < 0:
        player_rect.x = 0

    if player_rect.right > ground_rect.width:
        player_rect.right = ground_rect.width
        
    if velocity_y > 15:
         velocity_y = 15 
    camera_x = max(0, player_rect.centerx - width // 2)
    screen.fill((107,140,255))
    # pygame.draw.rect(
    #     screen,
    #     (140, 59, 1),
    #     (0, ground_y,width,height-ground_y)
    # )
   
    if is_moving:
        frame_index += animation_speed
        if frame_index >=len(run_frames):
            frame_index = 0
    
    print(frame_index)
    screen.blit(
        run_frames[int(frame_index)],
        (player_rect.x-camera_x,
          player_rect.y)
    )
    # screen.blit(
    #     ground_image,
    #     (
    #         0,
    #         ground_rect.y
    #     )
    # )

    # screen.blit(
    #     grass_image,
    #     (
    #         player_rect.x-camera_x,
    #         ground_rect.y+25
    #     )
    # )
    # screen.blit(
    #     player_image,
    #     (
    #         player_rect.x-camera_x,
    #         player_rect.y
    #     )
    # )


    for platform in platforms:
        for x in range(
            platform.x,
            platform.right,
            tile_size
        ):
            screen.blit(
                dirt_tile3,
                (
                    x-camera_x,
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
