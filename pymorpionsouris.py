import pygame as py
from pygame.locals import *
py.init()
largeur=640
hauteur= 481
screen= py.display.set_mode((largeur,hauteur))
fond = py.image.load("fond_morpion.png").convert()
screen.blit(fond, (0,0))
croix = py.image.load("croix.png").convert_alpha()
rond = py.image.load("rond.png").convert_alpha()
son = py.mixer.Sound("tour_jeu.MP3")
py.display.flip()
h=0
tour=0
joueur="o"
etat=""
c11=" "
c12=" "
c13=" "
c21=" "
c22=" "
c23=" "
c31=" "
c32=" "
c33=" "
x=1
y=1

while etat=="" and tour<9:
    screen= py.display.set_mode((largeur,hauteur))
    fond = py.image.load("fond_morpion.png").convert()
    screen.blit(fond, (0,0))
    py.display.flip()
    
    for event in py.event.get():
        if event.type == py.QUIT:
            etat = "quit" 
            break

    if c11 == "x": screen.blit(croix, (165,90))
    if c12 == "x": screen.blit(croix, (265,90))
    if c13 == "x": screen.blit(croix, (365,90))

    if c21 == "x": screen.blit(croix, (165,190))
    if c22 == "x": screen.blit(croix, (265,190))
    if c23 == "x": screen.blit(croix, (365,190))

    if c31 == "x": screen.blit(croix, (165,290))
    if c32 == "x": screen.blit(croix, (265,290))
    if c33 == "x": screen.blit(croix, (365,290))

    if c11 == "o": screen.blit(rond, (165,90))
    if c12 == "o": screen.blit(rond, (265,90))
    if c13 == "o": screen.blit(rond, (365,90))

    if c21 == "o": screen.blit(rond, (165,190))
    if c22 == "o": screen.blit(rond, (265,190))
    if c23 == "o": screen.blit(rond, (365,190))

    if c31 == "o": screen.blit(rond, (165,290))
    if c32 == "o": screen.blit(rond, (265,290))
    if c33 == "o": screen.blit(rond, (365,290))
    son.play()
    py.display.flip()
    son.stop()
    py.display.flip()
    
    h=0
    if joueur=="o":
        joueur="x"
        j = "x"
    else:
        joueur="o"
        j = "o"

    continuer = False
    while not continuer:
        for event in py.event.get():
            if event.type == py.QUIT:
                etat = "quit"
                continuer= True
                break

            if event.type == py.MOUSEBUTTONDOWN and event.button == 1:
                x,y = event.pos

                if x<165 or x>465 or y<85 or y>390:
                    print("tu es en dehors du plateau")
                    continue
                continuer = True
                break

    while h==0:
        if y<187:
            if x<267:
                if c11==" ":
                    c11=j
                    h=1
                else:
                    print("la case est deja occupee")
            elif x<369:
                if c12==" ":
                    c12=j
                    h=1
                else:
                    print("la case est deja occupee")
            else:
                if c13==" ":
                    c13=j
                    h=1
                else:
                    print("la case est deja occupee")

        elif y<289:
            if x<267:
                if c21==" ":
                    c21=j
                    h=1
                else:
                    print("la case est deja occupee")
            elif x<369:
                if c22==" ":
                    c22=j
                    h=1
                else :
                    print("la case est deja occupee")
            else:
                if c23==" ":
                    c23=j
                    h=1
                else:
                    print("la case est deja occupee")

        else:
            if x<267:
                if c31==" ":
                    c31=j
                    h=1
                else:
                    print("la case est deja occupee")
            elif x<369:
                if c32==" ":
                    c32=j
                    h=1
                else:
                    print("la case est deja occupee")
            else:
                if c33==" ":
                    c33=j
                    h=1
                else:
                    print("la case est deja occupee")

        if h==0:
            continue

    if c11==c12 and c11==c13 and c11==joueur or c21==c22 and c21==c23 and c21==joueur or c31==c32 and c31==c33 and c31==joueur:
        etat=joueur
    elif c11==c21 and c11==c31 and c11==joueur or c12==c22 and c12==c32 and c12==joueur or c13==c23 and c13==c33 and c13==joueur:
        etat=joueur
    elif c11==c22 and c11==c33 and c11==joueur or c13==c22 and c13==c31 and c13==joueur:
        etat=joueur

    tour+= 1
    py.display.flip()

py.display.flip()
son.stop()
py.display.flip()
if etat=="":
    print("match null")
elif etat=="quit":
    print(j,"a quitté")
else:
    print(etat,"a gagne")
                                   
py.quit()