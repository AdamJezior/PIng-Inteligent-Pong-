"""
This is a comment
written in
more than just one line
"""
#this is a single line comment

"""
types of variables in python
Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
"""
"""     text menu
def on_click():
    lbl.config(text=f"Hello, {entry.get()}!")

root = tk.Tk()
root.title("UI title")
root.geometry('350x200')

lbl = tk.Label(root, text="Enter your name:")
lbl.pack(pady=5)

entry = tk.Entry(root)
entry.pack(pady=5)

btn = tk.Button(root, text="Greet", command=on_click)
btn.pack(pady=5)
"""
import tkinter as tk

root = tk.Tk()

# root window title and dimension
root.title("PIng-Intelligent-Pong")

#root.geometry('1880x980')  max
root.geometry('280x180')
global player_name1
global player_name2
global player1_score
global player2_score
global score_lim
global ball_sped
global match_time_entry
global player_color1
global player_color2

player_name1 = ""
player_name2 = ""
player1_score = 0
player2_score = 0
score_lim = 0
ball_sped = 0
match_time_entry = 0
player_color1 = ""
player_color2 = ""

def Start():
    global player_name1
    global player_name2
    global player1_score
    global player2_score
    global score_lim
    global ball_sped
    global match_time_entry
    global player_color1
    global player_color2
    if player_color1 == "":
       player_color1 = "white"
    if player_color2 == "":
       player_color2 = "white"
    if player_name1 == "":
       player_name1 = "Player 1"
    if player_name2 == "":
       player_name2 = "Player 2"
    if score_lim == 0:
       score_lim = 15
    if ball_sped == 0:
       ball_sped = 1
    if match_time_entry == 0:
       match_time_entry = 60
    
    import turtle;


    window = turtle.Screen()
    window.bgcolor("black")
    window.setup(width=1000, height= 600)
    window.tracer(0)




    paddle1 = turtle.Turtle()
    paddle1.speed(0)
    paddle1.shape("square")
    paddle1.color(player_color1)
    paddle1.shapesize(stretch_wid = 5, stretch_len = 1)
    paddle1.penup()
    paddle1.goto(-350, 0)

    paddle2 = turtle.Turtle()
    paddle2.speed(0)
    paddle2.shape("square")
    paddle2.color(player_color2)
    paddle2.shapesize(stretch_wid = 5, stretch_len = 1)
    paddle2.penup()
    paddle2.goto(350, 0)

    line1 = turtle.Turtle()
    line1.color("white")
    line1.shape("square")
    line1.shapesize(stretch_wid = 0.1, stretch_len = 100)
    line1.penup()
    line1.goto(375 , 290 )
    line1.setheading(270)
    line1.pendown()
    line1.forward(580)
    line1.hideturtle

    line2 = turtle.Turtle()
    line2.color("white")
    line2.shape("square")
    line2.shapesize(stretch_wid = 0.1, stretch_len = 100)
    line2.penup()
    line2.goto(-375 , 290 )
    line2.setheading(270)
    line2.pendown()
    line2.forward(580)
    line2.hideturtle

    def GameUI():
        # Player 1 name
        lbl1 = turtle.Turtle()
        lbl1.speed(0)
        lbl1.color("white")
        lbl1.penup()
        lbl1.hideturtle()
        lbl1.goto(-425, 250)
        lbl1.write(player_name1, align="center", font=("Arial", 16, "normal"))

        # Player 1 wins
        lbl2 = turtle.Turtle()
        lbl2.speed(0)
        lbl2.color("white")
        lbl2.penup()
        lbl2.hideturtle()
        lbl2.goto(-425, 220)
        lbl2.write("Wins: " + str(player1_score), align="center", font=("Arial", 14, "normal"))

        # Player 2 name
        lbl3 = turtle.Turtle()
        lbl3.speed(0)
        lbl3.color("white")
        lbl3.penup()
        lbl3.hideturtle()
        lbl3.goto(425, 250)
        lbl3.write(player_name2, align="center", font=("Arial", 16, "normal"))

        # Player 2 wins
        lbl4 = turtle.Turtle()
        lbl4.speed(0)
        lbl4.color("white")
        lbl4.penup()
        lbl4.hideturtle()
        lbl4.goto(425, 220)
        lbl4.write("Wins: " + str(player2_score), align="center", font=("Arial", 14, "normal"))

        # Match time
        lbl5 = turtle.Turtle()
        lbl5.speed(0)
        lbl5.color("white")
        lbl5.penup()
        lbl5.hideturtle()
        lbl5.goto(0, 250)
        lbl5.write("Match Time: " + str(match_time_entry), align="center", font=("Arial", 14, "normal"))

    def paddle1_up():
        y = paddle1.ycor()
        if y<250:
            paddle1.sety(y+20)

    def paddle1_down():
        y= paddle1.ycor()
        if y>-250:
            paddle1.sety(y-20)

    def paddle2_up():
        y = paddle2.ycor()
        if y<250:
            paddle2.sety(y+20)

    def paddle2_down():
        y= paddle2.ycor()
        if y>-250:
            paddle2.sety(y-20)


    window.listen()
    window.onkeypress(paddle1_up,"w")
    window.onkeypress(paddle1_down,"s")
    window.onkeypress(paddle2_up,"Up")
    window.onkeypress(paddle2_down,"Down")



    while True:
        window.update()
        GameUI()


