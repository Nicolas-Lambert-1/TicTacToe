#0.1 - Import modules - Matrix, iteration tool, random, time and sys :
import numpy as np
import itertools as it
import random as ran
import time, sys, json, os

#0.2 Functions and variables to store and load high-scores :
def load_score(filename ="highscore.json"):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    else:
        return {}
        
scores = load_score()

def save_scores(scores, filename="highscore.json"):
        with open(filename, "w") as f:
            json.dump(scores, f, indent=4)

def reset_scores(filename="highscore.json"):
    with open(filename, "w") as f:
        json.dump({}, f, indent=4)
    print("Highscore réinitialisé !")


def animation_text(text, delay=0.008):
    width = 80
    stripped_text = text.strip()
    spaces = (width - len(text)) // 2
    padding = " " * spaces
    print(padding, end="", flush=True)
    text = text.center(80)
    for char in stripped_text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def animation_input(text, delay=0.008):
    width = 80
    stripped_text = text.strip()
    spaces = (width - len(stripped_text)) // 2
    padding = " " * spaces
    print(padding, end="", flush=True)
    for char in stripped_text:
        print(char, end="", flush=True)
        time.sleep(0.008)
    print(" ", end="")
    # Curseur directement après le texte
    return input()

def Inputplayernames():
    while True :
        global Playername1, Playername2, nombrejoueur
        Playerselect = animation_input("Souhaitez-vous jouer à 1 joueur ou 2 joueurs ? ")
        if Playerselect == "1":
            nombrejoueur = Playerselect
            break
        elif Playerselect == "2" :
            nombrejoueur = Playerselect
            Playername2 = "Invité 2"
            break
        else :
            print("Valeur incorrect, veuillez recommencer.")                
            continue
    animation_text(f"Vous avez choisi {Playerselect} joueur(s).")

def Pseudoplayer():
    global Playername1, Playername2, nombrejoueur
    while True :
        if nombrejoueur == "1" :
            Playername1 = animation_input("Entrez le pseudo du joueur 1 : ")
            Playername2 = "TicTacBot"
            break
        elif nombrejoueur == "2" : 
            Playername1 = animation_input("Entrez le pseudo du joueur 1 : ")
            Playername2 = animation_input("Entrez le pseudo du joueur 2 : ")
            break
        else :
            animation_text("Veuillez d'abord rentrer le nombre de joueurs.")
            break        

                        
#1 - "Game menu"
def MenuFirst():
    animation_text(f"========== Bienvenue dans TicTacToe ! ==========")
    if nombrejoueur is None :
        animation_text("~~~~ Vous devez entrer le nombre de joueurs ~~~~")
    animation_text(f"1. Entrez le nombre de joueurs")
    animation_text(f"2. Quitter")
    animation_text(f"=======")
def Menu():
    animation_text(f"========== Bienvenue dans TicTacToe ! ==========")
    if nombrejoueur == "1" :
        animation_text(f"Mode actuel : {Mode} | Pseudo : {Playername1}")
    if nombrejoueur == "2" :
        animation_text(f"Mode actuel : {Mode} | Pseudos : {Playername1} | {Playername2}")
    animation_text(f"1. Nouvelle partie")    
    animation_text(f"2. Highscore")
    animation_text(f"3. Pseudo")    
    animation_text(f"4. Mode de jeu")
    if nombrejoueur == "1":
        animation_text(f"5. Changer la difficulté de l'IA")
        animation_text(f"6. Quitter")
    elif nombrejoueur == "2" :
        animation_text(f"5. Quitter")
    animation_text(f"==========================")

def entre():
    entreinp = animation_input("Appuyez sur Entrée pour revenir au menu principal.")
    if entreinp == "":
        Menu()
    else :
        print(entre())

nombrejoueur = None
Playername1 = "Invité 1"
Playername2 = "TicTacBot"
IAlevel = "Difficile"
Mode = ""

MenuFirst()
MenuFirstselect = animation_input("Votre choix : ")
while True : 
    if MenuFirstselect == "1" :
        Inputplayernames()
        break
    elif MenuFirstselect == "2" :
        sys.exit()
        break
if nombrejoueur == "1":
    Mode = f"Contre IA ({IAlevel})"
else :
    Mode == "1v1"

#0.5 - All functions : 
#AI functions :
def thinking_effect(text="                       TicTacBot : Attends, je réfléchis"):
    print(text, end="", flush=True)
    for r in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print(" ", end="", flush=True)
    print(" ")


