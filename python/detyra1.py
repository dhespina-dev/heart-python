import math
from turtle import*

def heart1(M):
    return 10*math.sin(M)**5

def heart2(M):
    return 12*math.cos(M)-7*\
math.cos(2*M)-2*\
math.cos(3*M)-\
math.cos(4*M)

speed (0.1)
bgcolor('black')

for i in range(300):
    goto(heart1(i)*18,heart2(i)*18)
    for j in range(1):
        color('red')
done()