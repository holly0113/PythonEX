from turtle import *
import numpy as np

rdata = ((0,16),(-2,14),(-3,11),(-3,6),(-2,5),(-2,7),
(-1,10),(-2,7),(-2,5),(-3,6),(-3,10),(-4,13),
(-5,13),(-4,2),(-5,-10),(-4,-10),(-3,-4),
(0,-5),(3,-4),(4,-10),(5,-10),(4,2),(5,13),
(4,13),(3,10),(3,6),(2,5),(2,7),(1,10),
(2,7),(2,5),(3,6),(3,11),(2,14))

getscreen().register_shape("rabbit",rdata)

t1 = Turtle()
t1.shape("turtle")
t1.color("green", "white")
t2 = Turtle()
t2.shape("rabbit")
t2.color("red", "white")
t2.right(86)

n = 19
a = 360 / n
#a = 180 - ((180*(n - 2)) / n)
x = (180*(n - 1))/ n

for i in range(n):
    t1.left(a)
    t1.forward(50)
    t2.right(x)
    t2.forward(335)

done()