def settings():
    root = tk.Tk()
    root.title("Settings")
    root.geometry('350x350')
    
    def start_player_names():
        root.destroy()
        player_names()
    def start_player_colours():
        root.destroy()
        player_colours()
    def start_score_limit():
        root.destroy()
        score_limit()
    def start_ball_speed():
        root.destroy()
        ball_speed()
    def return_to_main_menu():
        root.destroy()
        main_menu()
    def start_match_time():
        root.destroy()
        match_time()

    lbl = tk.Label(root, text = "Settings\n")
    lbl.pack(pady=5)
    btn = tk.Button(root,text = "Enter player names",fg = "black", command=start_player_names)
    btn.pack(pady=5)
    btn = tk.Button(root,text ="Enter player colours",fg = "black", command=start_player_colours)
    btn.pack(pady=5)
    btn = tk.Button(root,text ="Enter score limit",fg = "black", command=start_score_limit)
    btn.pack(pady=5)
    btn = tk.Button(root,text ="Enter game speed",fg = "black", command=start_ball_speed)
    btn.pack(pady=5)
    btn = tk.Button(root,text ="Enter match time",fg = "black", command=start_match_time)
    btn.pack(pady=5)
    btn = tk.Button(root,text ="Back to main menu",fg = "black", command=return_to_main_menu)
    btn.pack(pady=5)

# button widget with red color text
# inside
def main_menu():
    lbl = tk.Label(root,text = "PING- Intelligent Pong\nA game by: Adam Jezior, Nathan Weir, Ryan Fadden,\n")
    lbl.grid(column=0, row=0)
    btn = tk.Button(root, text = "1. Start Game" ,fg = "red", command=Start)
    btn.grid(column=0, row=1)
    btn = tk.Button(root, text = "2. Settings" ,fg = "red", command=settings)
    btn.grid(column=0, row=2)
    btn = tk.Button(root, text = "3. Exit Game" ,fg = "red", command=exit)
# set Button grid
    btn.grid(column=0, row=3)

def player_names():
    global player_name2
    global player_name1
    root = tk.Tk()
    root.title("Player names")
    root.geometry('350x250')
    lbl = tk.Label(root,text = "Enter player names:\n")
    lbl.pack(pady=5)

    lbl = tk.Label(root,text = "Player 1: \n")
    lbl.pack(pady=5)
    p1n = tk.Entry(root)
    p1n.pack(pady=5)


    lbl = tk.Label(root,text = "Player 2: \n")
    lbl.pack(pady=5)
    p2n = tk.Entry(root)
    p2n.pack(pady=5)


    def start_display_player_names():
        global player_name1
        global player_name2
        player_name1 = p1n.get()
        player_name2 = p2n.get()
        root.destroy()
        dispPlayerNames()
    btn = tk.Button(root, text="Submit", command=start_display_player_names)
    btn.pack(pady=5)

