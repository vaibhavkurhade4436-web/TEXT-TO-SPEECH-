import random
import pyttsx3
'''
1 for rock 
-1 for paper 
0 for scissors'''
engine = pyttsx3.init()
while True:
    computer = random.choice([1,-1,0])
    youstr = input("enter your choice(1/-1/0) or q to quit: ")
    if youstr =="q":
     break
    youdict = {1:"rock",-1:"paper",0:"scissors"}
    you = int(youstr)
    print(f"you choose {youdict[you]}\n computer choose {youdict[computer]}")
    engine.say(f"you choose{youdict[you]}")
    engine.say(f"computer choose{youdict[computer]}")
    engine.runAndWait()
    if (computer==you):
        print("its draw")
        engine.say("its draw brooo")
    else:
        if(computer==1 and you==-1):
            print("you win")
            engine.say("you win lets party")
        elif(computer==1 and you==0):
            print("computer wins")
            engine.say("bhava computer win")
        elif(computer==-1 and you==1):
            print("computer wins")
            engine.say("i win again vaibhav")
        elif(computer==-1 and you==0):
            print("you  win")
            engine.say("you win again")
        elif(computer==0 and you==1):
            print("you win")
            engine.say("you win again")
        elif(computer==0 and you==-1):
            print("you win")
            engine.say("you are the winner")
