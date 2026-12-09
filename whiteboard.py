import pygame as pg 
#from agents import Fish
import math
import numpy
import numpy.random as r

class Heat:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.surface = pg.Surface((1920,1020), pg.SRCALPHA)
    def draw(self, screen):
        screen.blit(self.surface, (0,0))
        self.surface.fill((0,0,0,0))
        pg.draw.circle(self.surface, 'purple', (self.x,self.y), 3)
        pg.draw.circle(self.surface, (255,55,0, 10), (self.x,self.y),200)
        pg.draw.circle(self.surface, (255,55,0, 20), (self.x,self.y),160)
        pg.draw.circle(self.surface, (255,55,0, 30), (self.x,self.y),120)
        pg.draw.circle(self.surface, (255,55,0, 40), (self.x,self.y),80)
        pg.draw.circle(self.surface, (255,55,0, 50), (self.x,self.y),40)


class Fish:
    def __init__(self, color, x, y, direction, w, c_p, c_s):
        self.x = x
        self.y = y
        self.color = color
        self.front = 30
        self.back = 50
        self.side = 10
        self.direction = direction % 360
        self.route = []

        self.v = [0,0]
        self.pos = [self.x,self.y]
        self.best_p = [self.x,self.y]
        self.r_p = 0
        self.r_s = 0
        self.best_s = [0,0]
        self.w = w
        self.c_p = c_p
        self.c_s = c_s
        self.best_p_score = 0
        self.best_s_score = 0
        self.new_score = 0
        
    def point(self):
        points = [
            (self.x, self.y - self.side),
            (self.x + self.front, self.y), 
            (self.x, self.y + self.side), 
            (self.x - self.back, self.y),
            (self.x - self.back + 10, self.y),
            (self.x - self.back, self.y - 5),
            (self.x - self.back, self.y + 5)]
        return points

    def rotate(self):
        done = []
        points = self.point()
        s = math.sin(math.radians(self.direction))
        c = math.cos(math.radians(self.direction))
        for i in range(len(points)):
            current = points[i]

            done.append(((current[0]-self.x)*c - (current[1]-self.y)*s + self.x,
                        (current[1]-self.y)*c + (current[0]-self.x)*s + self.y))
        
        return done

    def draw(self, screen):
        self.route.append((self.pos))
        points = self.rotate()
        pg.draw.polygon(screen, self.color, points)
        
        ## Debug, Blue = nose , Green = center ##
        pg.draw.circle(screen, 'blue', points[1], 3)
        pg.draw.circle(screen, 'green', (self.x,self.y),3)

    def temp(self, heat_sources):
        points = []
        for geyser in heat_sources:
            heat = (numpy.array(200-(math.sqrt((self.x - geyser.x)**2 + (self.y - geyser.y)**2))))/2
            if heat > 0:
                points.append(heat)
        self.new_score = sum(points)
        if self.new_score > self.best_p_score: 
            self.best_p_score = self.new_score
            self.best_p = self.pos
        return (self.best_p_score, self.best_p)


    def moves(self):
        self.r_p = r.random()
        self.r_s = r.random()

        self.v = [self.w*self.v[0] + self.c_p*self.r_p*(self.best_p[0] - self.pos[0]) + 
                                    self.c_s*self.r_s*(self.best_s[0] - self.pos[0]),
                self.w*self.v[1] + self.c_p*self.r_p*(self.best_p[1] - self.pos[1]) + 
                                    self.c_s*self.r_s*(self.best_s[1] - self.pos[1])]

        self.pos = [self.pos[0] + self.v[0],self.pos[1] + self.v[1]]

        self.x = self.pos[0]
        self.y = self.pos[1]

        if self.v[0] == 0:
            self.v[0] = 0.0000001
        self.direction = math.degrees(math.atan(self.v[1]/self.v[0]))
        
        if self.v[0] < 0:
            self.direction = 180+self.direction
        


        


SWARM_SIZE = 30
HEAT_SIZE = 20
heat_sources = []
fishes = []
for g in range(HEAT_SIZE):
    geyser = Heat(r.randint(120,1800), r.randint(120,900))
    heat_sources.append(geyser)
for f in range(SWARM_SIZE):
    fisk = Fish('red', r.randint(120,1800), r.randint(120,900), 90,     0.2, 0.01, 0.02)
    fishes.append(fisk)

best_s_score = 0
best_s = [0,0]

#Pygame setup
pg.init()
clock = pg.time.Clock()
screen = pg.display.set_mode((1920,1020))
pg.display.set_caption("John")

### Game loop ###
running = True
tick = 0
while tick<100:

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

    #laver to arrays til hvert partikkel med 'Random Coefficient, Particle og Swarm' værdi mellem 0 og 1 for denne itteration.

    #Regner denne itterations Velocity, Position og Score for hvert partikkel
    #v = numpy.array((w*v_x + c_p*r_p*(best_p_x - pos_x) + c_s*r_s*(best_s_x - pos_x),
    #                w*v_y + c_p*r_p*(best_p_y - pos_y) + c_s*r_s*(best_s_y - pos_y)))
    #pos+=v
    
    
    #hvis den laveste af de nye score er mindre end sværmens tidligere bedste score.
    #opdater sværmens bedste position og bedste score, til den nuværende position og score

    


    

    screen.fill((100,100,250)) 
    #screen.blit(surface, (0,0))
    #surface.fill((0,0,0))

    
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

    print(best_s)
    print(best_s_score)


    # Limit/fix frame rate (fps)
    clock.tick(10)
    tick += 1