import pgzrun
from pgzClasses import *
# VARIABLES
bg = Actor("forestground")
player = Actor("jeffrey")
enemy = Actor('pencil enemy')
goal = Actor("mousepad")
current_frame = 0
hold_frames = 12
counter = 0
# TITLE/ICON
TITLE = "this is game"
ICON = "images/cat.png"
# SCENES/TITLE SCREENS
game_scene = "title"
# SCREEN SIZE
WIDTH = 640
HEIGHT = 480
# PLAYER VALUES
player.x = 30
player.y = 30
player.speed = 5

player_animation = ["jeffrey", "jeffrey2" , "jeffrey3"]
# ENEMIES
enemy.pos = 320,320
# GOAL
goal.pos = 600,410
# COINS
coins = [Coin(210, 125) , Coin(320 , 200) , Coin(100,100),Coin(450,75)]
# TREES
trees = [Tree(320,100),Tree(0, 480)]
# FUNCTIONS
# this function lets the character move with wasd and ONLY wasd. i'm too lazy to implement arrow keys.
def player_movement():
    # if D is pressed, move right
    if keyboard.d:
        player.x = player.x + player.speed
    # if A is pressed, move left
    elif keyboard.a:
        player.x = player.x - player.speed
    # if S is pressed, move down
    elif keyboard.s:
        player.y = player.y + player.speed
        # if W is pressed, move up
    elif keyboard.w:
        player.y = player.y - player.speed


    for tree in trees:
        if tree.colliderect(player):
            if keyboard.d:
                player.right = tree.left
            elif keyboard.a:
                player.left = tree.right
            elif keyboard.s:
                player.bottom = tree.top
            elif keyboard.w:
                player.top = tree.bottom

def scene_change():
    global game_scene
    if keyboard.space:
        if game_scene == "title":
            game_scene = "level"

    if keyboard.r:
        global coins
        if game_scene == "game_over" or "you_win":
            game_scene = "title"
            player.pos = 30, 30
            coins = [Coin(210, 125), Coin(320, 200), Coin(100, 100), Coin(450, 75)]


# player animations
def draw_player():
    global current_frame
    if current_frame >= len(player_animation):
        current_frame = 0
    player.image = player_animation[current_frame]
    player.draw()
# more player animations
def animation_setup():
    global current_frame, hold_frames , counter
    counter+=1
    if counter > hold_frames:
        current_frame += 1
        counter = 0
# draws the coins
def draw_coins():
    for coin in coins:
        coin.draw()
    # this function is mostly "if you collide with x, y happens"

def draw_tree():
    for tree in trees:
        tree.draw()


def update():
    global game_scene
    if game_scene == "level":
        player_movement()

        if player.colliderect(enemy):
            game_scene = "game_over"

        for coin in coins:
            if coin.colliderect(player):
                coins.remove(coin)

        if player.colliderect(goal):
            game_scene = "you_win"
    #print("Update Function")

#pretty self-explanatory
def draw_sprite():
    bg.draw()
    draw_coins()
    draw_player()
    enemy.draw()
    draw_tree()
    goal.draw()

#does the creating
def draw():
    if game_scene == "level":
        screen.fill("royalblue")
        animation_setup()
        draw_sprite()
    #Title
    elif game_scene == "title":
        screen.fill("hotpink1")
        screen.draw.text("Jeffrey the Eraser", (140, 175), color="white", fontsize=60)
        screen.draw.text("Press the space bar to begin", (205, 230), color="white", fontsize=25)
    # Game Over
    elif game_scene == "game_over":
        screen.fill("red")
        screen.draw.text("Game Over :(", (170, 175), color="white", fontsize=60)
        screen.draw.text("Pencils do not taste good (R to restart)", (160, 230), color="white", fontsize=25)
    #You Win
    elif game_scene == "you_win":
        screen.fill("chartreuse2")
        screen.draw.text("YOU WIN!", (200, 175), color="white", fontsize=60)
        screen.draw.text("You found your pet hamster! Yippee! (R to restart)", (120, 230), color="white", fontsize=25)

    scene_change()
    # this one does something
pgzrun.go()
