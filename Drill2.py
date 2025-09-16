from pico2d import *

import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')


character_move_rectangle = False
character_move_circle = False

x = 400
y = 90
angle = 630
while (1):
    clear_canvas_now()
    grass.draw_now(400,30)
    character.draw_now(x,y)
    if(x == 400 and y == 90):
        if((character_move_circle == False or character_move_circle == True) and character_move_rectangle == False):
            character_move_circle = False
            character_move_rectangle = True
        elif(character_move_circle == False and character_move_rectangle == True):
            character_move_circle = True
            character_move_rectangle = False
            angle = 630
    if(character_move_rectangle == True):
        if (x < 780 and y == 90):
            x = x + 2
        elif (x == 780 and y < 560):
            y = y + 2
        elif (x > 20 and y == 560):
            x = x - 2
        elif (x == 20 and y > 90):
            y = y - 2
    elif(character_move_circle == True):
        r = 235
        angle -= 1
        angle_rad = math.radians(angle)
        x = 400 + r * math.cos(angle_rad)
        y = 325 + r * math.sin(angle_rad)
        if(angle == 270):
            character_move_circle = False
            character_move_rectangle = True
            x = 402
            y = 90

    delay(0.01)

close_canvas()