import math
from  math import sin, cos, tan, pow, log, log10, log2, e
PI = math.pi
e = math.e

def Ex1():
    a1 = 15 * 4 - 30 + 12
    a2 = (10+5)/(3+1) - 18/ (5+1)
    a3 = pow(10+2, 2) / (3+1)
    a4 = ((10+2)**2- 24) / (3 + 1)
    return a1, a2, a3, a4

def Ex2():
    b1 = ( 2**0.5 + 3**0.5) / ( 2**0.5 * 3**0.5)
    b2 = 5**(2/3) + 5**(1/3) + 5**5
    return b1, b2

def Ex3():
    c1 = (sin(PI) + cos(PI)) / tan(PI / 4)
    c2 = (log(e**2) + log10(1000) + log2(8) + log(5,125))
    return c1, c2

# main    
a1, a2, a3, a4 = Ex1()
print("Ket qua cua 1a: ", a1)
print("Ket qua cua 1b: ", a2)
print("Ket qua cua 1c: ", a3)
print("Ket qua cua 1d: ", a4)
b1, b2 = Ex2()
print("Ket qua cua 2a: ", b1)
print("Ket qua cua 2b: ", b2)
c1, c2 = Ex3()
print("Ket qua cua 3a: ", c1)
print("Ket qua cua 3b: ", c2)