import pygame as pg 

import math
import numpy
import numpy.random as r

#Class der har variabler og en draw funktion til alle varmekilder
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

#Class til alle fisk i sværmen
class Fish:
    # de forskellige variabler der bruges, defineres
    def __init__(self, color, x, y, direction, w, c_p, c_s):
        self.x = x
        self.y = y
        self.color = color
        self.front = 12
        self.back = 20
        self.side = 4
        self.direction = direction % 360
        self.route = []


        self.v = [0,0]
        self.pos = [self.x,self.y]
        self.best_p = [self.x,self.y]
        self.r_p_x = 0
        self.r_s_x = 0
        self.r_p_y = 0
        self.r_s_y = 0
        self.best_s = [0,0]
        self.w = w
        self.c_p = c_p
        self.c_s = c_s
        self.best_p_score = 0
        self.best_s_score = 0
        self.new_score = 0

    # funktion der laver punkter til at kunne tegne fisken
    def point(self):
        points = [
            (self.x, self.y - self.side),
            (self.x + self.front, self.y), 
            (self.x, self.y + self.side), 
            (self.x - self.back, self.y),
            (self.x - self.back + self.side, self.y),
            (self.x - self.back, self.y - self.side/2),
            (self.x - self.back, self.y + self.side/2)]
        return points
    
    # funktion der drejer fisken så den peger i retning af dens velocity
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

    # Funktion, som tegner fiskene på skærmen
    def draw(self, screen):
        self.route.append((self.pos))
        points = self.rotate()
        pg.draw.polygon(screen, self.color, points)
        
        ## Debug, Blue = nose , Green = center ##
        #pg.draw.circle(screen, 'blue', points[1], 1)
        #pg.draw.circle(screen, 'green', (self.x,self.y), 1)

    # Funktion, giver fiskene point for hvor varmt det er på deres position
    def temp(self, heat_sources):
        points = []
        for geyser in heat_sources:
            heat = numpy.array(200-(math.sqrt((self.x - geyser.x)**2 + (self.y - geyser.y)**2)))/2
            if heat > 0:
                points.append(heat)
        self.new_score = sum(points)
        if self.new_score > self.best_p_score: 
            self.best_p_score = self.new_score
            self.best_p = self.pos
        return (self.best_p_score, self.best_p)

    # Funktion til at regne positionen for næste itteration
    def moves(self):
        self.r_p_x = r.random()
        self.r_s_x = r.random()
        self.r_p_y = r.random()
        self.r_s_y = r.random()

        self.v = [self.w*self.v[0] + self.c_p*self.r_p_x*(self.best_p[0] - self.pos[0]) + 
                                    self.c_s*self.r_s_x*(self.best_s[0] - self.pos[0]),
                self.w*self.v[1] + self.c_p*self.r_p_y*(self.best_p[1] - self.pos[1]) + 
                                    self.c_s*self.r_s_y*(self.best_s[1] - self.pos[1])]

        self.pos = [self.pos[0] + self.v[0],self.pos[1] + self.v[1]]

        self.x = self.pos[0]
        self.y = self.pos[1]

        if self.v[0] == 0:
            self.v[0] = 0.0000001
        self.direction = math.degrees(math.atan(self.v[1]/self.v[0]))
        if self.v[0] < 0:
            self.direction = 180+self.direction
