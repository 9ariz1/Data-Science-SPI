# wap to demonstrate divide by zero 
try:
    a=int(input("Enter a first no : "))
    b=int(input("Enter a second no : "))
    c=a/b
    print("Result : ",c)
except ZeroDivisionError :
    print("Error : ZeroDivisionError")