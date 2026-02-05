
#conditional statements
#1 smallest of two numbers
a=int(input("enter the number:"))
b=int(input("enter the number:"))
if a<b:
    print("smallest:",a)
else:
    print("smallest:",b)

#2 largest of two numbers
a=int(input("enter the number:"))
b=int(input("enter the number:"))
if a>b:
        print("largest:",a)
else:
    print("largest:",b) 

#absoulte value
n=int(input("enter the number:"))
if n>0:
    print("absoulte value:",n)
else:
    print("absoulute value:",-n)

#even or odd
n=int(input("enter the number:"))
if n%2==0:
    print("even")
else:
    print("odd")

#multiple of 5
n=int(input("enter the number:"))
if n%5==0:
    print("multiple of 5")
else:
    print("not a multiple of 5")

#multiple of 10
n=int(input("enter the number:"))
if n%10==0:
    print("multiple of 10")
else:
    print("not a multiple of 10")

#two digit number
n=int(input("enter the number:"))
if 10<=n<=99:
    print("two digit number")
else:
    print("not a two digit number")

#three digit number
n=int(input("enter the number:"))
if 100<=n<=999:
    print("three digit number")
else:
    print("not a three digit number")

#number ends with zero
n=int(input("enter the number:"))
if n%10==0:
    print("number ends with zero")
else:
    print("number not ends with zero")

#square above or below 50
n=int(input("enter the number:"))
if n*n<50:
    print("square value below 50")
else:
    print("square value above or equal to 50")

#difference is zero or not
a=int(input("enter the number:"))
b=int(input("enter the number:"))
if a-b==0:
    print("difference is zero")
else:
    print("difference is not zero")

#pass or fail
marks=int(input("enter the marks:"))
if marks>=50:
    print("pass")
else:
    print("fail")

#divisible by 10
n=int(input("enter the number:"))
if n%10==0:
    print("divisible by 10")
else:
    print("not divisible by 10")

#biggest digit in two digit number
n=int(input("enter two digit number"))
a=n//10
b=n%10
if a>b:
    print("greater digit is:",a)
else:
    print("greater digit is:",b)

#choice based output
choice=int(input("enter choice:"))
if choice==1:
    print("exam will be easy")
else:
    print("exam will be difficult")

#permission to play
value=int(input("enter the value:"))
if value==1:
    print("you can play")
else:
    print("you cannot play")

#square or rectangle
length=int(input("enter length:"))
breadth=int(input("enter breadth:"))
if length==breadth:
    print("square")
else:
    print("rectangle")

#ascii uppercase alphabet
n=int(input("enter the value"))
if 65<=n<=90:
    print("uppercase alphabet")
else:
    print("not uppercase albhabet")

#ascii lowercase alphabet
n=int(input("enter the value"))
if 97<=n<=122:
    print("lowercase alphabet")
else:
    print("not lowercase albhabet")

#ascii numeric character
n=int(input("enter the value"))
if 48<=n<=57:
    print("numeric character")
else:
    print("not numeric character")

#multiple of both 5 and 3
n=int(input("enter the number"))
if n%5==0 and n%3==0:
    print("multiple of both 5 and 3")
else:
    print("not a multiple of both 5 and 3")

#three digit number and multiple of 10
n=int(input("enter the number"))
if 100<=n<=999 and n%10==0:
    print("three digit number and multiple of 10")
else:
    print("condition not satisfied")

#three digit number and multiple of 2,5 and 10
n=int(input("enter the number"))
if 100<=n<=999 and n%2==0 and n%5==0 and n%10==0:
    print("three digit number and multiple of 2,5 and 10")
else:
    print("condition not satisfied")

#if both even product,else sum
a=int(input("enter the first number"))
b=int(input("enter the second number"))
if a%2==0 and b%2==0:
    print("product:",a*b)
else:
    print("sum:",a+b)

#buzz number
n=int(input("enter the number"))
if n%7==0 or n%10==7:
    print("buzz number")
else:
    print("not a buzz number")

#if elif else
#largest among three numbers
a=int(input("enter the first number"))
b=int(input("enter the second number"))
c=int(input("enter the third number"))
if a>=b and a>=c:
    print("largest:",a)
elif b>=a and b>=c:
    print("largest:",b)
else:
    print("largest:",c)

#smallest among three numbers
a=int(input("enter the first number"))
b=int(input("enter the second number"))
c=int(input("enter the third number"))
if a<=b and a<=c:
    print("smallest:",a)
elif b<=a and b<=c:
    print("smallest:",b)
else:
    print("smallest:",c)

#positive,negative or zero
num=int(input("enter the number"))
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")

#library fine
days = int(input("Enter number of late days: "))

if days <= 5:
    amount = days * 0.40
elif days <= 10:
    amount = days * 0.65
else:
    amount = days * 0.80

print("Fine: Rs", amount)


#two numbers and operations
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operation (+, -, x, /): ")

if op == "+":
    result = num1 + num2
    print("Result:", result)

elif op == "-":
    result = num1 - num2
    print("Result:", result)

elif op == "x":
    result = num1 * num2
    print("Result:", result)

elif op == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Division by zero is not allowed")

else:
    print("Invalid operation")


#number is multiple of 5,3 and 7
num = int(input("Enter a number: "))

if num % 5 == 0 and num % 3 == 0 and num % 7 == 0:
    print("The number is a multiple of 5, 3, and 7")
else:
    print("The number is NOT a multiple of 5, 3, and 7")


#parcel booking
weight = int(input("Enter weight of the parcel (in grams): "))
booking = input("Enter booking type (O for Ordinary, E for Express): ")

if weight <= 100:
    if booking == "O":
        charge = 80
    elif booking == "E":
        charge = 100
    else:
        print("Invalid booking type")
        charge = None

elif weight <= 500:
    if booking == "O":
        charge = 150
    elif booking == "E":
        charge = 200
    else:
        print("Invalid booking type")
        charge = None

elif weight <= 1000:
    if booking == "O":
        charge = 210
    elif booking == "E":
        charge = 250
    else:
        print("Invalid booking type")
        charge = None

else:
    if booking == "O":
        charge = 250
    elif booking == "E":
        charge = 300
    else:
        print("Invalid booking type")
        charge = None

if charge is not None:
    print("Parcel Charge: ₹", charge)


#laptop price discount
price = int(input("Enter price of laptop: "))

if price <= 50000:
    discount = 0
elif price <= 100000:
    discount = price * 10 / 100
elif price <= 150000:
    discount = price * 15 / 100
else:
    discount = price * 20 / 100

total_price = price - discount

print("Price of laptop :", price)
print("Discount :", discount)
print("Total Price :", total_price)




