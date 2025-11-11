# fox_3d_game_simple.py
# Original old-style version with simple enemies (no chasing AI)

from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import time

app = Ursina()

# ------------- WORLD -------------
window.title = "Fox 3D — Original Version"
window.borderless = False
window.fullscreen = False
window.fps_counter.enabled = True

Sky()
ground = Entity(model='plane', scale=(200,1,200), texture='white_cube', texture_scale=(100,100), collider='box', color=color.lime)

player = FirstPersonController()
player.gravity = 1.3
player.speed = 6
player.cursor.visible = True
player.position = Vec3(0,2,0)

# ------------- ENEMIES (STATIC, NO CHASE) -------------
enemies = []

def spawn_enemy():
    e = Entity(
        model="sphere",
        texture="white_cube",
        collider="sphere",
        color=color.red,
        scale=1,
        position=(random.uniform(-40,40),1,random.uniform(-40,40))
    )
    enemies.append(e)

for i in range(8):
    spawn_enemy()

# ------------- BULLETS -------------
bullets = []

def shoot():
    b = Entity(
        model="sphere",
        scale=0.2,
        color=color.yellow,
        position=player.position + camera.forward * 1.5,
        collider="box"
    )
    b.direction = camera.forward
    bullets.append(b)

# ------------- UI -------------
kills = 0
kill_text = Text(text="Kills: 0", position=(-0.85,0.45), scale=1.4, color=color.white)

death_ui = None

# ------------- INPUT -------------
def input(key):
    global death_ui
    if key == "left mouse down" and player.enabled:
        shoot()

    if death_ui:
        if key == "space":
            respawn_player()
            destroy(death_ui)
            death_ui = None

# ------------- RESPWAN -------------
def respawn_player():
    player.enabled = True
    player.position = Vec3(0,2,0)

# ------------- UPDATE -------------
def update():
    global kills, death_ui

    # bullet movement
    for b in list(bullets):
        b.position += b.direction * time.dt * 45
        if distance(b.position, player.position) > 200:
            bullets.remove(b)
            destroy(b)
            continue

        for e in list(enemies):
            if e.intersects(b).hit:
                enemies.remove(e)
                destroy(e)
                bullets.remove(b)
                destroy(b)
                kills += 1
                kill_text.text = f"Kills: {kills}"
                break

    # respawn enemies
    if len(enemies) < 8:
        spawn_enemy()

    # enemy collision kills player (basic style)
    for e in enemies:
        if e.intersects(player).hit and player.enabled:
            player.enabled = False
            death_ui = Text(
                text="\nYOU DIED!\nPress SPACE to respawn",
                origin=(0,0),
                scale=2,
                color=color.red
            )
            break


app.run()
