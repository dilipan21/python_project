"""
a = 10

def func():
    return a * 20

def tex():
    a = 12
    return a-10


print(func())
print(tex())



x = int(input(" enter any random number:"))
def func_1():
    return x * x


def func_2():
    x = 7
    return x * x


print(func_2())
print(func_1())



def student_score(name,* marks):
    print(name)
    return sum(marks)


print(student_score("ram",70,85,80))



def func_dic(**dict1):
    for k,v in dict1.items():
        print (f'{k},{v}')


print(func_dic({name : "rajan",age : 45,add:"chennai"}))
"""

def func_dic(**dict1):
    for k, v in dict1.items():
        print(f'{k} : {v}')

func_dic(name="rajan", age=45, add="chennai")




























