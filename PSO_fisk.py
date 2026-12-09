import pygame as pg 
from agents import Fish, Heat
import math
import numpy
import numpy.random as r
        


        

# opsætning af fisk og varmekilder
SWARM_SIZE = 30
HEAT_SIZE = 30
heat_sources = []
fishes = []
for g in range(HEAT_SIZE):
    geyser = Heat(r.randint(120,1800), r.randint(120,900))
    heat_sources.append(geyser)
for f in range(SWARM_SIZE):
    fisk = Fish('yellow', r.randint(120,1800), r.randint(120,900), 90,     0.9999, 0.1, 0.2)
    fishes.append(fisk)
best_s_score = 0
best_s = [0,0]

#Pygame setup
pg.init()
clock = pg.time.Clock()
screen = pg.display.set_mode((1920,1020))
pg.display.set_caption("PSO med fisk")

### Game loop ###
running = True
itterations = 0
speed = 10
while running == True:

    ## Event loop
    events = pg.event.get()
    for event in events:

        # Luk vinduet (at trykke [x], Alt+F4 m.m.)
        if event.type == pg.QUIT:
            running = False
        
        # Keypresses
        elif event.type == pg.KEYDOWN:

            if event.key == pg.K_ESCAPE:
                running = False
            elif event.key == pg.K_p:
                print(best_s_score, best_s)
                speed = 0.1
                

    


    
    ## Tegne varmekilder, regne partiklernes nye værdier og tegne fiskene
    screen.fill((100,100,250)) 

    for geyser in heat_sources:
        geyser.draw(screen)
    
    scores_to_check = []
    for fisk in fishes:
        k = fisk.temp(heat_sources)
        scores_to_check.append(k)
    for i in range(len(scores_to_check)):
        check = scores_to_check[i]
        if check[0] > best_s_score:
            best_s_score = check[0]
            best_s = check[1]
    for fisk in fishes:
        fisk.best_s = best_s
        fisk.best_s_score = best_s_score
        fisk.moves()
        fisk.draw(screen)

    pg.display.flip()



    # kontrol af framerate og 
    clock.tick(speed)
    itterations += 1