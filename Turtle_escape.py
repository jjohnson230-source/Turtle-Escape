import turtle
import random
import winsound
turtle.setup(1300,1300)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("#A4E2FF")             # Set the background color
canvas = wn.getcanvas()              
maze_maker = turtle.Turtle()
timer = turtle.Turtle()
scare = turtle.Turtle()

time = 30
wall_length = 70
width = 55
collision_size = 5
font_setup = ("Arial", 20, "normal")
sound_list = ["Class codes/Turtle Escape/goofy-ahh-scream-194130.wav","Class codes/Turtle Escape/ah-scream-short-326375.wav","Class codes/Turtle Escape/augh_meme_-_sound_effect.wav"]
scare_list = ["Class codes/Turtle Escape/jumpscare-gif.gif","Class codes/Turtle Escape/scarier_jeff_the_killer_jumpscare___by_thebobby65_dfgfg3a-fullview.gif","Class codes/Turtle Escape/emoji_hands.gif"]

for shape in scare_list:
   wn.register_shape(shape)

scare.hideturtle()

timer.hideturtle()
timer.speed(0)
timer.penup()
timer.goto(-340,350)
timer.write("Timer: ----",font=font_setup)

maze_maker.hideturtle()
maze_maker.speed(0)
maze_maker.shapesize(.4)
maze_maker.pensize(4)
maze_maker.color("#47A35E")
maze_maker.penup()
maze_maker.goto(-500,-500)
maze_maker.pendown()
for i in range(4):
   maze_maker.forward(1000)
   maze_maker.left(90)
maze_maker.pencolor("black")
maze_maker.penup()
maze_maker.goto(10,20)
maze_maker.pendown()

tess = turtle.Turtle() 
tess.penup()
tess.speed(0)
tess.goto(-800,-800)



tess.shape("turtle")
tess.color("#47A35E")

   

	
#Build the maze
for i in range(12):
   for i in range(2):
      door_no_door = random.randint(0,10)
      if door_no_door <= 6:
         door_distance = random.randint(20,(wall_length-30))
         maze_maker.forward(door_distance)
         maze_maker.penup()
         maze_maker.forward(width)
         maze_maker.pendown()
         if wall_length > 275:
            x = maze_maker.xcor()
            y = maze_maker.ycor()
            heading = maze_maker.heading()
            maze_maker.right(90)
            maze_maker.forward(width)
            maze_maker.goto(x,y)
            maze_maker.setheading(heading)
         maze_maker.forward(wall_length-(width+door_distance))
      else:
         maze_maker.forward(wall_length)
      maze_maker.right(90)
   wall_length += width

tess.goto(-30,0)
tess.speed(3)
   


def countdown():
   global time
   scare.hideturtle()
   if time == 0:
      wn.bgcolor("#FF5757")
      tess.hideturtle()
      maze_maker.clear()
      maze_maker.penup()
      maze_maker.goto(-30,-30)
      maze_maker.write("You lose!", font=("Arial", 40, "bold"))
   elif (abs(int(tess.xcor())) > 430) or (abs(int(tess.ycor())) > 430):
      wn.bgcolor("#64DA6E")
      tess.hideturtle()
      maze_maker.clear()
      maze_maker.penup()
      maze_maker.goto(-30,-30)
      maze_maker.write("You win!", font=("Arial", 40, "bold"))
   else:
      timer.clear()
      timer.write(f"Time left: {time}",font=font_setup)
      time -= 1
      scare_chance = random.randint(0,20)
      if scare_chance <= 2:
         scare.shape(random.choice(scare_list))
         scare.shapesize(3)
         scare.showturtle()
         winsound.PlaySound(random.choice(sound_list),winsound.SND_FILENAME)
         

      timer.getscreen().ontimer(countdown,1000)

def collision():
   x = tess.xcor()
   y = tess.ycor()
   x1 = x - collision_size
   x2 = x + collision_size
   y1 = y - collision_size
   y2 = y + collision_size
   overlapping_items = canvas.find_overlapping(x1, y1, x2, y2)
   if len(overlapping_items) > 1:
      tess.color("red")
      tess.hideturtle()
      tess.speed(0)
      tess.goto(-20,0)
      tess.speed(3)
      tess.showturtle()
      tess.color("#47A35E")
      
   # This MUST be aligned with the lines above it.
   wn.ontimer(collision, 30)

   






# The next four functions are our "event handlers".
def h1():
   tess.forward(20)

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
    wn.bye()                        # Close down the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "Escape")

# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.ontimer(countdown,1000)
collision()
wn.listen()
wn.mainloop()