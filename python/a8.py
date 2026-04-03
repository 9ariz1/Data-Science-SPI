# create user input dictionray and display its element 
dic={}
n=int(input("Enter a number of element : "))
for i in range(0,n):
    k=input("Enter Key : ")
    v=input("Enter Value : ")
    dic[k]=v
print("Dictionary elements : ")
for k,v in dic.items():
    print(k,":",v)