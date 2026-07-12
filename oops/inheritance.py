'''#single inheritance
class Alpha:
    def fun1(self):
        print("fun1()")
class Beta(Alpha):
    pass
o=Beta()
o.fun1()
print(dir(Alpha))#it is a method it describe the variable and methods present in thta class
v=dir(object)
print(v,"\nlength:",len(v))'''
'''#multilevel inheritance
class Alpha:
    def fun1(self):
        print("base class1")
class Beta:
    def fun1(self):
        print("base class2")
class gamma(Alpha,Beta):#child of above classes
    pass
g=gamma()
g.fun1()
g.fun1()
#help(gamma)#shows method resolution order and c3 linerisation fisrt check top most parent and then chack from left to right. when child has multiple parents gamma=gamma+merge(alpha Object,beta Object,list(parent objects)alphaObejctbetaobject) result mro is gamma,Alpha,beta,object
#print(gamma.__mro__)
#print(gamma.mro())'''
'''class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        super().sound()
        print("Bark")

d = Dog()
d.sound()'''