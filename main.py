import os
import pygame # pyright: ignore[reportMissingImports]
from button import *
from cursor import *

os.environ["SDL_VIDEO_CENTERED"] = "1"
pygame.init() #initialising pygame
pygame.mixer.init() #initialising the mixer module for audio

#create game window
pygame.display.set_caption("Hospital Point and Click Game")
screen = pygame.display.set_mode((1440,810))

#setting up global variables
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
animationtimer = 0 #variable to control the speed of the animation for walk cycle

#importing images
#backgrounds
bg = pygame.image.load("images/bg.png")
bg = pygame.transform.scale(bg, (1440,810))
settingsbg = pygame.image.load("images/settingsbg.png")
settingsbg = pygame.transform.scale(settingsbg, (1440,810))
pausebg = pygame.image.load("images/pausebg.png")
pausebg = pygame.transform.scale(pausebg, (1440,810))
placeholder = pygame.image.load("images/placeholder.png")
placeholder = pygame.transform.scale(placeholder, (1215,810))
rect = placeholder.get_rect()
rect.center = (720, 405)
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
audioselect = pygame.image.load("images/audioselect.png")
audioselect = pygame.transform.scale(audioselect, (93, 80))
paudioselect = pygame.image.load("images/audioselectpressed.png")
paudioselect = pygame.transform.scale(paudioselect, (93, 80))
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
#player sprites
idleforward = pygame.image.load("images/placeholderplayer.png")
idleforward = pygame.transform.scale(idleforward, (100, 400))
idleside = pygame.image.load("images/placeholderidleside.png")
idleside = pygame.transform.scale(idleside, (100, 400))
walk1 = pygame.image.load("images/walk1placeholder.png")
walk1 = pygame.transform.scale(walk1, (100, 400))


#creating cursor object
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
audio0 = aButton(336, 240, audioselect, paudioselect)
audio1 = aButton(421, 240, audioselect, paudioselect)
audio2 = aButton(506, 240, audioselect, paudioselect)
audio3 = aButton(591, 240, audioselect, paudioselect)
audio4 = aButton(676, 240, audioselect, paudioselect)
audio5 = aButton(761, 240, audioselect, paudioselect)
audio6 = aButton(846, 240, audioselect, paudioselect)
audio7 = aButton(931, 240, audioselect, paudioselect)
audio8 = aButton(1016, 240, audioselect, paudioselect)
audio9 = aButton(1101, 240, audioselect, paudioselect)
audio10 = aButton(1186, 240, audioselect, paudioselect)
audios = [audio0, audio1, audio2, audio3, audio4, audio5, audio6, audio7, audio8, audio9, audio10]
#pause menu buttons
paresume = Button(546, 300, resume, presume)
pasave = Button(546, 375, savedata, psavedata)
pasettings = Button(546, 450, settingspause, psettingspause)
paquit = Button(546, 525, quitpause, pquitpause)
#inventory menu buttons
iback = Button(1120, 150, iback, iback)

def changeaudio(level):
    for i in range(level+1): #to change all buttons before and including the selected one to be pressed
        pygame.mixer.music.set_volume(i/10) #sets the music to the selected volume level
        audios[i].ispressed()
    for i in range(level+1, 11): #to change all buttons after the selected one to be unpressed
        audios[i].unpressed()

def changecursor(size):
    if size == "small":
        c.image = smallcursor
        ssmall.ispressed() #makes sure that only the selected button appears pressed and others are unpressed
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

def draw_sprite():
    global animationtimer
    pygame.draw.rect(screen, "white", (playerx, playery, 100, 400), 0)
    if xdirection != 0: #player is moving
        animationtimer += 1
        if animationtimer < 12:
            image = walk1
        elif animationtimer < 24:
            image = idleside
        elif animationtimer < 36:
            image = walk1
        else:
            image = idleside
        if xdirection == 1: #player is moving right
            image = pygame.transform.flip(image, True, False)
    else: #player is not moving 
        image = idleforward
    
    if animationtimer >= 48:
        animationtimer = 0
    screen.blit(image, (playerx, playery))

def inventory():
    pygame.display.set_caption("Inventory")
    running = True
    while running:

        screen.blit(bg, (0,0))
        screen.blit(iinventory, (240, 150))

        if iback.draw(screen): #back button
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

        if paresume.draw(screen): #resume button
            running = False
        if pasave.draw(screen): #save data button
            print("save data menu opened")
        if pasettings.draw(screen): #settings button
            settings()
            running = False
        if paquit.draw(screen): #quit button
            pygame.quit()
        
        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        
        pygame.display.update()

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
        #screen.fill("white") #when i have finished drawing the background i will blit it here instead
        screen.fill("black")
        screen.blit(placeholder, rect)

        player = draw_sprite()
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

selectedsize = smedium #default selected button for cursor size
selectedscheme = swasd #default selected button for control scheme

def settings():
    pygame.display.set_caption("Settings Menu")
    global selectedsize
    global selectedscheme
    audio0.ispressed() #ensures that 0 is automatically selected as it is default
    selectedsize.ispressed() #ensures that the previously selected button is pressed when the settings menu is opened
    selectedscheme.ispressed() #ensures that the previously selected button is pressed when the settings menu is opened
    running = True
    while running:
        
        game_display = screen.blit(settingsbg, (0, 0))
        screen.blit(audio, (146, 225))
        screen.blit(cursorsize, (146, 400))
        screen.blit(controlscheme, (146, 550))
        if audio0.draw(screen): #all of the audio buttons
            changeaudio(0)
        if audio1.draw(screen):
            changeaudio(1)
        if audio2.draw(screen):
            changeaudio(2)
        if audio3.draw(screen):
            changeaudio(3)
        if audio4.draw(screen):
            changeaudio(4)
        if audio5.draw(screen):
            changeaudio(5)
        if audio6.draw(screen):
            changeaudio(6)
        if audio7.draw(screen):
            changeaudio(7)
        if audio8.draw(screen):
            changeaudio(8)
        if audio9.draw(screen):
            changeaudio(9)
        if audio10.draw(screen):
            changeaudio(10)
        if ssmall.draw(screen): #the three cursor buttons
            changecursor("small")
            selectedsize = ssmall
        if smedium.draw(screen):
            changecursor("medium")
            selectedsize = smedium
        if slarge.draw(screen):
            changecursor("large")
            selectedsize = slarge
        if swasd.draw(screen): #the two control scheme buttons
            changecontrols("wasd")
            selectedscheme = swasd
        if sarrowkeys.draw(screen):
            changecontrols("arrowkeys")
            selectedscheme = sarrowkeys
        if sback.draw(screen): #back button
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
        if mnew.draw(screen): #new game button
            play()
        if mload.draw(screen): #load data button
            print("Load Game button pressed")
        if msettings.draw(screen): #settings button
            settings()
        if mquit.draw(screen): #quit button
            running = False

        c.draw()
        c.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.update()

main_menu()