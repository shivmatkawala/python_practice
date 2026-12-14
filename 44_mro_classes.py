# MRO: Method Resolution Order

class A:
    def show(self):
        return "Alpha"

class B(A):
    def deep(self):
        return "So Deep"

class C(B):
    def narrow(self):
        return "wide narrow"

class D(C):
    def doom(self):
        return "Dr Doom"


obj_d = D()
print(obj_d.show())

print(D.__mro__)
print(D.mro())
print(help(D))
