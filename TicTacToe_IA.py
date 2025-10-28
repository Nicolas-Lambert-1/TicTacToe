#0.1 Import matrix table and cycle player :
import numpy as np
import itertools as it
import random as ran
import time
import sys

#0.2 Define a matrix with win conditions (if sum of column/row = 10 or 11 for diagonals, then win) : 
while True :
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
    def thinking_effect(text="Attends, je réfléchis"):
        print(text, end="", flush=True)
        for r in range(3):
            time.sleep(0.5)
            print(".", end="", flush=True)
        time.sleep(0.5)
        print(" ", end="", flush=True)
        print(" ")

    def AIplay():
        empty_cells = []
        for i in range(9):
            if resultatHUD[i] == "   ":
                empty_cells.append(str(i+1))
        def best_coup(grille):
            coup_possible = []
            listecoup = []
            for row in range(3):
                for col in range(3):
                    if grille[row][col] != 0 :
                        listecoup.append(1)
                    else :
                        listecoup.append(0)
            if listecoup[0:3].count(1) == 2 :
                if listecoup[0] == 0 :
                    coup_possible.append("1")
                elif listecoup[1] == 0 :
                    coup_possible.append("2")
                elif listecoup[2] == 0 :
                    coup_possible.append("3")
            if listecoup[3:6].count(1) == 2 :
                if listecoup[3] == 0 :
                    coup_possible.append("4")
                elif listecoup[4] == 0 :
                    coup_possible.append("5")
                elif listecoup[5] == 0 :
                    coup_possible.append("6")
            if listecoup[6:9].count(1) == 2 :
                if listecoup[6] == 0 :
                    coup_possible.append("7")
                elif listecoup[7] == 0 :
                    coup_possible.append("8")
                elif listecoup[8] == 0 :
                    coup_possible.append("9")
            if [listecoup[0], listecoup[3], listecoup[6]].count(1) == 2 :
                if listecoup[0] == 0 and "1" not in coup_possible:
                    coup_possible.append("1")
                elif listecoup[3] == 0 and "4" not in coup_possible:
                    coup_possible.append("4")
                elif listecoup[6] == 0 and "7" not in coup_possible:
                    coup_possible.append("7")
            if [listecoup[1], listecoup[4], listecoup[7]].count(1) == 2 :
                if listecoup[1] == 0 and "2" not in coup_possible: 
                    coup_possible.append("2")
                elif listecoup[4] == 0 and "5" not in coup_possible:
                    coup_possible.append("5")
                elif listecoup[7] == 0 and "8" not in coup_possible:
                    coup_possible.append("8")
            if [listecoup[2], listecoup[5], listecoup[8]].count(1) == 2 :
                if listecoup[2] == 0 and "3" not in coup_possible:
                    coup_possible.append("3")
                elif listecoup[5] == 0 and "6" not in coup_possible:
                    coup_possible.append("6")
                elif listecoup[8] == 0 and "9" not in coup_possible:
                    coup_possible.append("9")
            if [listecoup[0], listecoup[4], listecoup[8]].count(1) == 2 :
                if listecoup[0] == 0 and "1" not in coup_possible:
                    coup_possible.append("1")
                elif listecoup[4] == 0 and "5" not in coup_possible:
                    coup_possible.append("5")
                elif listecoup[8] == 0 and "9" not in coup_possible:
                    coup_possible.append("9")
            if [listecoup[2], listecoup[4], listecoup[6]].count(1) == 2 :
                if listecoup[2] == 0 and "3" not in coup_possible:
                    coup_possible.append("3")
                elif listecoup[4] == 0 and "5" not in coup_possible:
                    coup_possible.append("5")
                elif listecoup[6] == 0 and "7" not in coup_possible:
                    coup_possible.append("7")
            coup_possible = [c for c in coup_possible if c in empty_cells]
            if coup_possible:
                return ran.choice(coup_possible)
            else :
                return None
        defense_player = best_coup(etp1)
        win = best_coup(etp2)
        if not case_occupied:
            if win is not None:
                return win
            elif defense_player is not None:
                return defense_player
            else : 
                return ran.choice(empty_cells)
        return 
            
    def ia(board,signe):
            matchinput(board)
            print(f"Je joue {signe} en {board}.")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    


