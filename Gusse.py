from random import randint

rno = randint(1, 200)
i=0
no=0

while(no!=rno):
    no=int(input("enter no: "))
    if(no<rno):
        print("Lower⬇️ ⬇️ ⬇️")
        i+=1
    elif(no>rno):
        print("Higher⬆️ ⬆️ ⬆️")
        i+=1
        
print(f"You Guess The Correct in {i} attempts\nYour Number is: {no}")
