import random

randNum = random.randint(1,100)

print(randNum)
game = str(input("Do you want to play the game : "))
if(game == "yes" and "YES" and "Yes"):
  print("\nEnter your number")
  c = int(input())
  while c != randNum : 
   if(c<randNum):
      print("Your guessed wrong number \nYour number is smaller \nTry again")
      c = int(input())
   else:
     print("Your guessed wrong number \nYour number is bigger \nTry again")
     c = int(input())
   
  print("Congratulation you guessed it right")

print("Thank you for playing")