import random 
import time

op = ['+','-','*']
minno = 2
maxno = 15
maxquest = 5

def genprob():
    lhs = random.randint(minno, maxno)
    rhs = random.randint(minno, maxno)
    prob = random.choice(op)

    expr = str(lhs) + " " + prob + " " + str(rhs)
    answ = eval(expr)
    return expr, answ

input("Press Enter to Start!")
print("-----------------------")

starttime=time.time()
error = 0
correct = 0

for i in range (maxquest):
    expr, answ = genprob()
    while True:
        guess = input("Question No " + str(i+1) + " || " + expr + " = " )
        if guess == str(answ):
            correct += 1
            break
        else:
            error += 1
            print("Wrong Answer! Try Again :")

endtime = time.time()
duration = endtime - starttime
attempt = maxquest+error
accuracy = round((maxquest/attempt)*100,2)

print("-----------------------")
print("You Finished.")
print("Duration: " + str(round((duration),2)))
print("Error(s): " + str(error))
print("Accuracy : " + str(accuracy))
