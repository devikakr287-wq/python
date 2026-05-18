x=int(input("enter a month number"))
if m==1:
    print("january")
elif m==2:
    print("february")   
elif m==2:
    print("march")   
elif m==2:
    print("april")   
elif m==2:
    print("may")   
elif m==2:
    print("june")   
elif m==2:
    print("july")   
elif m==2:
    print("august")   
elif m==2:
    print("september")   
elif m==2:
    print("october")   
elif m==2:
    print("number")   
elif m==2:
    print("december")   
else:



import turtle

wn = turtle.Screen()
wn.title("Heart Shape with Text")
wn.bgcolor("white")

pen = turtle.Turtle()
pen.color("red")
pen.pensize(10)
pen.speed(1)

def draw_heart():
    pen.begin_fill()
    pen.left(140)
    pen.forward(180)
    pen.circle(-90, 200)
    pen.left(120)
    pen.circle(-90, 200)
    pen.forward(180)
    pen.end_fill()

def write_text():
    pen.up()
    pen.setpos(0, 50)   # Center the text
    pen.down()
    pen.color("blue")
    pen.write(
        "Hi",
        align="center",
        font=("Arial", 29, "italic", "bold")
    )

# Draw the heart shape
draw_heart()

# Write the text inside the heart
write_text()

# Hide the turtle and finish
pen.hideturtle()
wn.mainloop()