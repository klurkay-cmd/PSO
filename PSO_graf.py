import matplotlib.pyplot as plt
import math
import numpy
import numpy.random as r

plt.ion()

# funktion der spreder partikler tilfældigt mellem 0 og 50
def spread(amount):
    x1,x2 = 0, 50 # x1 til x2 er Definitionsmængden af grafen
    particles_spread = r.uniform(x1,x2, amount) # partikler bliver fordelt indefor definitionsmængden
    return particles_spread

# funct er en funktion som tager en liste af x-værdier og sætter dem gennem linjens funktion.
# den returnerer y-værdierne til x-værdierne.
def funct(xlist):
    ylist = []
    for i in range(len(xlist)):
        x = xlist[i]
        if x <= -1:
            y = 100
            ylist.append(y)
        elif x <= 32:
            y = -0.00054*math.pow(x,4)+0.024*math.pow(x,3)-0.1*math.pow(x,2)-5.7*x+67
            ylist.append(y)
        else:
            y = 22 + 7*math.log(x-27)
            ylist.append(y)  
    return ylist

# Graph klassen laver lister med 1000 x-værdier og y-værdier.
# Har en funktion til at kunne tegnes som rød linje i pyplot.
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

"""Particle Swarm Optimization (PSO)"""

SWARM_SIZE = 50
n = 30
w = 0.2
c_p = 0.2
c_s = 0.4

plt.xlim((-100,200))
plt.ylim((-10,60))
# graph laver linjen
graph = Graph()
graph.draw()
# dots er partiklerne på linjen
dotx = spread(SWARM_SIZE)
doty = funct(dotx)
dots = plt.plot(dotx, doty, marker='o', ls='')[0]
plt.show()
plt.pause(1)


#Laver 3 arrays med hver partikkels positions værdi, velocity værdi og score værdi
"""Btw, positionsværdien er en (x,y)-værdi. velocity værdien starter med at være (0,0) for alle partikler. score værdien værdien er en varmesignatur regnet på en tbd måde"""
pos = spread(SWARM_SIZE) 
v = numpy.zeros(numpy.shape(pos))
best_p_score = numpy.array(funct(pos))


best_p = pos #Sæt Best_p til partiklens position ved laveste score. (I den første itteration er alle partikler på deres laveste punkt)
best_s = pos[numpy.argmin(best_p_score)] #Sæt Best_s til den position partikklet i sværmen med laveste score har.
best_s_score = numpy.min(best_p_score) #Sæt Best_s_score til Den laveste y-værdi i sværmen



for i in range(n): #For loop der kører n gange

    #laver to arrays til hvert partikkel med 'Random Coefficient, Particle og Swarm' værdi mellem 0 og 1 for denne itteration.
    r_p = r.uniform(0, 1, SWARM_SIZE)
    r_s = r.uniform(0, 1, SWARM_SIZE)


    #Regner denne itterations Velocity, Position og Score for hvert partikkel
    v = numpy.array(w * v + c_p * r_p * (best_p - pos) + c_s * r_s * (best_s - pos))
    pos+=v
    new_score = numpy.array(funct(pos))

    #for hvert partikkel, hvis denne iterrations score er bedre end de forrige.
    #opdaterer partiklets bedste position og bedste score, til den nuværende position og score.
    for particle in range(SWARM_SIZE): 
        if new_score[particle] < best_p_score[particle]:
            best_p[particle] = pos[particle]
            best_p_score[particle] = new_score[particle]
    
    #hvis den laveste af de nye score er mindre end sværmens tidligere bedste score.
    #opdater sværmens bedste position og bedste score, til den nuværende position og score
    if numpy.min(new_score) < best_s_score: 
        best_s = pos[numpy.argmin(new_score)] 
        best_s_score = numpy.min(new_score) 

    print(f'Iterration {i+1} \tLaveste y-værdi: {best_s_score}')

    #Opdaterer partiklernes position visuelt i grafen
    dots.remove()
    dots = plt.plot(pos, funct(pos), marker='o', ls='')[0]
    plt.pause(0.5)
