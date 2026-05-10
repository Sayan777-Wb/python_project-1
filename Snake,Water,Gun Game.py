import random #and import the random
computer = random.choice([-1,0,1]) #random.choice it would be genarate the computer random choice.
youstr = input("Enter your choice:")
youDict = {
  "s":1,
  "w":-1,
  "g":0
}

reverseDict = {
  1:"snake",
 -1:"water",
  0:"gun"
}

you = youDict[youstr]
print(f"you chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")


if(computer == you):
    print("Draw The Game")

else:
    if(computer == -1 and you == 0):
        print("You Lose!")
    elif(computer == -1 and you == 1):
        print("You Win!")
    if(computer == 1 and you == 0):
        print("You Win!")
    elif(computer == 1 and you == -1):
        print("You Lose!")
    if(computer == 0 and you == 1):
        print("You Lose!")
    elif(computer == 0 and you == -1):
        print("You Win!")

