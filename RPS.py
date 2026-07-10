import random
dis1={"r":-1,"p":0,"s":1}
dis2={-1:"Rock",0:"Paper",1:"Scissor"}
while True:
    
    com = random.choice([-1,0,1])
    youdis=input("Enter choice: ").lower()
    if(youdis not in dis1):
        print("Incorrect input.....\nTry again\n.....")
        continue

    you=dis1[youdis]
    
    result=f"You: {dis2[you]}  Computer: {dis2[com]}"

    if(com==you):
        print("it's a draw...")
        print(result)
    else:
        if(com==-1 and you==0):
            print("You win...")
            print(result)
            break
        elif(com==-1 and you==1):
            print("You lose...")
            print(result)

        elif(com==1 and you==-1):
            print("You win...")
            print(result)
            break
        elif(com==1 and you==0):
            print("You lose...") 
            print(result)
        elif(com==0 and you==1):
            print("You win...")
            print(result)        
            break
        elif(com==0 and you==-1):
            print("You lose...")
            print(result)
