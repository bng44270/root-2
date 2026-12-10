##########################
# this script generates a spiral based on root 2 squares
# where the diaginal of a 1x1 square composes the side of
# the next square always rotated at a 45 degree angle.
# This pattern continues for a total of 24 itterations.
# This can be changed by modifying the value of the
# ITERATIONS variable on line  16.
# The spiral begins at the center point of the diagonal
# and continues to the center point of the diagonals
# on all subsequent squares.
##########################

import math
from svg_turtle import SvgTurtle

ITERATIONS=24

# Create a 500x500 SVG canvas
t = SvgTurtle(3000, 3000)

t.pensize(0.05)

t.penup()
t.home()
t.pencolor("red")
t.pendown()
t.forward(math.sqrt(2)**0)
for i in range(0,ITERATIONS-1):
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.left(90)
  t.forward(math.sqrt(2)**i)
  t.left(135)
  t.forward(math.sqrt(2)**(i+1))

t.penup()
t.pencolor("blue")
t.home()
t.left(45)
t.forward(math.sqrt(2)/2)
t.pendown()
t.left(90)
t.forward(math.sqrt(2)/2)
for i in range(0,ITERATIONS-1):
  t.left(45)
  t.forward(math.sqrt(2)**i)

t.save_as("svg/root-2-spiral.svg")
