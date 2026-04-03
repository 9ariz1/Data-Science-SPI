# wap to create a list of 5 number by user input Now copy element of this list into another list
l=[]
l1=l
for i in range(0,4):
    n=int(input("Enter Number : "))
    l.append(n)
print("List 1 : ",l)
print("Copy List : ",l1)