a=20
e=25
b=3.14
c="Tanishq Gupta"
d=True
print("-"*50)
#printing values on terminal
print(a)
print(b)
print(c)
print(d)
print("-"*50)
#printing datatype of variable using type() 
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print("-"*50)
print("a:",a)
print("e:",e)
print("-"*50)
#Arithmetic Operations
print("Arithmetic Operation:")
print("Addition:",a+e)
print("Subtraction:",a-e)
print("Multiplication:",a*e)
print("Division:",a/e)
print("Modulas:",a%e)
print("-"*50)
#Convert string input to integer and float using type casting.(int(),float())
int_input=int(input("Enter integer value:"))
float_input=float(input("Enter float value:"))
print(type(int_input))
print(type(float_input))
print("-"*50)
#Handle invalid input using basic error handling.
try:
    name=int(input("Enter your Name:"))
except ValueError:
    print("Error")

print("-"*50)
#Concatenate strings 
str1="tanishq"
str2="gupta"

print("Concatenation:",str1 + " " + str2)

print("-"*50)
#dynamic typing: no need to specify dataype during coding
num1=20
num2=20.5
mul = num1 * num2
print("Result:",mul)
print(type(mul))

print("-"*50)