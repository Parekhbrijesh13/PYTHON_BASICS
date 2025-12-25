s = {10,10,20,30,40,50}
print(s)
print(type(s))
s1 = set("Hello")
print(s1)

s.update([60,70])
print(s)
s.remove(40)
print(s)

#Frozenset

fs = frozenset(s)
print(fs)
print(type(s))
