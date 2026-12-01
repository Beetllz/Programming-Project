import os
import pygame # pyright: ignore[reportMissingImports]
from button import *
from cursor import *

os.environ["SDL_VIDEO_CENTERED"] = "1"
pygame.init()

#create game window
pygame.display.set_caption("Hospital Point and Click Game")
screen = pygame.display.set_mode((1440,810))

timer = pygame.time.Clock()
fps = 30
playerx = 300
playery = 300
playerspeed = 4
xdirection = 0
ydirection = 0

up = pygame.K_w
down = pygame.K_s
left = pygame.K_a
right = pygame.K_d

#importing images
#backgrounds
bg = pygame.image.load("images/bg.png")
bg = pygame.transform.scale(bg, (1440,810))
settingsbg = pygame.image.load("images/settingsbg.png")
settingsbg = pygame.transform.scale(settingsbg, (1440,810))
pausebg = pygame.image.load("images/pausebg.png")
pausebg = pygame.transform.scale(pausebg, (1440,810))
#main menu buttons
newmain = pygame.image.load("images/newgamemain.png")
newmain = pygame.transform.scale(newmain, (450, 75))
pnewmain = pygame.image.load("images/newpressedmain.png")
pnewmain = pygame.transform.scale(pnewmain, (450, 75))
loadmain = pygame.image.load("images/loaddatamain.png")
loadmain = pygame.transform.scale(loadmain, (450, 75))
ploadmain = pygame.image.load("images/loadpressedmain.png")
ploadmain = pygame.transform.scale(ploadmain, (450, 75))
settingsmain = pygame.image.load("images/settingsmain.png")
settingsmain = pygame.transform.scale(settingsmain, (450, 75))
psettingsmain = pygame.image.load("images/settingspressedmain.png")
psettingsmain = pygame.transform.scale(psettingsmain, (450, 75))
quitmain = pygame.image.load("images/quitgamemain.png")
quitmain = pygame.transform.scale(quitmain, (450, 75))
pquitmain = pygame.image.load("images/quitpressedmain.png")
pquitmain = pygame.transform.scale(pquitmain, (450, 75))
#settings menu buttons
audio = pygame.image.load("images/audio.png")
audio = pygame.transform.scale(audio, (1150, 150))
cursorsize = pygame.image.load("images/cursorsize.png")
cursorsize = pygame.transform.scale(cursorsize, (1150, 125))
small = pygame.image.load("images/small.png")
small = pygame.transform.scale(small, (210, 74))
psmall = pygame.image.load("images/smallpressed.png")
psmall = pygame.transform.scale(psmall, (210, 74))
medium = pygame.image.load("images/medium.png")
medium = pygame.transform.scale(medium, (210, 74))
pmedium = pygame.image.load("images/mediumpressed.png")
pmedium = pygame.transform.scale(pmedium, (210, 74))
large = pygame.image.load("images/large.png")
large = pygame.transform.scale(large, (210, 74))
plarge = pygame.image.load("images/largepressed.png")
plarge = pygame.transform.scale(plarge, (210, 74))
controlscheme = pygame.image.load("images/controlscheme.png")
controlscheme = pygame.transform.scale(controlscheme, (1150, 125))
wasd = pygame.image.load("images/wasd.png")
wasd = pygame.transform.scale(wasd, (271, 74))
pwasd = pygame.image.load("images/wasdpressed.png")
pwasd = pygame.transform.scale(pwasd, (271, 74))
arrowkeys = pygame.image.load("images/arrowkeys.png")
arrowkeys = pygame.transform.scale(arrowkeys, (271, 74))
parrowkeys = pygame.image.load("images/arrowkeyspressed.png")
parrowkeys = pygame.transform.scale(parrowkeys, (271, 74))
sback = pygame.image.load("images/sback.png")
sback = pygame.transform.scale(sback, (120, 80))
psback = pygame.image.load("images/sbackpressed.png")
psback = pygame.transform.scale(psback, (120, 80))
#pause menu buttons
resume = pygame.image.load("images/resume.png")
resume = pygame.transform.scale(resume, (350, 65))
presume = pygame.image.load("images/resumepressed.png")
presume = pygame.transform.scale(presume, (350, 65))
savedata = pygame.image.load("images/savedata.png")
savedata = pygame.transform.scale(savedata, (350, 65))
psavedata = pygame.image.load("images/savedatapressed.png")
psavedata = pygame.transform.scale(psavedata, (350, 65))
settingspause = pygame.image.load("images/settingspause.png")
settingspause = pygame.transform.scale(settingspause, (350, 65))
psettingspause = pygame.image.load("images/settingspressedpause.png")
psettingspause = pygame.transform.scale(psettingspause, (350, 65))
quitpause = pygame.image.load("images/quitgamepause.png")
quitpause = pygame.transform.scale(quitpause, (350, 65))
pquitpause = pygame.image.load("images/quitgamepressedpause.png")
pquitpause = pygame.transform.scale(pquitpause, (350, 65))
#inventory images
iinventory = pygame.image.load("images/inventory.png")
iinventory = pygame.transform.scale(iinventory, (1000, 540))
iback = pygame.image.load("images/iback.png")
iback = pygame.transform.scale(iback, (120, 80))
#inventory sprites
#cursor images
cursor = pygame.image.load("images/cursor.png")
smallcursor = pygame.transform.scale(cursor, (48, 48))
mediumcursor = pygame.transform.scale(cursor, (72, 72))
largecursor = pygame.transform.scale(cursor, (96, 96))

