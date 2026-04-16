#Generating random number
import random

def dice():
    minval=1
    maxval=6
    roll= random.randint(minval,maxval)

    return roll

while True:
    players = input("Number of Player: ")
    if players.isdigit(): #need to make sure user input number, not string
        players=int(players) #make the number insert as an integer
        if 2 <= players <= 4:
            break
        else : 
            print("Player should be between 2 - 4. ")
    else:
        print("Please insert number ONLY!")

winvalue= 21
playerscore = [0 for _ in range(players)] #_ equal to variable that we didn't to use again, range for counting variable - 1

while min(playerscore) < winvalue:
    for i in range(players):
        if playerscore[i] > winvalue:
            continue

        print ("Now is Player: ", i+1 , " turn!")
        print (" Your current scoareboard is: " , playerscore[i])
        total=0

        while True:

            decision = input ("Do you want to roll? (y)")
            if decision.lower() != "y":
                break

            curscore = dice()
            if curscore == 1:
                print ("You got 1")
                total=0
                print ("Greedy got nothing in this game! add 0 in your scoreboard. :p ")
                break
            else: 
                print ("You got " , curscore)
                total += curscore
                print ("Your current score ", total)
                print ("Total score is ", playerscore[i])

        playerscore[i]+= total
        print ("Total Score for Player ", i+1, " is ", playerscore[i])

        if playerscore[i] > winvalue:
            print ("Player ", i+1 , " has finished the game!### ")

print( "Game is Done! Congratulations to all of you")

##Winning Conditions
calc = [abs(21-findwin) for findwin in playerscore]

##Winner Announcement
print ("------The Results:------ ")
ranking = []
for i in range(players):
    ranking.append ((calc[i], i+1))
ranking.sort()

for rank, (gap, pos) in enumerate (ranking, start=1):
    if rank==1:
        medal = "🥇"
    elif rank ==2 :
        medal = "🥈"
    elif rank == 3:
        medal = "🥉"
    else : 
        medal = f"{rank} Place"
    print(f"{medal}: Player {pos} (Gap {gap})")


git remote add origin https://github.com/Fitri-Azhar/LearningPython.git
git branch -M main
git push -u origin main



