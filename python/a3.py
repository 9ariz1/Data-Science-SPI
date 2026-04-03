# wap to chk armstrong or not
n=int(input("Enter Number : "))
temp=n
sum=0
while temp>0:
    r=temp%10
    sum=sum+r**3
    temp=temp//10
if sum==n:
    print("Armstrong")
else:
    print("Not Armstrong")