#creating cursor objects
c = Cursor(mediumcursor)
pygame.mouse.set_visible(0) #to hide the original cursor

#creating button objects
#main menu buttons
mnew = Button(750, 300, newmain, pnewmain)
mload = Button(750, 400, loadmain, ploadmain)
msettings = Button(750, 500, settingsmain, psettingsmain)
mquit = Button(750, 600, quitmain, pquitmain)
#settings menu buttons
ssmall = aButton(511, 426, small, psmall)
smedium = aButton(783, 426, medium, pmedium)
slarge = aButton(1056, 426, large, plarge)
swasd = aButton(614, 576, wasd, pwasd)
sarrowkeys = aButton(963, 576, arrowkeys, parrowkeys)
sback = Button(1175, 120, sback, psback)
#pause menu buttons
paresume = Button(570, 300, resume, presume)
pasave = Button(570, 375, savedata, psavedata)
pasettings = Button(570, 450, settingspause, psettingspause)
paquit = Button(570, 525, quitpause, pquitpause)
#inventory menu buttons
iback = Button(1120, 150, iback, iback)

def changecursor(size):
    if size == "small":
        c.image = smallcursor
        ssmall.ispressed()
        smedium.unpressed()
        slarge.unpressed()
    elif size == "medium":
        c.image = mediumcursor
        ssmall.unpressed()
        smedium.ispressed()
        slarge.unpressed()
    elif size == "large":
        c.image = largecursor
        ssmall.unpressed()
        smedium.unpressed()
        slarge.ispressed()

def changecontrols(control):
    global up
    global down
    global left
    global right
    if control == "wasd":
        up = pygame.K_w
        down = pygame.K_s  
        left = pygame.K_a
        right = pygame.K_d
        swasd.ispressed()
        sarrowkeys.unpressed()
    elif control == "arrowkeys":
        up = pygame.K_UP
        down = pygame.K_DOWN
        left = pygame.K_LEFT
        right = pygame.K_RIGHT
        swasd.unpressed()
        sarrowkeys.ispressed()

def draw_player():
    pygame.draw.rect(screen, "yellow", (playerx, playery, 100, 100), 0)

def inventory():
    pygame.display.set_caption("Inventory")

    running = True
    while running:

        screen.blit(bg, (0,0))
        screen.blit(iinventory, (240, 150))

        if iback.draw(screen):
            running = False

        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()

def pause(): #in game pause menu
    pygame.display.set_caption("Paused")

    running = True
    while running:

        screen.blit(pausebg, (0,0))

        if paresume.draw(screen):
            running = False
        if pasave.draw(screen):
            print("save data menu opened")
        if pasettings.draw(screen):
            settings()
            running = False
        if paquit.draw(screen):
            pygame.quit()
        
        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        
        pygame.display.flip()

def play(): #game environment
    pygame.display.set_caption("Game Environment")

    running = True
    while running:

        timer.tick(fps)
        mousepos = pygame.mouse.get_pos()
        global playerx
        global playery
        global xdirection
        global ydirection
        screen.fill("white") #when i have finished drawing the background i will blit it here instead

        player = draw_player()
        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == right:
                    xdirection = 1
                if event.key == left:
                    xdirection = -1
                if event.key == up:
                    ydirection = -1
                if event.key == down:
                    ydirection = 1
                if event.key == pygame.K_ESCAPE:
                    pause()
                if event.key == pygame.K_f:
                    inventory()
            if event.type == pygame.KEYUP:
                if event.key == right:
                    xdirection = 0
                if event.key == left:
                    xdirection = 0
                if event.key == up:
                    ydirection = 0
                if event.key == down:
                    ydirection = 0
        playerx += playerspeed * xdirection
        playery += playerspeed * ydirection

        pygame.display.update()

def settings():
    pygame.display.set_caption("Settings Menu")

    running = True
    while running:
        
        game_display = screen.blit(settingsbg, (0, 0))
        screen.blit(audio, (146, 225))
        screen.blit(cursorsize, (146, 400))
        screen.blit(controlscheme, (146, 550))
        if ssmall.draw(screen):
            changecursor("small")
        if smedium.draw(screen):
            changecursor("medium")
        if slarge.draw(screen):
            changecursor("large")
        if swasd.draw(screen):
            changecontrols("wasd")
        if sarrowkeys.draw(screen):
            changecontrols("arrowkeys")
        if sback.draw(screen):
            running = False

        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()

def main_menu(): #main menu function
    running = True
    while running:

        game_display = screen.blit(bg, (0, 0))
        if mnew.draw(screen):
            play()
        if mload.draw(screen):
            print("Load Game button pressed")
        if msettings.draw(screen):
            settings()
        if mquit.draw(screen):
            running = False

        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.update()

main_menu()