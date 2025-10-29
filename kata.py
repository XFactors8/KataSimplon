#EXERCICE 1

turned_on_lights = set()
#set cree un tableau de valeur unique et non modifiable
#on ne peut que ajouter ou retirer des éléments dans le tableau sans pouvoir les modifier
#Meilleure performance que un tableau classique []

def turn_on(start,end):
    for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            turned_on_lights.add((x,y))

def turn_off(start,end):
    for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            turned_on_lights.discard((x,y))  
            #discard ne crée pas d'erreur si aucune valeur n'est trouver
            #pas de besoin de if pour vérifier si la lumière est allumé (présente dans le tableau)

def toggle(start, end):
    for x in range(start[0], end[0]+1):
        for y in range(start[1], end[1]+1):
            if (x,y) in turned_on_lights:
                turned_on_lights.remove((x,y))
            else:
                turned_on_lights.add((x,y))

###
turn_on((887,9),(959,629))
turn_on((454,398),(844,448))
turn_off((539,243),(559,965))
turn_off((370,819),(676,868))
turn_off((145,40),(370,997))
turn_off((301,3),(951,908))
toggle((720,196),(897,994))
toggle((831,394),(904,860))
####
print(len(turned_on_lights))