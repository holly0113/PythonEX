from turtle import *

ht()
rdata = ((0,16),(-2,14),(-3,11),(-3,6),(-2,5),(-2,7),
(-1,10),(-2,7),(-2,5),(-3,6),(-3,10),(-4,13),
(-5,13),(-4,2),(-5,-10),(-4,-10),(-3,-4),
(0,-5),(3,-4),(4,-10),(5,-10),(4,2),(5,13),
(4,13),(3,10),(3,6),(2,5),(2,7),(1,10),
(2,7),(2,5),(3,6),(3,11),(2,14))

getscreen().register_shape("rabbit",rdata)

shapes = ["arrow","turtle","circle","square","triangle","classic","rabbit"]
colors = ["black","green","black","black","black","black","red"]
colors_fill = ["white","white","white","white","white","white","white"]

ttls = []
for i in range(len(shapes)):
    ttls.append(Turtle())
    ttls[i].up()
    ttls.shape(shapes[i])
    ttls[i].color(colors[i], colors_fill[i])
    for j in range(i*3):
        ttls[i].fd(20)
        ttls[i].left(10)