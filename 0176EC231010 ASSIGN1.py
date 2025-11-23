#ENROLLMENT:0176EC231010
#NAME:DISHA BADGUJAR
#BATCH:6
#BATCH TIME:MTF(12:10 TO 1:50)


#IF ELSE PROBLEMS
#Q1.Write a program to check whether a number is positive, negative, or zero.
num=int(input("enter the number to be checked:"))
if num > 0:
    print("the number is positive")
elif num < 0:
    print("the number is negative")
else:
    print("the number is zero")

#Q2.Write a program to check whether a number is even or odd.
num=int(input("enter the number:"))
if num%2==0:
    print("the number id even")
else:
    print("the number is odd")

#Q3.Write a program to check if a given year is a leap year or not.
year=int(input("enter the year:"))
if year%4==0:
    print("it is a leap year")
else:
    print("it is not a leap year")

#Q4.Write a program to find the greatest of two numbers.
num1=int(input("enter the first number:"))
num2=int(input("enter the second number:"))
if num1>num2:
    gr=num1
elif num2>num1:
    gr=num2
else:
    print("both the nums are equal")
print("the greatest of the two is:",gr)

#Q5.Write a program to check whether a person is eligible to vote (age >= 18).
age=int(input("enter the age:"))
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

#Q6.Write a program to check whether a given character is a vowel or consonant.
vowels=['a','e','i','o','u']
ch=str(input("enter the character:"))
if ch in vowels:
        print("it is a vowel")
else:
    print("it is a consonant")

#Q7.Write a program to check if a number is divisible by 5.
num=int(input("enter the number:"))
if num%5==0:
    print("the number is divisible by 5")
else:
    print("the number is not dividible by 5")

#Q8.Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit
num=int(input("enter the number:"))
if len(str(num))==1:
    print("it is single digit")
elif len(str(num))==2:
    print("it is two digit")
else:
    print("it is three dogit or greater number")

#Q9.Write a program to check whether a student has passed or failed (passing marks = 40).
marks=float(input("enter the marks:"))
if marks>=40:
    print("student has passed")
else:
    print("the student failed")

#Q10.Write a program to find whether the entered number is a multiple of both 3 and 7.
num=int(input("enter the number:"))
if num%3==0 and num%7==0:
    print("the entered number is multiple of 3 and 7 both")
else:
    print("the entered number is not multiple of 3 and 7 both")

#nested if else
#Q1.Write a program to find the greatest among three numbers.
a=float(input("enter the first number:"))
b=float(input("enter the second number:"))
c=float(input("enter the third number:"))
max=a
if b>max:
    max=b
if c>max:
    max=c
print("largest number is:",max)

#Q2.Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age=int(input("enter the age:"))
if age<13:
    print("child")
elif age>=13 and age<=19:
    print("teenager")
elif age>=20 and age,=59:
    print("adult")
else:
    print("senior")

#Q3.Write a program to assign grades based on marks:
#90-100: A,
#75-89: B,
#50-74: C,
#35-49: D,
#<35: Fail.
marks=int(input("enter the marks:"))
if marks>=90 and marks<=100:
    grade='A'
elif marks>=75 and marks<=89:
    grade='B'
elif marks>=50 and marks<=49:
    grade='C'
elif marks<35 and marks>=0:
    grade='fail'
else:
    grade='invalid marks'
print("grades are:",grade)

#Q4.Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.
a=int(input("enter the first side:"))
b=int(input("enter the second side:"))
a=int(input("enter the third side:"))
if a==b==c:
    print("itt is an equilateral triangle")
elif a==b or b==c or a==c:
    print("it is an isosceles triangle")
else:
    print("it is a scalene triangle")

#Q5.Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
ch=input("enter the  single character:")
if ch.isupper():
    print("it is an uppercase letter")
elif ch.islower():
    print("its a lowercase letter")
elif ch.isdigit():
    print("its a digit")
else:
    print("it is a special character")

#Q6.Write a program to calculate electricity bill based on units:
#Up to 100 units: ₹5 per unit,
#101–200 units: ₹7 per unit,
#Above 200 units: ₹10 per unit.
unit=int(input("enter the units consumed:"))
if unit<=100:
    bill=unit*5
