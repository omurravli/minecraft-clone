from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
player = FirstPersonController()
Sky()

mouse.visible = False
cursor = Entity(
    parent=camera.ui,
    model="quad",
    color=color.black,
    scale=0.02
) 


boxes = []
for i in range(20):
    for j in range(20):
        box = Button(color=color.white, model="cube", position=(j,0,i), texture="grass.jpg", parent=scene, origin_y=0.5)
        boxes.append(box)

def input(key):
    for box in boxes:
        if box.hovered:
            if key == "left mouse down":
                new = box = Button(color=color.white, model="cube", position=box.position + mouse.normal, texture="grass.jpg", parent=scene, origin_y=0.5)
                boxes.append(new)
            if key == "right mouse down":
                boxes.remove(box)
                destroy(box)
            
app.run()