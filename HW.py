import pygame
def main():
    pygame.init()
    s_width, s_height = 500,500
    screen = pygame.display.set_mode((s_width, s_height))
    pygame.display.set_caption("Colour changing sprite")

    colors = {"red":pygame.Color('red'), "blue":pygame.Color('blue'), "green":pygame.Color('green'), 'yellow': pygame.Color('yellow'), 'white': pygame.Color('white')}
    current_color = colors['white']

    x, y = 60, 80
    sprite_width, sprite_height = 75, 50
    clock = pygame.time.Clock()

    done=False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pressed_key = pygame.key.get_pressed()
        if pressed_key[pygame.K_LEFT]:
            x-=3
        if pressed_key[pygame.K_RIGHT]:
            x+=3
        if pressed_key[pygame.K_UP]:
            y-=3
        if pressed_key[pygame.K_DOWN]:
            y+=3

        x = min(max(0,x), s_width - sprite_width)
        y = min(max(0,y), s_height - sprite_height)

        if x==0:
            current_color = colors['blue']
        elif y == 0:
            current_color = colors['red']
        elif x == s_width - sprite_width:
            current_color = colors['yellow']
        elif y == s_height - sprite_height:
            current_color = colors['green']
        else:
            current_color = colors['white']

        screen.fill((100,75,50))
        pygame.draw.rect(screen, current_color, (x, y, sprite_width, sprite_height))
        pygame.display.flip()
        clock.tick(90)
    pygame.quit()

if __name__ == "__main__":
    main()