"""
a = lambda x:x * x
print(a(2))


a = lambda a,b,c:a + b + c
print(a(2,8,55))


a = lambda a,b:(a + b) / ( a - b)
print(a(10,5))



a = lambda x: "neg" if x < 0 else "pos"

print(a(7))



a = (lambda x:x * x, 2)
print(a)


list1 = [1,2,3,4,5,6,7,8]
even_list = (list(filter(lambda x : x%2==0,list1)))

print(even_list)



list1 = [1,2,3,4,5,6,7,8]
mul_list = (list(map(lambda x : x * 2,list1)))

print(mul_list)
==================================
Q:1
a = lambda x : len(x) 
print(a("besant"))

"""


