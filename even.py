list=list(eval(input("enter the list")))
n1=[]
for i in list:
    if i%2==0:
        n1.append(i)
print(n1)