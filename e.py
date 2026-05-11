import pygame

pygame.init()

width = 1000
height = 600

screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
pygame.display.set_caption("Mario")

clock = pygame.time.Clock()

running = True

player_rect = pygame.Rect(100, 300, 50, 50)

player_speed = 5

velocity_y = 0
gravity = 0.5

ground_y = 500

while running:

    screen_width = screen.get_width()
    screen_height = screen.get_height()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed

    if keys[pygame.K_SPACE] and player_rect.bottom >= ground_y:
        velocity_y = -12

    velocity_y += gravity
    player_rect.y += velocity_y

    if player_rect.bottom >= ground_y:

        player_rect.bottom = ground_y

        velocity_y = 0

    if player_rect.left < 0:
        player_rect.left = 0

    if player_rect.right > screen_width:
        player_rect.right = screen_width

    screen.fill((107, 140, 255))

    pygame.draw.rect(
        screen,
        (140, 59, 1),
        (0, ground_y, screen_width, screen_height - ground_y)
    )

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        player_rect
    )

    pygame.display.update()

    clock.tick(60)

pygame.quit()