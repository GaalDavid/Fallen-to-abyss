



import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

key_press_time = None
key_hold_duration = 0

running = True

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Key pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                key_press_time = pygame.time.get_ticks()
                print(key_press_time)

        # Key released
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_SPACE and key_press_time is not None:
                key_hold_duration = pygame.time.get_ticks() - key_press_time

                print(f"Held for: {key_hold_duration / 1000:.2f} seconds")

                key_press_time = None

    screen.fill((30, 30, 30))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()