##########################
# This script generates a series of embedded
# squares beginning with a 1x1 square.  Each
# subsequent square uses the length of the 
# diagonal of the immediately embedded square 
# as the length of its side.  As such the
# outer square is placed at a 45 degree angle
# to the embedded square.
# This pattern continues for a total of 29
# itterations.  This can be changed by modifying
# the value of the ITERATIONS variable on
# line  21.
##########################

import math
from svg_turtle import SvgTurtle

# Create a 500x500 SVG canvas
t = SvgTurtle(3000, 3000)

ITERATIONS = 30

r = [0,45]

t.pencolor("red")
t.pensize(0.05)
t.penup()
for i in range(0,ITERATIONS-1):
  t.home()
  t.left(r[i%2])
  t.forward((math.sqrt(2)**(i+1))/2)
  t.pendown()
  t.left(135)
  t.forward(math.sqrt(2)**i)
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.penup()

t.save_as("svg/root-2-squares.svg")