def AIplay():
    if IAlevel == "Difficile":
        #Store empty cells so AI don't play in already occupied tile :
        empty_cells = []
        for i in range(9):
            if resultatHUD[i] == "   ":
                empty_cells.append(str(i+1))
        #Function to calculate the best move possible, 
        # either to win or to prevent the player from winning.
        def best_coup(grille):
            coup_possible = []
            listecoup = []
            #Goes through every tile to see where player played :
            for row in range(3):
                for col in range(3):
                    if grille[row][col] != 0 :
                        listecoup.append(1)
                    else :
                        listecoup.append(0)
            #If there's 2 tile from the same player in same row/col/diag, 
            #store the info in coup_possible :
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
            #If there's multiples results in coup_possible, take a random move from the list :
            if coup_possible:
                return ran.choice(coup_possible)
            else :
                return None
        #defense_player prevents the player from winning
        #win is to play any winning move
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
    elif IAlevel == "Facile":
        empty_cells = []
        for i in range(9):
            if resultatHUD[i] == "   ":
                empty_cells.append(str(i+1))
        return ran.choice(empty_cells)


def ia(board,signe):
        matchinput(board)
        animation_text(f"Je joue {signe} en {board}.")


#Hud function :
def hud():
    print(f"                      "+resultatHUD[0] + "|" + resultatHUD[1] + "|" + resultatHUD[2],"      ","|", "   Numéro des cases : ")
    print(f"                     ----+---+----" + "       "+"|", "      ", "1", "|", "2", "|", "3")
    print(f"                      "+resultatHUD[3]+ "|"+ resultatHUD[4]+ "|"+ resultatHUD[5]+"       ","|", "      ","4", "|", "5", "|", "6")
    print(f"                     ----+---+----" + "       "+ "|", "      ", "7", "|", "8", "|", "9")
    print(f"                      "+resultatHUD[6]+ "|"+ resultatHUD[7]+ "|"+ resultatHUD[8]+"       ","|")
    print(f"                        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

#Win condition function :
def win_con():
    global scores
    if sum(etp1[0]) == 10 or sum(etp1[1]) == 10 or sum(etp1[2]) == 10 or \
    etp1[0][0] + etp1[1][0] + etp1[2][0] == 10 or \
    etp1[0][1] + etp1[1][1] + etp1[2][1] == 10 or \
    etp1[0][2] + etp1[1][2] + etp1[2][2] == 10 or \
    etp1[0][0] + etp1[1][1] + etp1[2][2] == 11 or \
    etp1[0][2] + etp1[1][1] + etp1[2][0] == 11:
        hud()
        animation_input(f"Bravo {currentplayer} ! Tu as gagné ! Appuyez sur Entrée pour recommencer.")
        scores[currentplayer] = scores.get(currentplayer, 0) + 1
        save_scores(scores)
        return True
    elif sum(etp2[0]) == 10 or sum(etp2[1]) == 10 or sum(etp2[2]) == 10 or \
    etp2[0][0] + etp2[1][0] + etp2[2][0] == 10 or \
    etp2[0][1] + etp2[1][1] + etp2[2][1] == 10 or \
    etp2[0][2] + etp2[1][2] + etp2[2][2] == 10 or \
    etp2[0][0] + etp2[1][1] + etp2[2][2] == 11 or \
    etp2[0][2] + etp2[1][1] + etp2[2][0] == 11:
        hud()
        if Playername2 != "TicTacBot" :
            animation_input(f"Bravo {currentplayer} ! Tu as gagné ! Appuyez sur Entrée pour recommencer.")
            scores[currentplayer] = scores.get(currentplayer, 0) + 1
            save_scores(scores)
        else :
            animation_input(f"Le bot t'as battu, {Playername1} ! Appuie sur Entrée pour recommencer.")
            scores["TicTacBot"] = scores.get("TicTacBot", 0) + 1

            save_scores(scores)

        animation_text("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        return True
    else : 
        return False

#Display the tile the player (or AI) just played in :
def matchinput(turn):
    global case_occupied
    match turn:
        case "1":
            if resultatHUD[0] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[0]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[0][0]=a
                else:
                    etp2[0][0]=a
        case "2":
            if resultatHUD[1] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[1]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[0][1]=b
                else:
                    etp2[0][1]=b
        case "3":
            if resultatHUD[2] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[2]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[0][2]=c
                else:
                    etp2[0][2]=c
        case "4":
            if resultatHUD[3] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[3]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[1][0]=d
                else:
                    etp2[1][0]=d
        case "5":
            if resultatHUD[4] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[4]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[1][1]=e
                else:
                    etp2[1][1]=e
        case "6":
            if resultatHUD[5] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[5]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[1][2]=f
                else:
                    etp2[1][2]=f
        case "7":
            if resultatHUD[6] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[6]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[2][0]=g
                else:
                    etp2[2][0]=g
        case "8":
            if resultatHUD[7] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[7]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[2][1]=h
                else:
                    etp2[2][1]=h
        case "9":
            if resultatHUD[8] != "   ":
                animation_text(f"Case déjà remplie, choisissez une autre case.")
                case_occupied = True
            else:
                resultatHUD[8]= f" {currentsymbol} "
                if currentplayer == Playername1:
                    etp1[2][2]=i
                else:
                    etp2[2][2]=i
        case _ :
            animation_text(f"Case invalide. Réessayez.")

#0.3 - Define a matrix with win conditions (if sum of column/row = 10 (or 11 for diagonals) then win) : 


#1 - Game "menu" : input names & and team>
while True :
    a,b,c,d,e,f,g,h,i=3,3,4,4,4,2,3,3,4

    table =[
        [a,b,c],
        [d,e,f],
        [g,h,i]
    ]
#0.4 - Setup an empty table to remember where each player played: 
    #empty table for p1 and p2 to store their moves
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

    Menu()
    menuinp = animation_input("Votre choix : ")

    try : 
        menuinp=int(menuinp)
        if menuinp == 1 and Playername1 != "3" :
            player = it.cycle([Playername1,Playername2])
            currentplayer = next(player)
            while True :
                firstplayer = animation_input(f"{currentplayer}, choississez votre équipe entre X ou O : ")
                try : 
                    if firstplayer.upper() == "X" :
                        secondplayer = "O"
                        break
                    elif firstplayer.upper() == "O":
                        secondplayer = "X"
                        break
                    else :
                        animation_text(f"Invalide, veuillez réessayer.")
                except ValueError:
                    animation_text(f"Invalide, veuillez réessayer.")

            symbol = it.cycle([firstplayer.upper(),secondplayer])
            currentsymbol = next(symbol)
            currentplayer = next(player)
            currentsymbol = next(symbol)
            resultatHUD = ["   ","   ","   ","   ","   ","   ","   ","   ","   "]
            
            animation_text(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        #2. Start Game :
            z = 0
            y = 0
            while True :
                if z == 9:
                    hud()
                    animation_input(f"Match nul ! Appuyez sur entrée pour recommencer.")
                    scores['Match nul'] = scores.get("Match nul", 0) + 1
                    save_scores(scores)
                    break
                z+=1
                win_con()
                currentplayer = next(player)
                currentsymbol = next(symbol)
                hud()
                while True :
                    y+=1
                    if Playername2 != "TicTacBot" :
                        square = animation_input(f"Tour {y} : {currentplayer}, entre le numéro de la case où poser un ({currentsymbol}) : ")
                        case_occupied = False
                        matchinput(square)
                        if z == 9:
                            break
                        if not case_occupied:
                            break
                    else :
                        if currentplayer != "TicTacBot" :
                            square = animation_input(f"Tour {y} : {currentplayer}, entre le numéro de la case où poser un ({currentsymbol}) : ")
                            case_occupied = False
                            matchinput(square)
                            if z == 9:
                                break
                            if not case_occupied:
                                break     
                        else :
                            thinking_effect()
                            case_occupied = False
                            botsquare = ia(AIplay(),currentsymbol)
                            break
                if win_con():
                    break
                animation_text("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        elif menuinp == 1 and Playername1 == "3" :
            animation_text(f"Erreur, vous n'avez pas saisi le nombre de joueurs")
            animation_text(f"ni votre nom.")
            entre()
        elif menuinp == 2 : 
            scores = load_score()
            if not scores:
                animation_text(f"==== Aucun score enregistré pour le moment ===")
                animation_input("Appuyez sur Entrée pour revenir au menu principal.")
            else : 
                animation_text(f"==== Highscores ====")
            for joueur, score in scores.items():
                if joueur != "TicTacBot":
                    animation_text(f"{joueur} a gagné {score} partie(s).")
                if "Match nul" in scores :
                    animation_text(f"Matchs nuls : {scores['Match nul']}")
                if "TicTacBot" in scores:
                    animation_text(f"Le bot a battu les humains {scores['TicTacBot']} fois !")

                animation_text(f"====================")
                animation_text(f"Appuyez sur 1 pour effacer les scores,")
                menuscore = animation_input("Appuyez sur Entrée pour revenir au menu principal. ")
                if menuscore == "1":
                    reset_scores()
                    load_score()
                else :
                    break
        elif menuinp == 3 :
            Pseudoplayer()
        elif menuinp == 4 :
            Inputplayernames()
        elif menuinp == 5 and nombrejoueur == "1" :
            while True :
                animation_text(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                animation_text(f"Pour une IA facile, tapez 1,")
                animation_text(f"Pour une IA difficile, tapez 2.")
                IAlevelinput = animation_input("Votre choix : ")
                if IAlevelinput == "1":
                    IAlevel = "Facile"
                    animation_text(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    animation_text(f"TicTacBot est réglé en mode Facile.")
                    entre()
                elif IAlevelinput == "2":
                    IAlevel = "Difficile"
                    animation_text(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    animation_text(f"TicTacBot est réglé en mode Difficile.")
                    entre()
                else :
                    animation_text(f"~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    animation_text(f"Erreur, choix invalide")


        elif menuinp == 6 and nombrejoueur == "1" :
            sys.exit()
        elif menuinp == 5 and nombrejoueur == "2" :
            sys.exit()

    except ValueError :
        animation_text(f"Entrée invalide.")