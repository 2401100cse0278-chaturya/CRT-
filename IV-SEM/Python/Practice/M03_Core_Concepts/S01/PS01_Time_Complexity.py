def Linear_Search(elements,target):
    for i in range(len(elements)):
        if target==elements[i]:
            return i
    return -1
print (Linear_Search([12,45,78,69,32],12))
print (Linear_Search([12,45,78,69,32],78))
print (Linear_Search([12,45,78,69,32],32))
'''
list=[]
Built in methods:
Add:
1:append
2.insert
3.extend
remove
1.pop
2.remove
3.clear
sort()
revers()
index()
copy()count()

Built in functions
1.max()
2.min()
3.len()
4.list()

'''