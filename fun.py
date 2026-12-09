import pygame as pg 
from agents import Fish
import math
import random as r

pg.init()
clock = pg.time.Clock()

screen = pg.display.set_mode((1920,1020))
pg.display.set_caption("Particle optimization")

stime = []
for i in range(r.randint(20,100)):
    fisk = Fish('cyan', r.randint(100,1800), r.randint(100,900), 5, r.randint(1,360))
    stime.append(fisk)
steam = []
for i in range(12):
    fiih = Fish('pink', 50*i + 200, 200, 5, 30*i)
    steam.append(fiih)
fih = Fish('red', 200, 100, 5, 45)
ffih = Fish('yellow', 400, 100, 5, 90)

### Game loop ###
running = True
tick = 0
score = 0
while running:

    ## Event loop  (handle keypresses etc.) ##
    events = pg.event.get()
    for event in events:

        # Close window (pressing [x], Alt+F4 etc.)
        if event.type == pg.QUIT:
            running = False
        
        # Keypresses
        elif event.type == pg.KEYDOWN:

            if event.key == pg.K_ESCAPE:
                running = False


    for fiih in steam:
        fiih.x += math.cos(math.radians(fiih.direction))*fiih.speed/10
        fiih.y += math.sin(math.radians(fiih.direction))*fiih.speed/10
    for fisk in stime:
        fisk.x += math.cos(math.radians(fisk.direction))*fisk.speed/10
        fisk.y += math.sin(math.radians(fisk.direction))*fisk.speed/10
        fisk.direction += 0.1


    
    ## Drawing ##
    screen.fill((0,0,0)) 

    fih.draw(screen)
    ffih.draw(screen)
    for fiih in steam:
        fiih.draw(screen)
    for fisk in stime:
        fisk.draw(screen)

    if tick < 6: print(steam[5].route)
    # Update window with newly drawn pixels
    pg.display.flip()

    # Limit/fix frame rate (fps)
    clock.tick(500)
    tick += 1