elif unit<=200:
    bill=unit*7
elif unit>200:
    bill=unit*10
print("the elctricity bill is:",bill)

#Q7.Write a program to determine the largest of four numbers using nested if.
p=int(input("enter first number:"))
q=int(input("enter second number:"))
r=int(input("enter third number:"))
s=int(input("enter forth number:"))
max=p
if q>max:
    max=q
elif r>max:
    max=r
elif s>max:
    max=s
print("largest number is :",max)

#Q8.Write a program to check if a given year is a century year and also a leap year.
year=int(input("enter the year:"))
if year%100==0 and year%400==0:
    print("it is a century year and leap year")
elif year%4==0:
    print("it is leap year but not century")
elif year%100==0:
    print("it is century year but not leap year")
else:
   print("it is neither century nor leap year")

#Q9.Write a program to classify BMI value: Underweight(<18.5), Normal (18.5-24.9), Overweight (25-29.9),Obese (30+).
wg=float(input("enter the weight inkg:"))
ht=float(input("enter the height in cms:"))
bmi=wg/(hg**2)
if bmi<18.5:
    ab='underweight'
elif bmi<=24.9:
    ab='normal'
elif bmi<=29.9:
    ab='overweight'
else:
    ab='obese'
print("BMI is:",bmi)
print("you are:",ab)

#Q10.Write a program to display the smallest number among the three using nested loop.
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
if a<b:
    small=a
elif small>b:
    small=b
elif small>c:
    small=c
print("the smallest is:",small)

#FOR LOOP PROBLEMS
#Q1.Write a program using a for loop to print all Armstrong numbers between 100 and 999.
for num in range(100,1000):
    sum=0
    tem=num
    while(tem>0):
        dig=tem%10
        sum+=dig**3
        tem//=10
        if num==sum:
            print(num,"it is an armstrong number")
        else:
                print(num,"is not an armstrong number")
    
#Q2.Write a program to generate and display the first n prime numbers using a for loop.
n = int(input("Enter till where prime numbers are to be printed: "))
for i in range(2, n + 1):          
    pr = True                
    for j in range(2, i):          
        if i % j == 0:             
            pr = False
            break
        if pr:
        print(i, end=" ")          

        
        
#Q3.Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits
#should not exceed 10.
for num in range(1,501):
    if num%3==0 and sum(int(dig) for dig in str(num))<=10:
        print(num)


#Q4.Write a program using a for loop to print a pyramid of stars (*) of height n.
n=int(input("enter the height of pyramid:"))
for i in range(1,n+1):
    print(" " * (n-i)+"*" * (2*i-1))

#Q5.Write a program to accept a string and check whether it is a pangram
line=str(input("enter the string:"))



