import pygame
pygame.init()

screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("oops")

# pygame.draw.rect(screen,"red",(100,100,100,100))
class Rect():
    def __init__(self,x,y,w,h,c):
        self.xp=x
        self.yp=y
        self.w=w
        self.hp=h
        self.c=c
    def display(self):
       pygame.draw.rect(screen,self.c,(self.xp,self.yp,self.w,self.hp)) 

r=Rect(50,100,200,152,"pink")
r.display()
pygame.display.update()

x,y,c,r