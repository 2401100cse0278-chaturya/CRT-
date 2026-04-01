#string is collection of character enclosed in quotes
#string is immutable

s='Python'
s1="Python"
s2='''
pyhtona
is
intresting'''
print(s+s1)#concatenation
print(s1*2)#Repitition
print("on" in s1)

#Built in functions
s='python'
print(len(s))
print(max(s))
print(min(s))
print(max("abc123ABC"))

#Built-in methods

s="pyhton"
s=s.replace("y",'Y')
print(s)

print(dir(str))
s.find("on")
print(s.find("xyz"))

#Reverse a string without using slice range
s=input()
res=" "
stop=-1*(len(s)+1)
for i in range(-1,stop,-1):
    res +=s[i]
print(res)

#Anagram
#ex:
#s1=paces then s2=space

s1 = "paces"
s2 = "space"

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")