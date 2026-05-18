import random
while True:
  print("\nROCK PAPER SCISSORS")
  user=input("Enter rock,paper, or scissors:")
  computer=random.choice(["rock","paper","scissors"])
  print("your choice :",user)
  print("computer choice :",computer)
  if user==computer:
    print("its a tie!")
  elif user=="rock" and computer=="scissors":
    print("you win!")  
  elif user=="paper" and computer=="rock":
    print("you win!") 
  elif user=="scissors" and computer=="paper":
    print("you win!") 
  elif user in ["rock","paper","scissors"]:
    print("you lose!")      
  else:
    print("invalid choice!")
  again=input("play again? (yes/no):")
  if again!="yes":
    print("thank uu!")
    break     