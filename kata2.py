#EXERCICE 2

lights = dict()


def increase_brightness(start, end):
     for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            lights[(x,y)] = lights.get((x,y),0) + 1
#ici ',0' permet de créer lights[(x,y)] = 0 si lights[(x,y)] n'existe pas dans le tableau

def decrease_brightness(start, end):
     for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            if lights.get((x,y),0) > 0:
                lights[(x,y)] = lights.get((x,y),0) - 1

def toggle(start, end):
     for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            lights[(x,y)] = lights.get((x,y),0) + 2


###
increase_brightness((887,9),(959,629))
increase_brightness((454,398),(844,448))
decrease_brightness((539,243),(559,965))
decrease_brightness((370,819),(676,868))
decrease_brightness((145,40),(370,997))
decrease_brightness((301,3),(951,908))
toggle((720,196),(897,994))
toggle((831,394),(904,860))
###

total_brightness = 0
for value in lights.values():
    total_brightness+= value

print(total_brightness)