#Q6.Write a program using a for loop to print all twin primes between 1 and 100.
num=int(input("enter the number:"))
for num in range(1,101):
    if num%i==0 and num%num==0:
        print(

#Q7.Write a program that accepts a number from the user and prints whether it is a Harshad number (number
#divisible by the sum of its digits) using a for loop.
num=int(input("enter thr number:"))
add=0
for dig in str(num):
    add+=int(dig)
if num%add==0:
    print(num,"it is a harshad number")
else:
    print(num,"is not harshad number")

#Q8.Write a program to generate Pascal’s Triangle up to n rows using a for loop.
n=int(input("enter the row number:"))
for i in range(n):
    print(" " * (n-i),end=" ")
    num=1
    for k in range(i+1):
        print(num,end=" ")
        num=num*(i-k)//(k+1)
    print()

#Q9.Write a program using a for loop to display the sum of the series:
#1^2 + 2^2 + 3^2 + ... + n^2
nu=int(input("enter the last number till where you want series:"))
ad=0
for i in range(1,nu+1):
    ad+=i**2
print("the sum of the series is:",ad)

#Q10.Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
#factorials of digits = number itself) using a for loop.
dig=int(input("enter the number:"))
original=dig
sum_of_fact=0
for digit in str(dig):
    fact=1
    for k in range(1,int(digit)+1):
        fact*=k
    sum_of_fact+=fact
if sum_of_fact==original:
    print(original,"is strong number")
else:
    print(original,"is not original number")

#WHILE LOOP PROBLEMS
#Q11.Write a program using a while loop to find the reverse of a number and check if the reversed number is
#prime.
n=int(input("enter the number:"))
org=n
rs=0
while org>0:
    rs=rs*10+org%10
    org=org//10
print("the reversed number iws:",rs)
if rs%rs==0 and rs%1==0:
    print(rs,"is a prime number")
else:
    print(rs,"is a not prime number")

#Q12.Write a program that continues to accept numbers from the user until the sum of digits of all numbers
#entered becomes greater than 100.
total = 0   
while total <= 100:
    num = int(input("Enter the number: "))
    total += sum(int(dig) for dig in str(num))  
    if total<= 100:
        print("Enter more numbers:")

print("sum of digits of all numbers entered is greater than 100")


#Q13.Write a program using a while loop to check whether a number is a Duck number (a number containing zero
#but not starting with zero, e.g., 202, 1203).
nu=int(input("enter the number:"))
org=nu
first_dig=str(nu)[0]
if first_dig=='0':
    print(nu,"is not a duck number")
else:
    found=False
    while nu>0:
        dig=nu%10
        if dig==0:
            found=True
            break
        nu//=10
    if found:
        print("it is a duck number")
    else:
        print("it is not a duck number")

#Q14.Write a program using a while loop to accept a number and check if it is a Happy number.
num=int(input("enter the number:"))
while num!=1:
    sum=0
    tem=num
    while(tem>0):
        dig=tem%10
        sum+=dig**2
        tem//=10
    num=sum
if num==1:
    print("it id happy number")
else:
    print("it is not a happy number")

#Q15.Write a program using a while loop to find the largest prime factor of a given number.
num=int(input("enter the number:"))
n=num
i=2
largest=0
while i<=n:
    if n%i==0:
        largest=i
        n=n//i
    else:
        i+=1
print("the largest prime factor of",num,"is",largest)

#Q16.Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while True:
st=str(input("enter the string:"))
if st==st[::-1]:
    print(st,"isa palindrome")
    break
else:
    print(st,"is not a palindrome")

#Q17.Write a program using a while loop to compute the sum of digits of a number until the result becomes a
#single-digit number (Digital root).
num=int(input("enter the number:"))
org=num
while num>10:
    sum_dig=0
    cr=0
    while cr>0:
        sum_dig=sum_dig+cr%10
        cr//=10
    num=sum_dig
print("digital roor of ",org,"is",num)

#Q18.Write a program using a while loop to generate the Collatz sequence for a given number.
num=int(input("enter the numebr:"))
seq=[num]
while num!=1:
    if num%2==0:
        num=num//2
    else:
        num=num*3+1
    seq.append(num)
print("the collatz sequence is:",seq)

#Q19.Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
n=int(input("enter thr number:"))
sq=n*n
string_sq=str(sq)
right=string_sq[-len(str(n)):]
left=string_sq[:-len(str(n))]
s=int(right)+int(left)
if s==n:
    print(n,"is a kaprekar number")
else:
    print(n,"is not a kaprekar number")
    
#Q20.Write a program to simulate an ATM machine using a while loop where a user can:
#• Check balance
#• Deposit money
#• Withdraw money (only if balance is sufficient)
#• Exit
#Continue until the user chooses to exit.
bal=int(input("enter your balance amount:"))
while True:
    print("1.check balance")
    print("2.deposit money")
    print("3.withdraw money")
    print("4.exit")
    ch=input("enter the choice(1 to 4):")
    if ch=='1':
        print("your current balance:",bal)
    elif ch=='2':
        amt=float(input("enter money to deposit:"))
        if amt>0:
            bal+=amt
            print(amt,"deposited")
        else:
            print("invalid deposit amount")
    elif ch=='3':
        amt=float(input("enter the amoubt to be withdrawn:"))
        if amt<=bal and amt>0:
            bal-=amt
            print(amt,"withdrawn ")
        else:
            print("not sufficient balance in your account")
    elif ch=='4':
        print("thank you have a nice day")
        break
    else:
        print("enter the choice between 1 to 4")
            
    


    
    


















    







    



