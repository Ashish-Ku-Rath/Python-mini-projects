import random
"""
1 for stone
-1 for paper
0 for scissor
"""
computer= random.choice([-1,0,1])
user=input("Enter your choice:\n").lower()
userDict={"stone":1,"paper":-1,"scissor":0}
reverseDict={1:"stone",-1:"paper",0:"scissor"}
if user not in userDict:
 print("Invalid choice !please choose stone ,paper,scissor.")
 exit()
you=userDict[user]
print(f"you choose {reverseDict[you]} \ncomputer choose {reverseDict[computer]}")
if(computer== you):
 print("Its a Draw:")
else:
 if(computer==1 and you==-1):
  print("You Win!")
 elif(computer==1 and you==0):
  print("You Loose!")
 elif(computer==-1 and you==0):
  print("You Win!")
 elif(computer==-1 and you==1):
  print("You Loose!")
 elif(computer==0 and you==-1):
  print("You Loose!")
 elif(computer==0 and you== 1):
  print("You Wins!") 
 else:
  print("Something Went Wrong!") 
  