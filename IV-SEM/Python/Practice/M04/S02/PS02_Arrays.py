'''
1)Reverse a Array
a)using slicing function
b)using reverse()
c)using loop

a=[10,23,45,65,1,2,3]
a.sort()
print(a[::-1]) #slicing


a=[10,23,45,65,1,2,3]
a.sort()
a.reverse()
print(a) #using reverse()


a=[10,23,45,65,1,2,3]
rev=[]
for i in range(len(a)):
    rev=[i]+rev
print(rev)



2) check if an array is sorted 


a=[10,23,45,65,1,2,3]
b=True
for i in range(len(a)-1):
    if a[i]>a[i+1]:
        b=False
print(b)


3)find min and max element


a=[10,23,45,65,1,2,3]
print("Min:", min(a))
print("Max:", max(a))

4)Find Second Largest Number

a=[10,23,45,65,1,2,3]
a.sort()
print("Second Largest:", a[-2])

5)Remove Duplicates from array 
'''
a=[10,23,45,65,1,2,3]
a = list(set(a))
print(a)


