import turtle
screen=turtle.Screen()
screen.bgcolor("black")
screen.title("Neon mandala")

board=turtle.Turtle()
board.speed("fastest")
board.hideturtle()

colors=['red','orange','yellow','green','blue','purple']
for i in range(80):
    board.color(colors[i%6])
    board.forward(i*3)
    board.left(59)
    board.width(i/100+1)

board.penup()
board.goto(0,-200)
board.setheading(90)
board.pendown()
board.color("white","black")
board.begin_fill()
for i in range(5):
    board.forward(400)
    board.right(144)
board.end_fill()

board.penup()
board.goto(0,0)
board.pendown()
petal=['red','black','yellow','white','blue','purple']
for i in range(36):
    board.color(petal[i%6],petal[(i+2)%6])
    board.begin_fill()

    for j in range(4):
        board.forward(100)
        board.right(90)
    board.end_fill()
    board.right(10)

turtle.done()