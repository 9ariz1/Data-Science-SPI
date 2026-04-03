# wap to create a list of 5 number by user input Now Display number in assending and descending order
l=[]
for i in range(0,5):
    n=int(input("Enter Number : "))
    l.append(n)
l.sort()
print("Ascending Order : ",l)
l.reverse()
print("Descending Order : ",l)