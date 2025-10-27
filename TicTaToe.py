#0.1 Import matrix table and cycle player :
import numpy as np
import itertools as it

#0.2 Define a matrix with win conditions (if sum of column/row = 10 or 11 for diagonals, then win) : 
a,b,c,d,e,f,g,h,i=3,3,4,4,4,2,3,3,4

table =[
    [a,b,c],
    [d,e,f],
    [g,h,i]
]
#0.3 - Setup an empty table to remember where each player played: 
#(name = empty table player 1 or 2)
etp1=[
    [0,0,0],
    [0,0,0],
    [0,0,0],
]
etp2=[
    [0,0,0],
    [0,0,0],
    [0,0,0],
]

#Show hud : 
def hud():
    print(" "+resultatHUD[0] + "|" + resultatHUD[1] + "|" + resultatHUD[2],"      ","|", "   Numéro des cases : ")
    print("----+---+----" + "       "+"|", "      ", "1", "|", "2", "|", "3")
    print(" "+resultatHUD[3]+ "|"+ resultatHUD[4]+ "|"+ resultatHUD[5]+"       ","|", "      ","4", "|", "5", "|", "6")
    print("----+---+----" + "       "+ "|", "      ", "7", "|", "8", "|", "9")
    print(" "+resultatHUD[6]+ "|"+ resultatHUD[7]+ "|"+ resultatHUD[8]+"       ","|")

#1. Start game :
print("========== Bienvenue dans TicTacToe ! ==========")
while True :
    Playerselect = input("Souhaitez-vous jouer à 1 joueur ou 2 joueurs ? ")
    if Playerselect == "1" or Playerselect == "2" :
        break
    else :
        print("Valeur incorrect, veuillez recommencer.")
        continue
print(f"Vous avez choisi {Playerselect} joueur(s).")
Playername1 = input("Entrez le pseudo du joueur 1 : ")
while True : 
    if Playerselect == "2" : 
        Playername2 = input("Entrez le pseudo du joueur 2 : ")
        break
    else :
        Playername2 = "TicTacGPT"
        break

#2. Game :
player = it.cycle([Playername1,Playername2])
currentplayer = next(player)
while True :
    firstplayer = input(f"{currentplayer}, choississez votre équipe entre X ou O : ")
    try : 
        if firstplayer.upper() == "X" :
            secondplayer = "O"
            break
        elif firstplayer.upper() == "O":
            secondplayer = "X"
            break
        else :
            print("Invalide, veuillez réessayer.")
    except ValueError:
        print ("Invalide, veuillez réessayer.")

symbol = it.cycle([firstplayer.upper(),secondplayer])
currentsymbol = next(symbol)
currentplayer = next(player)
currentsymbol = next(symbol)
resultatHUD = ["   ","   ","   ","   ","   ","   ","   ","   ","   "]

def win_con():
    if sum(etp1[0]) == 10 or sum(etp1[1]) == 10 or sum(etp1[2]) == 10 or \
       etp1[0][0] + etp1[1][0] + etp1[2][0] == 10 or \
       etp1[0][1] + etp1[1][1] + etp1[2][1] == 10 or \
       etp1[0][2] + etp1[1][2] + etp1[2][2] == 10 or \
       etp1[0][0] + etp1[1][1] + etp1[2][2] == 11 or \
       etp1[0][2] + etp1[1][1] + etp1[2][0] == 11:
        hud()
        print(f"Bravo {Playername1} ! Tu as gagné !")
        return True
    elif sum(etp2[0]) == 10 or sum(etp2[1]) == 10 or sum(etp2[2]) == 10 or \
       etp2[0][0] + etp2[1][0] + etp2[2][0] == 10 or \
       etp2[0][1] + etp2[1][1] + etp2[2][1] == 10 or \
       etp2[0][2] + etp2[1][2] + etp2[2][2] == 10 or \
       etp2[0][0] + etp2[1][1] + etp2[2][2] == 11 or \
       etp2[0][2] + etp2[1][1] + etp2[2][0] == 11:
        hud()
        print(f"Bravo {Playername2} ! Tu as gagné !")
        return True
    else : 
        return False

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
for j in range(0,9):
    currentplayer = next(player)
    currentsymbol = next(symbol)
    hud()
    win_con()
    while True :
        square = input(f"Tour {j+1} : {currentplayer}, entre le numéro de la case où poser un ({currentsymbol}) : ")
        case_occupied = False
        match square:
            case "1":
                if resultatHUD[0] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[0]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[0][0]=a
                    else:
                        etp2[0][0]=a
            case "2":
                if resultatHUD[1] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[1]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[0][1]=b
                    else:
                        etp2[0][1]=b
            case "3":
                if resultatHUD[2] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[2]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[0][2]=c
                    else:
                        etp2[0][2]=c
            case "4":
                if resultatHUD[3] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[3]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[1][0]=d
                    else:
                        etp2[1][0]=d
            case "5":
                if resultatHUD[4] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[4]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[1][1]=e
                    else:
                        etp2[1][1]=e
            case "6":
                if resultatHUD[5] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[5]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[1][2]=f
                    else:
                        etp2[1][2]=f
            case "7":
                if resultatHUD[6] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[6]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[2][0]=g
                    else:
                        etp2[2][0]=g
            case "8":
                if resultatHUD[7] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[7]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[2][1]=h
                    else:
                        etp2[2][1]=h
            case "9":
                if resultatHUD[8] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[8]= f" {currentsymbol} "
                    if currentsymbol == "X":
                        etp1[2][2]=i
                    else:
                        etp2[2][2]=i
            case _ :
                print("Case invalide. Réessayez.")
        print(etp1)
        if not case_occupied:
            break
    if win_con():
        break

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

