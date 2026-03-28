import pygame
import random
import time
pygame.init()
score = 0
clock = pygame.time.Clock()
ST = time.time()
RIT = ["C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/Pencil.png","C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/CEREAL.png","C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/BOX.png","C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/BATTERY.png"]
NRIT = ["C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/pngtree-pizza-box-png-image_15897661.png"]
Screen = pygame.display.set_mode((1000,500))
pygame.display.set_caption("RECYCLING BIN GAME")
pygame.display.update()

R1 = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/ai-generated-nature-plant-green-bouquet-sunlit-ai-generated-photo (1).jpg")
R1 = pygame.transform.scale(R1,(1000,500))
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("C:/Users/vijay/OneDrive/Desktop/Python Game Developer/images/5575096.png")
        self.image = pygame.transform.scale(self.image,(65,80))
        self.rect = self.image.get_rect()
    
bin = Bin()

RI = pygame.sprite.Group()
NRI = pygame.sprite.Group()
AI = pygame.sprite.Group()
AI.add(bin)
class RITE(pygame.sprite.Sprite):
    def __init__(self,c):
        super().__init__()
        self.image = pygame.image.load(c)
        self.image = pygame.transform.scale(self.image,(30,40))
        self.rect = self.image.get_rect()
for i in range(40):
     REIT = RITE(random.choice(RIT))
     REIT.rect.x = random.randint(30,950)
     REIT.rect.y = random.randint(30,460)
     AI.add(REIT)
     RI.add(REIT)
class RITE(pygame.sprite.Sprite):
    def __init__(self,d):
        super().__init__()
        self.image = pygame.image.load(d)
        self.image = pygame.transform.scale(self.image,(40,50))
        self.rect = self.image.get_rect()
for i in range(20):
     NREIT = RITE(random.choice(NRIT))
     NREIT.rect.x = random.randint(30,950)
     NREIT.rect.y = random.randint(30,460)
     AI.add(NREIT)
     NRI.add(NREIT)
     






     
        


    















font = pygame.font.SysFont("Times New Roman", 35)





while True:
    clock.tick(110)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
    Screen.blit(R1,(0,0))
    AI.draw(Screen)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and bin.rect.x<900:
         bin.rect.x += 5
    if keys[pygame.K_LEFT] and bin.rect.x>5:
         bin.rect.x -= 5
    if keys[pygame.K_UP] and bin.rect.y>15:
         bin.rect.y -= 5
    if keys[pygame.K_DOWN] and bin.rect.y<410:
         bin.rect.y += 5
    RICL = pygame.sprite.spritecollide(bin,RI,True)
    NRICL= pygame.sprite.spritecollide(bin,NRI,True)
    for i in RICL:
        score = score + 10
    for i in NRICL:
        score = score - 15
    txt = font.render("Score:{}".format(score),True,"red")
    Screen.blit(txt,(0,0))
    if time.time() - ST >= 60:
        if score >= 275:
            tdt =  font.render("Well done U passed!!",True,"red")
            Screen.blit(tdt,(300,300))
        elif score < 275:
            tst = font.render("U LOST WOMP WOMP DEAL WITH IT",True,"red")
            Screen.blit(tst,(500,300))





    pygame.display.update()

