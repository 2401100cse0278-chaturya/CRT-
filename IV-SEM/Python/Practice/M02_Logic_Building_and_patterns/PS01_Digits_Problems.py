#Count the number of digits in a number

'''n=int(input())
temp = n
count=0
while n>0:
    count += 1
    n //=10
print(count)


#2.Find the sum of digits of a number.
n=int(input())
s=0
while n>0:
    s+=(n%10)
    n//=10
print(s)
'
#3.count even or odd in digit
n=int(input())
odd=0
even=0
while n>0:
    d=n%10123
    if d%2==0:
        even +=1
    else:
        odd+=1
    n//=10

print(even,odd)
'''
#digital sum from user
#789==>24==>6
#12345==>15==>6
n=int(input())
print(sum(list(map(int,str(n)))))