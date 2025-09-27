from turtle import*
import colorsys as cs
bgcolor("black")
speed(0)
tracer(0)
h=0
for i in range(300):
    a=cs.hsv_to_rgb(h,1,1)
    pencolor(a)
    fd(i)
    left(143)
    h+=1/360
done()