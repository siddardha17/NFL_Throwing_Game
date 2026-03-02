import random
import time
from dearpygui.dearpygui import *

FIELD_W, FIELD_H = 1000, 550

game_started = False
score = 0
attempts = 0
power = 70

receiver_x, receiver_y = 850, 280
defender_x, defender_y = 650, 280

aim_x, aim_y = 850, 280

# ---------------- FIELD ----------------
def draw_field(ball=None, touchdown=False):
    delete_item("field", children_only=True)

    draw_rectangle((0,0),(FIELD_W,FIELD_H),fill=(30,120,30),parent="field")

    for x in range(80,FIELD_W,80):
        draw_line((x,0),(x,FIELD_H),color=(255,255,255),parent="field")

    # touchdown zone
    draw_rectangle((FIELD_W-120,0),(FIELD_W,FIELD_H),
                   fill=(0,80,0) if not touchdown else (255,255,0),
                   parent="field")

    draw_circle((receiver_x,receiver_y),18,fill=(255,0,0),parent="field")
    draw_circle((defender_x,defender_y),18,fill=(0,0,0),parent="field")

    if ball:
        draw_circle(ball,9,fill=(139,69,19),parent="field")

# ---------------- AIM ----------------
def mouse_move(sender,app_data):
    global aim_x,aim_y
    aim_x=min(max(app_data[0],0),FIELD_W)
    aim_y=min(max(app_data[1],0),FIELD_H)

# ---------------- START ----------------
def start_game():
    global score,attempts,game_started
    game_started=True
    score=0
    attempts=0
    set_value("score",f"Score: {score}")
    set_value("attempts",f"Attempts: {attempts}")

# ---------------- THROW ----------------
def simulate_throw():
    global score,attempts

    if not game_started:
        return

    attempts+=1
    set_value("attempts",f"Attempts: {attempts}")

    start_x,start_y=120,FIELD_H//2

    hit=False
    intercepted=False

    for t in range(100):
        x=start_x+(aim_x-start_x)*t/100
        y=start_y+(aim_y-start_y)*t/100-power*(t/100)*(1-t/100)

        if abs(x-receiver_x)<30 and abs(y-receiver_y)<30:
            hit=True
        if abs(x-defender_x)<30 and abs(y-defender_y)<30:
            intercepted=True

        draw_field((x,y))
        render_dearpygui_frame()
        time.sleep(0.008)

    # ⭐ SCORE LOGIC FIX
    if intercepted:
        set_value("result","INTERCEPTED")
    elif hit or x>FIELD_W-120:   # touchdown zone detection
        score+=7
        set_value("result","TOUCHDOWN")
        draw_field(touchdown=True)
        render_dearpygui_frame()
        time.sleep(0.4)
    else:
        set_value("result","INCOMPLETE")

    set_value("score",f"Score: {score}")

# ---------------- POWER ----------------
def power_change(sender,app_data):
    global power
    power=app_data

# ---------------- UI ----------------
create_context()

with window(label="NFL Throwing Game",width=1100,height=750):

    with group(horizontal=True):
        add_button(label="START",callback=start_game)
        add_button(label="THROW",callback=simulate_throw)
        add_slider_int(label="Power",default_value=70,min_value=20,max_value=140,callback=power_change)

    add_text("",tag="result")
    add_text("Score: 0",tag="score")
    add_text("Attempts: 0",tag="attempts")

    add_spacer(height=10)
    add_drawlist(width=FIELD_W,height=FIELD_H,tag="field")

with handler_registry():
    add_mouse_move_handler(callback=mouse_move)

create_viewport(title="NFL Throwing Game",width=1150,height=800)
setup_dearpygui()

draw_field()

show_viewport()
maximize_viewport()

start_dearpygui()
destroy_context()