
import endings
import sys

#fist contact, beginning of game
print('''--------------------------------------------
Hey, you. You're finally awake. 
You were trying to cross the border, right? 
Walked right into that Imperial ambush, same as us, and that thief over there.
*You look to your left, said thief is quitely staring at what is left of his now disfigured hands, 
what a brutal sight. You look away.* 
What is your name, stranger?
---What do you want to do?---
1:*say nothing*
2:*tell him your name*
3:"Whatever your mom called me last night"''')
question1= int(input("---please type 1, 2, or 3---" ))
print("You chose: ", question1)
while question1 == 1 or question1 == 2 or  question1 ==3:
    if question1 == 1:
        print('''Not a talker are ya'? 
        It's alright, I'll call ya maidenless.''')
        player_name = "maidenless"
    elif question1== 2:
        player_name=input("please state your name:")
    elif question1 == 3:
        print('''Oh I think the fuck not!
    *He punches you square in the abdominal area, your spleen rupturing and you bleed out in minutes.
    Over a yo mama joke.''')
        endings.funny_ending(question1)
    else:
        print("I SAID 1,2 OR 3")
        question1= int(input("---please type 1, 2, or 3---" ))
    
    

