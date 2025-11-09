import pygame
pygame.init()
screen = pygame.display.set_mode((600,400))
pygame.draw.circle(screen,(0,255,0), (130,130),75,0)
pygame.draw.circle(screen,(255,0,0), (200,180),100,1)
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    
    pygame.display.flip()