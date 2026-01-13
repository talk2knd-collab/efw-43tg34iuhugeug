import pgzrun
import random
from time import time

WIDTH=800
HEIGHT=600

satellites=[]
lines=[]
next_satellite=0

start_time=0
end_time=0
total_time=0

number_of_satellites=8

def create_satellite():
    global start_time
    for i in range(0,number_of_satellites):
        rocket=Actor("rocket")
        rocket.pos=random.randint(40,WIDTH-40),random.randint(40,HEIGHT-40)
        satellites.append(rocket)
    start_time=time()
    
def draw():
    screen.blit("background",(0,0))
    number=1
    for i in satellites:
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))
        i.draw()
        number+=1



    for i in lines:
        screen.draw.line(i[0],i[1],"white")
    
    if next_satellite < number_of_satellites:
        total_time=time()-start_time
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize=30)
    else:
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize=30)

def update():
    pass

def on_mouse_down(pos):
    global next_satellite, lines
    if next_satellite < number_of_satellites:
        if satellites[next_satellite].collidepoint(pos):
            if next_satellite:
                lines.append((satellites[next_satellite-1].pos, satellites[next_satellite].pos))
            next_satellite=next_satellite+1
        else:
            lines=[]
            next_satellite=[]







create_satellite()
pgzrun.go()



