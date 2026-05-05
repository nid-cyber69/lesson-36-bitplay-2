# def check(a,b):

#     if ((a^b) != 0):
#         print("Your numbers are not equal")
#     else:
#         print("Both of your number are equal")

# a=int(input("Enter your first number:"))
# b=int(input("Enter your second number:"))

# print(check(a,b))


# Program to check if user input numbers are equal without using any comparison operator. 
 
def checkIfSame(number1, number2):
 
# User XOR operator as a^a is always 0 
 if ((number1 ^ number2) != 0):
    print("Numbers are not equal")
 else:
    print("Both numbers are equal")
 
# Taking input
number1 = int(input("Enter first number to compare : "))
number2 = int(input("Enter second number to compare : "))
 
checkIfSame(number1, number2)
