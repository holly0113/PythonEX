from turtle import *
n = 5
a = 180 - ((180*(n - 2)) / n)
for i in range(n):
    forward(100)
    left(a)

done()