#Show hud : 
    def hud():
        print(" "+resultatHUD[0] + "|" + resultatHUD[1] + "|" + resultatHUD[2],"      ","|", "   Numéro des cases : ")
        print("----+---+----" + "       "+"|", "      ", "1", "|", "2", "|", "3")
        print(" "+resultatHUD[3]+ "|"+ resultatHUD[4]+ "|"+ resultatHUD[5]+"       ","|", "      ","4", "|", "5", "|", "6")
        print("----+---+----" + "       "+ "|", "      ", "7", "|", "8", "|", "9")
        print(" "+resultatHUD[6]+ "|"+ resultatHUD[7]+ "|"+ resultatHUD[8]+"       ","|")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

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
            Playername2 = "TicTacBot"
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
            input(f"Bravo {currentplayer} ! Tu as gagné ! Appuie sur Entrée pour recommencer.")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            return True
        elif sum(etp2[0]) == 10 or sum(etp2[1]) == 10 or sum(etp2[2]) == 10 or \
        etp2[0][0] + etp2[1][0] + etp2[2][0] == 10 or \
        etp2[0][1] + etp2[1][1] + etp2[2][1] == 10 or \
        etp2[0][2] + etp2[1][2] + etp2[2][2] == 10 or \
        etp2[0][0] + etp2[1][1] + etp2[2][2] == 11 or \
        etp2[0][2] + etp2[1][1] + etp2[2][0] == 11:
            hud()
            if Playername2 != "TicTacBot" :
                input(f"Bravo {currentplayer} ! Tu as gagné ! Appuyez sur Entrée pour recommencer.")
            else :
                print(f"Le bot t'as battu, {Playername1} ! Appuie sur Entrée pour recommencer.")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            return True
        else : 
            return False

    def matchinput(turn):
        global case_occupied
        match turn:
            case "1":
                if resultatHUD[0] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[0]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[0][0]=a
                    else:
                        etp2[0][0]=a
            case "2":
                if resultatHUD[1] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[1]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[0][1]=b
                    else:
                        etp2[0][1]=b
            case "3":
                if resultatHUD[2] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[2]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[0][2]=c
                    else:
                        etp2[0][2]=c
            case "4":
                if resultatHUD[3] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[3]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[1][0]=d
                    else:
                        etp2[1][0]=d
            case "5":
                if resultatHUD[4] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[4]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[1][1]=e
                    else:
                        etp2[1][1]=e
            case "6":
                if resultatHUD[5] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[5]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[1][2]=f
                    else:
                        etp2[1][2]=f
            case "7":
                if resultatHUD[6] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[6]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[2][0]=g
                    else:
                        etp2[2][0]=g
            case "8":
                if resultatHUD[7] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[7]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[2][1]=h
                    else:
                        etp2[2][1]=h
            case "9":
                if resultatHUD[8] != "   ":
                    print("Case déjà remplie, choisissez une autre case.")
                    case_occupied = True
                else:
                    resultatHUD[8]= f" {currentsymbol} "
                    if currentplayer == Playername1:
                        etp1[2][2]=i
                    else:
                        etp2[2][2]=i
            case _ :
                print("Case invalide. Réessayez.")
    
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    z = 0
    y = 0
    while True :
        if z == 9:
            hud()
            input("Match nul ! Appuyez sur entrée pour recommencer.")
            break
        z+=1
        win_con()
        currentplayer = next(player)
        currentsymbol = next(symbol)
        hud()
        while True :
            y+=1
            if Playername2 != "TicTacBot" :
                square = input(f"Tour {y} : {currentplayer}, entre le numéro de la case où poser un ({currentsymbol}) : ")
                case_occupied = False
                matchinput(square)
                if z == 9:
                    break
                if not case_occupied:
                    break
            else :
                if currentplayer != "TicTacBot" :
                    square = input(f"Tour {y} : {currentplayer}, entre le numéro de la case où poser un ({currentsymbol}) : ")
                    case_occupied = False
                    matchinput(square)
                    if z == 9:
                        break
                    if not case_occupied:
                        break     
                else :
                    thinking_effect()
                    botsquare = ia(AIplay(),currentsymbol)
                    break

        if win_con():
            break
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")