def dispPlayerNames():
    global player_name1
    global player_name2
    root = tk.Tk()
    root.title("confirmation screen")
    root.geometry('350x200')
    def start_settings():
        root.destroy()
        settings()
    def start_player_names():
        root.destroy()
        player_names()
    lbl = tk.Label(root, text = "Player 1:"+ player_name1 + ", Player 2: " + player_name2)
    lbl.pack(pady=5)
    btn = tk.Button(root, text="Confirm", command=start_settings)
    btn.pack(pady=5)
    btn = tk.Button(root, text="Cancel", command=start_player_names)
    btn.pack(pady=5)
    
def player_colours():
    global player_color1
    global player_color2
    root = tk.Tk()
    root.title("Player colours")
    root.geometry('350x250')
    lbl = tk.Label(root,text = "Enter player colours:\n")
    lbl.pack(pady=5)

    lbl = tk.Label(root,text = "Player 1: \n")
    lbl.pack(pady=5)
    p1c = tk.Entry(root)
    p1c.pack(pady=5)

    lbl = tk.Label(root,text = "Player 2: \n")
    lbl.pack(pady=5)
    p2c = tk.Entry(root)
    p2c.pack(pady=5)

    def start_display_player_colors():
        global player_color1
        global player_color2
        player_color1 = p1c.get()
        player_color2 = p2c.get()
        root.destroy()
        dispPlayerColors()
    btn = tk.Button(root, text="Submit", command=start_display_player_colors)
    btn.pack(pady=5)

def score_limit():
    root = tk.Tk()
    root.title("Score Limit")
    root.geometry('350x200')
    lbl = tk.Label(root, text="Enter score limit:")
    lbl.pack(pady=5)
    score_entry = tk.Entry(root)
    score_entry.pack(pady=5)

    def set_score_limit():
        global score_lim
        score_lim = int(score_entry.get())
        root.destroy()
        settings()
    btn = tk.Button(root, text="Submit", command=set_score_limit)
    btn.pack(pady=5)

def dispPlayerColors():
    global player_color1
    global player_color2
    root = tk.Tk()
    root.title("Player Colors")
    root.geometry('350x250')
    lbl = tk.Label(root, text="Player 1 Color: " + player_color1)
    lbl.pack(pady=5)
    lbl = tk.Label(root, text="Player 2 Color: " + player_color2)
    lbl.pack(pady=5)
    def start_settings():
        root.destroy()
        settings()
    def start_player_colours():
        root.destroy()
        player_colours()
    btn = tk.Button(root, text="Confirm", command=start_settings)
    btn.pack(pady=5)
    btn = tk.Button(root, text="Cancel", command=start_player_colours)
    btn.pack(pady=5)
    

def ball_speed():
    global speed_entry
    root = tk.Tk()
    root.title("Ball Speed")
    root.geometry('350x200')
    lbl = tk.Label(root, text="Enter ball speed:")
    lbl.pack(pady=5)
    speed_entry = tk.Entry(root)
    speed_entry.pack(pady=5)

    def set_ball_speed():
        global ball_sped
        ball_sped = int(speed_entry.get())
        root.destroy()
        settings()
    btn = tk.Button(root, text="Submit", command=set_ball_speed)
    btn.pack(pady=5)

def match_time():
    global match_time_entry
    root = tk.Tk()
    root.title("Match Time")
    root.geometry('350x200')
    lbl = tk.Label(root, text="Enter match time (in seconds):")
    lbl.pack(pady=5)
    match_time_entry = tk.Entry(root)
    match_time_entry.pack(pady=5)

    def set_match_time():
        global match_time
        match_time = int(match_time_entry.get())
        root.destroy()
        settings()
    btn = tk.Button(root, text="Submit", command=set_match_time)
    btn.pack(pady=5)
main_menu()
root.mainloop()
