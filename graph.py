import matplotlib.pyplot as plt
import math
import numpy as np
import numpy.random as r

plt.ion()

def spawndot(amount):
    x1,x2 = 0, 50 # x1 til x2 er Definitionsmængden af grafen
    pop = r.uniform(x1,x2, amount) # partikler bliver fordelt indefor definitionsmængden
    return pop
def funct(xlist):
    ylist = []
    for i in range(len(xlist)):
        x = xlist[i]
        if x <= -1:
            y = 100
            ylist.append(y)
        elif x <= 32:
            y = -0.00054*math.pow(x,4)+0.024*math.pow(x,3)-0.1*math.pow(x,2)-5.7*x+57
            ylist.append(y)
        else:
            y = 12 + 7*math.log(x-27)
            ylist.append(y)  
    return ylist

class Dots:
    def __init__(self, particles, turns, w, c1, c2):
        self.particles = particles
        self.turns = turns
        self.w = w
        self.c1 = c1
        self.c2 = c2

class Graph:
    def __init__(self):
        self.listx=[]
        self.listy=[]

        for t in range(1000):
            x = t/20
            self.listx.append(x)
        self.listy = funct(self.listx)


    def draw(self):
        line = plt.plot(self.listx,self.listy, 'r-')
        plt.xlabel = "x"
        plt.ylabel = "y"
        
    def findy(self, x):
        t = self.listx.index(x)
        y = self.listy[t]
        return y


partics = Dots(100,30,0.02,1,2)
graph = Graph1()
graph.draw()
dotx = spawndot(partics.particles)
doty = funct(dotx)
dots = plt.plot(dotx, doty, marker='o', ls='')[0]
plt.show()
plt.pause(1)
#first frame plotted

"""Particle Swarm Optimization (PSO)"""
POP_SIZE = partics.particles
MAX_ITER = partics.turns
w = partics.w
c1 = partics.c1
c2 = partics.c2

particles = spawndot(partics.particles) #generating a set of particles
velocities = np.zeros(np.shape(particles)) #velocities of the particles
gains = -np.array(funct(particles)) #calculating function values for the population

best_positions = np.copy(particles) #it's our first iteration, so all positions are the best
swarm_best_position = particles[np.argmax(gains)] #x with the highest gain
swarm_best_gain = np.max(gains) #highest gain

l = np.empty((MAX_ITER, POP_SIZE)) #array to collect all pops to visualize afterwards

for i in range(MAX_ITER):

    l[i] = np.array(np.copy(particles)) #collecting a pop to visualize

    r1 = r.uniform(0, 1, POP_SIZE) #defining a random coefficient for personal behavior
    r2 = r.uniform(0, 1, POP_SIZE) #defining a random coefficient for social behavior
    
    velocities = np.array(w * velocities + c1 * r1 * (best_positions - particles) + c2 * r2 * (swarm_best_position - particles)) #calculating velocities

    particles+=velocities #updating position by adding the velocity

    new_gains = -np.array(funct(particles)) #calculating new gains

    idx = np.where(new_gains > gains) #getting index of Xs, which have a greater gain now
    best_positions[idx] = particles[idx] #updating the best positions with the new particles
    gains[idx] = new_gains[idx] #updating gains

    if np.max(new_gains) > swarm_best_gain: #if current maxima is greateer than across all previous iters, than assign
        swarm_best_position = particles[np.argmax(new_gains)] #assigning the best candidate solution
        swarm_best_gain = np.max(new_gains) #assigning the best gain

    print(f'Iteration {i+1} \tGain: {swarm_best_gain}')

    dots.remove()
    dots = plt.plot(particles, funct(particles), marker='o', ls='')[0]
    plt.pause(0.5)
    


