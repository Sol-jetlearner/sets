import pgzrun
import random
from time import time
TITLE="cheese GAME"
WIDTH=800
HEIGHT=600
cheeses=[]
lines=[]
starttime=0
totaltime=0
countcheese=0
numofcheese=10


def createcheeses():
    global starttime
    for i in range(0,numofcheese):
        cheese=Actor("cheese")
        cheese.pos=random.randint(50,750),random.randint(50,550)
        cheeses.append(cheese)
    starttime=time()
def draw():
    global starttime
    global totaltime
    screen.blit("eseehc",(0,0))
    number=10
    for a in cheeses:
        a.draw()
        screen.draw.text(str(number),(a.pos[0],a.pos[1]+20))
        number-=1
    for line in lines:
        screen.draw.line(line[0],line[1],"green")
    if countcheese<numofcheese:
        totaltime=time()-starttime
        screen.draw.text(str(round(totaltime,2)),(20,20),fontsize=40)
    else:
        screen.draw.text(str(round(totaltime,2)),(20,20),fontsize=40)
    
def update():
    pass

def on_mouse_down(pos):
    global countcheese,cheeses,lines
    if countcheese<numofcheese:
        if cheeses[countcheese].collidepoint(pos):
            if countcheese:
                lines.append((cheeses[countcheese-1].pos,cheeses[countcheese].pos))
            countcheese+=1
        else:
            lines=[]
            countcheese=0
                

createcheeses()
pgzrun.go()