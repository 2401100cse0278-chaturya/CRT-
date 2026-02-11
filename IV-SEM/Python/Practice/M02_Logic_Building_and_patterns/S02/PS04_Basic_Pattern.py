'''1.Square star pattern

n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()

2.Right angle triangle


n=int(input())
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()

3.Inverted Trinagle

n=int(input())
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()

4.Number Tringle
'''
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()