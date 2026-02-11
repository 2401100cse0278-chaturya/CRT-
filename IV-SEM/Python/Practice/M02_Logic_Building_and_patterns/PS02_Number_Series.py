#Number Series:
#1.Print n natural numbers
'''
n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(i,end=" ")
 
#2.Print eben numbers:
n=int(input("Enter a number:"))
for i in range(2,n+1,2):
    
    print(i)
   
#3.odd number
n=int(input("Enter a number:"))
for i in range(1,n+1,2):
    print(i)
    
#4.print n fibonaci numbers
n=int(input("Enter a number:"))
a,b=0,1

for i in range(n):
    print(a)
    a,b=b,a+b

#5.Multiplication table
n=int(input("Enter a number:"))
for i in range(1,11):
    print(n, "*" ,i,"=",n*i)
    
#6.print the square of fist n natural numbers
n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(i*i)

    #or 
n=int(input())
print(n**2)
 
#7.print the cube of first n natural numbers 
n=int(input())
print(n**3)

#or
n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(i*i*i)

#8.print Alternative Series.  output=1,-2,3,-4,5,-6....
n=int(input("Enter a number"))
for i in range(1,n+1):
    if i%2==0:
        print(-i)
    else:
        print(i)

#output:1,2,4,7,11,16,22
n=int(input("Enter a number:"))
num=1
diff=1
for i in range(n):
    print(num,end=" ")
    num=num+diff
    diff=diff+1
    '''
#output = 1,2,6,24,120....


