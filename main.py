# Example file showing a basic pygame "game loop"
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((640, 640))

penguin_img = pygame.image.load('penguin.png').convert_alpha()
penguin_img = pygame.transform.scale(penguin_img,
                                     (penguin_img.get_width() / 20,
                                      penguin_img.get_height() / 20))

running = True 
moving_down = False
moving_up = False
moving_left = False
moving_right = False


x = 320
y = 320
clock = pygame.time.Clock()


delta_time = 0.1


while running: 
    screen.fill('#000000')
    screen.blit(penguin_img, (x, y))

    if moving_down:
        y += 50 * delta_time
    if moving_up:
        y -= 50 * delta_time
    if moving_left:
        x -= 50 * delta_time
    if moving_right:
        x += 50 * delta_time
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                moving_down = True
            if event.key == pygame.K_UP:
                moving_up = True
            if event.key == pygame.K_LEFT:
                moving_left = True
            if event.key == pygame.K_RIGHT:
                moving_right = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                moving_down = False
            if event.key == pygame.K_UP:
                moving_up = False
            if event.key == pygame.K_LEFT:
                moving_left = False
            if event.key == pygame.K_RIGHT:
                moving_right = False
        # if event.key == pygame.K_DOWN:
        #     y += 50 * delta_time
        # if event.key == pygame.K_UP:
        #     y -= 50 * delta_time
        # if event.key == pygame.K_LEFT:
        #     x -= 50 * delta_time
        # if event.key == pygame.K_RIGHT:
        #     x += 50 * delta_time
            
    
    pygame.display.flip()
    delta_time = clock.tick(60) / 1000
    delta_time = max(0.001, min(0.1, delta_time))

pygame.quit()