import pygame,random
pygame.init()
screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("Tiny Color Sprites")
clock=pygame.time.Clock()
c1,c2=(0,100,255),(255,50,50)  # Start colors
x,y=100,400                      # Player pos
pygame.time.set_timer(pygame.USEREVENT,2000)  # Custom event every 2s
r=True
while r:
 for e in pygame.event.get():
  if e.type==pygame.QUIT:r=False
  if e.type==pygame.USEREVENT:
   c1,c2=(random.randint(50,255),random.randint(50,255),random.randint(50,255)),\
         (random.randint(50,255),random.randint(50,255),random.randint(50,255))
 k=pygame.key.get_pressed()
 x-=5*(k[pygame.K_LEFT] and x>0)
 x+=5*(k[pygame.K_RIGHT]and x<750)
 y-=5*(k[pygame.K_UP]and y>0)
 y+=5*(k[pygame.K_DOWN]and y<550)
 screen.fill((0,0,0))
 pygame.draw.rect(screen,c1,(x,y,50,50))     # Player
 pygame.draw.rect(screen,c2,(600,200,40,40)) # Enemy
 pygame.display.flip()
 clock.tick(60)
pygame.quit();sys.exit()