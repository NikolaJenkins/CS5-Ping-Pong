# main file
Web VPython 3.2
# for Trinket glowscript, you need the line    GlowScript 3.2 VPython


#
# game_starter.py
#
# Building an interaction with 3D graphics using Python
#   Documentation: http://www.glowscript.org/docs/VPythonDocs/index.html
#   Examples:      http://www.glowscript.org/#/user/GlowScriptDemos/folder/Examples/
#

scene.bind('keydown', keydown_fun)     # Function for key presses
scene.bind('click', click_fun)         # Function for mouse clicks
scene.background = 0.8*vec(1, 1, 1)    # Light gray (0.8 out of 1.0)
scene.width = 640                      # Make the 3D canvas larger
scene.height = 480


# +++ start of OBJECT_CREATION section
# These functions create "container" objects, called "compounds"



# The ground is represented by a box (vPython's rectangular solid)
# http://www.glowscript.org/docs/VPythonDocs/box.html
#
ground = box(size = vec(20, 1, 20),
             pos = vec(0, -1, 0),
             color = .4*vec(1, 1, 1))

# Create two walls, also boxes
#

# Create a ball that we will be able to control
#
ball = sphere(size = 1.0*vec(1, 1, 1),  # Ball is an object of class sphere
              color = vec(0.8, 0.5, 0.0)
              )
ball.vel = vec(0, 0, 0)                 # This is its initial velocity
paddle = box(size = vec(5, .25, 5),
             pos = vec(0, 5, 0),
             color = color.orange)
paddle.mass = 175
paddle.vel = vec(0, 0, 0)

# +++ end of OBJECT_CREATION section


# +++ start of ANIMATION section

# Other constants
#
RATE = 30                # The number of times the while loop runs each second
dt = 1.0/(1.0*RATE)      # The time step each time through the while loop
scene.autoscale = False  # Avoids changing the view automatically
scene.forward = vec(0, -3, -2)  # Ask for a bird's-eye view of the scene...
GRAVITY = 9.8

# This is the "event loop" or "animation loop"
# Each pass through the loop will animate one step in time, dt
#
while True:

    rate(RATE)                              # Maximum number of times per second
                                            # ..that the while loop runs

    # +++ Start of PHYSICS UPDATES -- update all positions here, every time step

    ball.pos = ball.pos + ball.vel*dt       # Update the ball's position

    # +++ End of PHYSICS UPDATES -- be sure new objects are updated appropriately!
    if ball.pos.y > 0:
        ball.vel.y -= GRAVITY * dt
    else:
        bounce(ball, 0.75)

    # +++ Start of COLLISIONS -- check for collisions & do the "right" thing

    # +++ End of COLLISIONS



# +++ Start of EVENT-HANDLING section--separate functions for
#                                keypresses and mouse clicks...

def keydown_fun(event):
    """This function is called each time a key is pressed."""
    # ball.color = randcolor()  # This turns out to be very distracting!
    key = event.key
    ri = randint(0, 10)
    print("key:", key, ri)      # Prints the key pressed--caps only...

    amount = 0.42               # "Strength" of the keypress's velocity changes
    if key == 'up' or key in 'wWiI':
        paddle.vel = paddle.vel + vec(0, 0, -amount)
    elif key == 'left' or key in 'aAjJ':
        paddle.vel = paddle.vel + vec(-amount, 0, 0)
    elif key == 'down' or key in 'sSkK':
        paddle.vel = paddle.vel + vec(0, 0, amount)
    elif key == 'right' or key in "dDlL":
        paddle.vel = paddle.vel + vec(amount, 0, 0)
    elif key in ' rR':
        paddle.vel = vec(0, 0, 0) # Reset! via R or the spacebar, " "
        paddle.pos = vec(0, 0, 0)

def click_fun(event):
    """This function is called each time the mouse is clicked."""
    print("event is", event.event, event.which)

# +++ End of EVENT-HANDLING section



# +++ Other functions can go here...

def choice(L):
    """Implements Python's choice using the random() function."""
    LEN = len(L)                        # Get the length
    randomindex = int(LEN*random())     # Get a random index
    return L[randomindex]               # Return that element

def randint(low, hi):
    """Implements Python's randint using the random() function.
       returns an int from low to hi _inclusive_ (so, it's not 100% Pythonic)
    """
    if hi < low:
        low, hi = hi, low               # Swap if out of order!
    LEN = int(hi) - int(low) + 1.       # Get the span and add 1
    randvalue = LEN*random() + int(low) # Get a random value
    return int(randvalue)               # Return the integer part of it

def randcolor():
    """Returns a vector of (r, g, b) random from 0.0 to 1.0."""
    r = random()           # This is different than Python's random.uniform
    g = random()           # ..it automatically uses 0.0 to 1.0
    b = random()
    return vec(r, g, b)                 # A color is a three-element vector

def paddle_bounce(ball, paddle, res_coef = 0.85):
    """Paddle collisions!
       Ball must have a .vel field and a .pos field.
       Paddle must have a .vel field, a .pos field, and a .angle field
    """
    if mag(ball.pos - paddle.pos) < ball.radius:
        ball.vel = (paddle.vel * paddle.mass + ball.vel * ball.mas + paddle.mass * res_coef * (paddle.vel - ball.vel)) / (paddle.mass + ball.mass)

def bounce(ball, res_coef = 1):
    if abs(ball.vel.y) > .1:
        ball.vel.y *= (-res_coef)
    else:
        ball.vel.y = 0
