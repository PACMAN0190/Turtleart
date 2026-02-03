from turtle import * 
from colorsys import * 
speed(0) 
bgcolor('black')  
pensize(2)  
n = 100
h= 0             
penup() 
setposition(0, -50) 
pendown() 

for i in range(n):
   color(hsv_to_rgb(h, 1, 1))  
   h += 0.03 
   circle(100+i*5)
   rt(10) 
hideturtle() 
done()  