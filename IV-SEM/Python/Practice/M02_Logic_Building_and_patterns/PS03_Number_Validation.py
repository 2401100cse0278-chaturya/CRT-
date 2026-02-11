'''
1) write a python code for the factorial of a number?

n=int(input("enter n"))
fact=1
for i in range(1,n+1):
    fact *=i
print(fact)

2)write a python code to check whether a number is Armstrong or not?
ex:153-->1,5,3-->(1**3)+(5**3)+(3**3)==153

n=int(input())
s=0
t=n 
while t>0:
    s+=(t%10)**3
    t //=10
if s==n:
    print("Armstrong ")
else:
    print("Not Armstrong")


3)prime or not

n=int(input())
if n<=1:
    print("not prime")
else:
    for i in range(2,n):
        if i%n==0:
            print("not a prime")
            break
    else:
        print("prime")

4)print a prime numbers eith in a range

start=int(input("enter a start number"))
end=int(input("enter a end number"))
for n in range(start,end+1):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count +=1
    if count==2:
        print(n)
    
5)print Monotonic array?
ex:1,2,3,4,5 -->Monotonic
5,4,3,2,1-->Monotonic
5,4,8,6,2,1-->not monotonic
10,5,6,25,24-->not monotonic

arr=list(map(int,input("Enetr a element").split()))
inc=True
dec=True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        inc=False
    if arr[i]<arr[i+1]:
        dec=False
if inc or dec:
    print("Monotonic")
else:
    print("not monotonic")

6)PALINDROME NUMBER

s=input("enter a number")
if s==s[::-1]:
    print("palindrome")
else:
    print("not palindrome")

7)Reverse a Integer

x=int(input("Enter an integer:"))
sign=1
if x<0:
    sign =-1
    x =-x
rev=0
while x>0:
    digit=x%10
    rev=rev*10+digit
    x //=10
rev=rev*sign 
if rev< -2**31 or rev > 2**31 -1:
    print(0)
else:
    print("Reversed Integer:",rev)

8)Roman to Integer

s=(input("Enter a Roman numeral:"))
values={
    'I' : 1,
    'V' : 5,
    'X' : 10,
    'L' : 50,
    'C' : 100,
    'D' : 500,
    'M' : 1000 
}
total=0
prev=0
for ch in reversed(s):
    if values[ch]<prev:
        total -= values[ch]
    else:
        total += values[ch]
    prev = values[ch]
print("Integer value:",total)

9)Happy numbers

n = int(input("Enter a number: "))

seen = set()

while n != 1 and n not in seen:
    seen.add(n)
    sum_sq = 0
    while n > 0:
        digit = n % 10
        sum_sq += digit * digit
        n //= 10
    n = sum_sq

if n == 1:
    print("Happy Number")
else:
    print("Not a Happy Number")

'''