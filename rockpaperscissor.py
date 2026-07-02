

userpoint=0
comppoint=0
import random
R="Rock"
P="Paper"
S="Scissor"

for i in range(5):
    human=input("Give your choice:")
    comp=random.choice([R,P,S])
    print(comp)
    h,c=0,0
    if human==comp:
        pass
    elif human=="Rock":
        if comp==P:
            comppoint+=1
            c+=1  
        else:
            userpoint+=1
            h+=1
    elif human=="Paper":
        if comp==R:
            userpoint+=1
            h+=1
        else:
            comppoint+=1
            c+=1
    else:
        if comp==R:
            comppoint+=1
            c+=1
        else:
            userpoint+=1
            h+=1
    if h==1:
        print("computer chooses-",comp,"so "," user win ",human )
    elif c==1:
        print("human chooses-",human," comp win ",comp)
    else:
        print('tie')
    print("User points=",userpoint)
    print("comppoints=",comppoint)

if comppoint>userpoint:
    print("comp win")
elif userpoint>humanpoint:
    print("human win")
else:
    print("tie")

