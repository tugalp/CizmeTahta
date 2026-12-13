import turtle

drawing_board = turtle.Screen()
drawing_board.bgcolor("blue")
drawing_board.title("Python Cizim Tahtası")

turtle_instance = turtle.Turtle()
drawing_board.listen()
def turtle_penhome():
    turtle_instance.penup()
    turtle_instance.home()
    turtle_instance.pendown()
def return_home():
    turtle_instance.home()
def reset():
    drawing_board.reset()
def turtle_right():
    turtle_instance.speed('slow')
    turtle_instance.right(10)
def turtle_left():
    turtle_instance.speed('slow')
    turtle_instance.left(10)
def back_forward():
    turtle_instance.speed('slow')
    turtle_instance.backward(100)
def turtle_forward():
    turtle_instance.speed('slow')
    turtle_instance.forward(100)
def turtle_penup():
    turtle_instance.penup()
def turtle_pendown():
    turtle_instance.pendown()
def ulti():
    turtle_instance.speed('fastest')
    turtle_instance.forward(300)
drawing_board.onkey(turtle_forward, "w")
drawing_board.onkey(fun=back_forward, key="s")
drawing_board.onkey(fun=turtle_right, key="d")
drawing_board.onkey(fun=turtle_left, key="a")
drawing_board.onkey(fun=reset, key="r")
drawing_board.onkey(fun=ulti, key=" ")
drawing_board.onkey(fun=return_home, key="h")
drawing_board.onkey(fun=turtle_penup, key="c")
drawing_board.onkey(fun=turtle_pendown, key="v")
drawing_board.onkey(fun=turtle_penhome, key="z")
turtle.mainloop()