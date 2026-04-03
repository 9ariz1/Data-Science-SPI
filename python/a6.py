# wap to create a module with name tempconv. In this module create two methods ctof() and ftoc() to convert temprature from
# centigrade to fahrenheit and fahrenheit to centigrade now import and test the module 

import tempconv
c=eval(input("Enter Centigrade : "))
f=eval(input("Enter Fahrenhiet : "))

print(tempconv.ctof(c))
print(tempconv.ftoc(f))