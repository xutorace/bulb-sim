import pygame
import time
import pygame
pygame.init()
screen=pygame.display.set_mode((300,300))
pygame.display.set_caption("bulb")
bulboff=pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\bulb1.png")
bulboff=pygame.transform.scale(bulboff,(247,245))
run=True
while run:
    event=pygame.event.poll()
    if event.type==pygame.QUIT:
            run = False
            pygame.quit()
    if event.type==pygame.MOUSEBUTTONDOWN:
        bulbon=pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\bulb2.png")
        screen.fill("white")
        screen.blit(bulbon,(0,0))
        pygame.display.update() 

    elif event.type==pygame.MOUSEBUTTONUP:
        bulboff=pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\bulb1.png")
        bulboff=pygame.transform.scale(bulboff,(247,245))
        screen.fill("white")
        screen.blit(bulboff,(0,0))
        pygame.display.update() 