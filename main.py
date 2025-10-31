#File Imports
import Dice_class
import Strint
import tkinter
import math
from tkinter import *
from Dice_class import *
from Strint import *

#Object Defs
Dices = DiceSimulator()
Strintinizer = Strint()

root = Tk()
root.title("Chan Bets Gui")
root.geometry("500x500")
my_canvas = Canvas(root,width=500,height=500,bg='white',highlightcolor='gray')
my_canvas.pack()

#Function Defs
def guiroll(number):
    my_canvas.delete('all')
    x1 = 300
    y1 = 400
    x2 = 350
    y2 = 350
    if number%2 == 0:
        for i in range(0,int(number/2)):
            for z in range(0,2):
                my_canvas.create_oval(x1,y1,x2,y2, fill="black",)
                x1 += 100
                x2 += 100
            x1 = 300
            y1 -= 55
            x2 = 350
            y2 -= 55
    elif number%2 == 1:
        number = number+1
        for u in range(0,int(number/2)):
            if u != int(number/2)-1:
                for s in range(0,2):
                    my_canvas.create_oval(x1,y1,x2,y2, fill="black",)
                    x1 += 100
                    x2 += 100
                x1 = 300
                y1 -= 55
                x2 = 350
                y2 -= 55
            elif u == int(number/2)-1:
                x1 = 350
                y1 -= 10
                x2 = 400
                y2 -= 10
                my_canvas.create_oval(x1,y1,x2,y2, fill="black",)
def leaderboardform():
    for x in playerlist:
        playerboard[x] = random.randint(500,650)
        print(f"{x} was successfully added to the game with ${playerboard[x]}")
def invalidrounds():
    global z
    z = input("How many rounds: ")
    z = Strintinizer.get_int(z,"Invalid Input")
    if z == None:
        invalidrounds()
def invalidplayers():
    global f
    f = input("How many players: ")
    f = Strintinizer.get_int(f,"Invalid Input")
    if f == None or f == 1:
        invalidplayers()
def gameloop():
    global f
    global z
    global Roll
    for y in range(1,z+1):
        totalbets = []
        guessedcorrectly = []
        Roll = Dices.roll_multiple()
        for x in range(0,len(playerlist)):
            def placebets():
                global bet
                bet = input(f"\n{playerlist[x]} How much are you willing to bet: ")
                bet = Strintinizer.get_float(bet,"Invalid Bet")
                print(f"${bet}")
                if bet == None:
                    placebets()
                elif bet > playerboard[playerlist[x]]:
                    print(f"{playerlist[x]} cannot afford the ${bet}")
                    placebets()
                else:
                    totalbets.append(bet)
            def takeinput():
                playerguess = input(f"{playerlist[x]} Guess CHO (Even) or HAN (Odd): ")
                if len(playerguess) == 3  and playerguess[0] in ["c","C"] and playerguess[1] in ["h","H"] and playerguess[2] in ["o","O"]:
                    if Roll%2 == 0:
                        playerboard[playerlist[x]] = playerboard[playerlist[x]]+1
                        guessedcorrectly.append(playerlist[x])
                elif len(playerguess) == 3  and playerguess[0] in ["h","H"] and playerguess[1] in ["a","A"] and playerguess[2] in ["n","N"]:
                    if Roll%2 == 1:
                        playerboard[playerlist[x]] = playerboard[playerlist[x]]+1
                        guessedcorrectly.append(playerlist[x])
                else:
                    print("Invalid Input")
                    takeinput()
            placebets()
            takeinput()
        print(f"\nRound {y} over\nResults:")
        guiroll(Roll)
        if Roll%2 == 0:
            correct = "CHO"
        else:
            correct = "HAN"
        print(f"Correct Answer: {correct} because a {Roll} was rolled")
        for g in playerlist:
            if g in guessedcorrectly:
                print(f"{g} : ${playerboard[g]+ sum(totalbets)/(len(totalbets)-1)} +${sum(totalbets)/(len(totalbets)-1)}")
                playerboard[g] = playerboard[g] + sum(totalbets)/(len(totalbets)-1)
            else:
                print(f"{g} : ${playerboard[g]-totalbets[playerlist.index(g)]} -${totalbets[playerlist.index(g)]}")
                playerboard[g] = playerboard[g] -totalbets[playerlist.index(g)]
                if playerboard[g]== 0:
                    print(f"{g} is eliminated because there is no money left to bet with")
                    f = f - 1
                    if f == 1:
                        playerlist.remove(g)
                        print("\nFinal Scores:")
                        winners = []
                        for key,values in playerboard.items():
                            if max(playerboard.values()) == values:
                                winners.append(key)
                            else:
                                continue
                            for winner in winners:
                                print(f"{winner} won with ${playerboard[winner]}")
def adduser():
    for i in range(1,f+1):
        name = input(f"\nType Player {i} Name: ")
        if name != "" and name not in playerlist:
            playerlist.append(name)
        elif name in playerlist:
            print("Username Already In Use")
            playerlist.clear()
            adduser()
        else:
            userauth()  
def userauth():
    invalidrounds()
    invalidplayers()
    adduser()

#Variable Definitions
playerlist = []
playerboard = {}

#Function Calls
userauth()
leaderboardform()
gameloop()
root.mainloop()