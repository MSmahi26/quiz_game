#-------------------initiating--------------------
import colorama 
from colorama import Fore,Back
colorama.init(autoreset=True)
score=0
total_score=0
#------------------input-------------------------
print(Fore.YELLOW+33*"="+"WELCOME TO THE QUIZ GAME"+33*"=")
name=input("enter your name : ".upper())
while True:
    choice=input("shall we continue...(y/n) : ").lower()
    if choice=="y":
        print("OK!! lets go🚀 🚀")
    elif choice=="n":
        print(Fore.YELLOW+"THANK YOU....😊 😊 EXITING...")
        break
    elif choice!="y"or"n":
        print("invali input....")
        continue
#-------------------questions--------------------
    answer=input("1. what does the cpu stands for? : ").lower()
    if answer=="central processing unit":
        print("CORRECT ANSWER!! ✅✅")
        score+=1
    else:
        print("WRONG ANSWER !!❌❌")
    answer=input("2. which is the fastest land animal? : ").lower()
    if answer=="cheetha":
        print("CORRECT ANSWER !!✅✅")
        score+=1
    else:
        print("WRONG ANSWER !! ❌❌")
    answer=input("3. what does the RBC stands for? : ").lower()
    if answer=="red blood cells":
        print("CORRECT ANSWER !!✅✅")
        score+=1
    else:
        print("WRONG ANSWER !! ❌❌")
    answer=input("4. in which year python was introduces? : ")
    if answer=="1991":
        print("CORRECT ANSWER !!✅✅")
        score+=1
    else:
        print("WRONG ANSWER !! ❌❌")

    print(Fore.GREEN+f"{name} you scored {score} 🥳 🥳")
    