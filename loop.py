#looping statement
#for loop
num=int(input("Enter the number:"))
for i in range(11):
    print(f"{num} X {i} = {num*i}")

#while loop
alpha=input("Enter the letter:")
count=0
l=len(alpha)
while(l>0):
    if alpha[l-1] in ["a","e","i","o","u","s"]:
        count+=1
    l-=1
print(f"{alpha} vowels count are : {count}")

        
    
