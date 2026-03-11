'''set:
1.use {} to create a set
2.set does not allow duplicates
3.set is undefined
4.set is mutable
5.set is unordered
6.set is heterogenous
s={1,True,10,12.45,10,9+5j}
print(s,type(s))
print(s[3])

# Adding elements
A={1,2,3}
B={3,4,5}
A.add(4)
B.update({6,7})
print(A,B)

# Remove elements
A.pop()
print(A)
A.remove(2)
print(A)

''
nums=[3,0,1]
n=len(nums)
res=set(range(n+1))
print(res-set(nums))
print(res.pop())
s=(n*(n+1))//2
print(s-sum(nums))

Tuples
defination : It is orderd and immutable collection of data
1.Immutable
2.Accesing -->index postion +ve or -ve
3.Concatenation --> Adding(+)
4.Tuples are immutable
5.Nesting of tuples -->tuple inside the tuple
6.Repetition of tuple
7.Slicing of tuple
8.Deleting a tuple
9.Leetcode problems in tiple(349.657)

t1=(10,23,50,12,45,32,48)
t2=("chaturya","Minni")
print(t1[0])
print(t1[-1])
print(t1+t2)
print(t1,t2)
print(t1*3)
print(t1[1:4])
print(t1[:5])
print(t1[:-1])
del t1

leetcode que 349:
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
       return tuple(set(nums1) & set(nums2))  

       
leetcode que:657

class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x, y = 0, 0
        for move in moves:
            if move == 'U':
                y += 1
            elif move == 'D':
                y -= 1
            elif move == 'R':
                x += 1
            elif move == 'L':
                x -= 1
        return (x, y) == (0, 0)

Dictionary

d={'a':"chaturya"}
print(d)
d2=dict(a="chaturya",b="minni")
print(d2)
print(d2['a'])
print(d2.get('b'))
print(d2.keys())
print(d2.get('b'))
print(d2.values())
d2 = {'age': 19}
print(d2)

#Deleting of dictionary
1.del -->
2.pop() -->removes key return values 
3.popitem() -->removes last inserted key value pair and return it as 
4.clear() -->removes entire dictionary


que : 242 leetcode using dictionaries
'''