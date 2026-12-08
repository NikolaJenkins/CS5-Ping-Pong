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

# combined paddle_weight and paddle_color, added spin transfer and bounciness

paddle_specs = {
    # grams, bounciness, and spin transfer multiplier
    "blue":   {"weight": 150, "bounciness": 0.90, "spin_factor": 1.15, "color": color.blue},
    "red":    {"weight": 175, "bounciness": 0.85, "spin_factor": 1.00, "color": color.red},
    "orange": {"weight": 200, "bounciness": 0.80, "spin_factor": 0.85, "color": color.orange},
}


def make_table(length = 2.74, width = 1.525, thickness = 0.03, table_color = vec(0.0, 0.4, 0.2), bounciness = 0.88):
    """Creates a ping pong table with its playing surface at y = 0.
       Returns a box object with boundary and bounce.
    """
    top_y = 0.0
    table = box(pos = vec(0, top_y - thickness / 2.0, 0),
                size = vec(length, thickness, width),
                color = table_color)
    # Center dividing line along the length of the table
    box(pos = vec(0, top_y + 0.0005, 0),
        size = vec(length, 0.001, 0.005),
        color = color.white)
    table.length = length
    table.width = width
    table.top_y = top_y
    table.left_x = -length / 2.0
    table.right_x = length / 2.0
    table.back_z = -width / 2.0
    table.front_z = width / 2.0
    table.bounciness = bounciness
    return table

def make_net(table, net_height = 0.1525, overhang = 0.15, net_color = color.white, opacity = 0.75):
    """Creates a net across the middle (x = 0) of the given table. Returns a box object.
    """
    full_width = table.width + overhang
    net = box(pos = vec(0, table.top_y + net_height / 2.0, 0),
              size = vec(0.02, net_height, full_width),
              color = net_color,
              opacity = opacity)
    net.height = net_height
    net.top_y = table.top_y + net_height
    net.x = 0.0
    net.half_thickness = 0.01
    net.half_width = full_width / 2.0
    return net

def make_paddle(color_name = "blue", pos = vec(0, 0.15, 0), normal = vec(1, 0, 0)):
    """makes a paddle and returns it
       color_name is "blue", "red", or "orange" (heavier = more mass).
       normal is orientation of paddle (x, z, y)
    """
    spec = paddle_specs.get(color_name, paddle_specs["blue"])
    paddle = box(pos = pos,
                 axis = normal,
                 size = vec(0.02, 0.15, 0.15),
                 color = spec["color"])
    paddle.color_name = color_name
    paddle.weight = spec["weight"]
    paddle.mass = paddle.weight / 1000.0
    paddle.bounciness = spec["bounciness"]
    paddle.spin_factor = spec["spin_factor"]
    paddle.vel = vec(0, 0, 0)
    paddle.orientation = normal / norm(normal)     # Direction the paddle face points
    return paddle

#def make_ball(start_random = False, vertical_velocity = 10, table, side = "blue"):
#    if start_random:
#        rand_pos =
#        if side == "blue":
#            start_pos = vec(-1.38, 0.15, 0)
#        else:
#            start_pos = vec(1.38, 0.15, 0)
#
#    ball = sphere(size = .04 * vec(1, 1, 1),
#                          pos = start_pos,
#                          color = color.orange)

def make_ball(vel = vec(1.3, 0.2, 0.25), vertical_velocity = 10, side = "blue"):
    """makes a ping pong ball with velocity, mass, and velocity fields"""
#    if start_random:
#        rand_offset = 0.9 * table.width * random()
#        if side == "blue":
#            start_pos = vec(-1.38, 0.15, -(0.9 * table.width / 2) + rand_offset)
#        else:
#            start_pos = vec(1.38, 0.15, -(0.9 * table.width / 2) + rand_offset)
    if side == "blue":
        start_pos = vec(-1.38, 0.15, 0)
    else:
        start_pos = vec(1.38, 0.15, 0)
    ball = sphere(pos = start_pos,
                  radius = 0.02,
                  color = color.white)
    ball.radius = 0.02
    ball.mass = 0.0027
    ball.vel = vel
    return ball


# to show the objects
scene.range = 1.8
scene.forward = vec(0, -1, -1.5)    # look down at the table from an angle

table = make_table()
paddle_left = make_paddle("blue", pos = vec(-1.4, 0.15, 0), normal = vec(1, 0, 0))
paddle_right = make_paddle("red", pos = vec(1.4, 0.15, 0), normal = vec(-1, 0, 0))
ground = box(size = vec(20, 1, 20),
             pos = vec(0, -1, 0),
             color = .4*vec(1, 1, 1))
ball = make_ball(vel = vec(0, 0, 0), True, 0, table)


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
    paddle_left.pos = paddle_left.pos + paddle_left.vel * dt   # update the paddle's position

    # Apply gravity while airborne
    ball.vel.y -= GRAVITY * dt

    # +++ End of PHYSICS UPDATES -- be sure new objects are updated appropriately!
    if ball.pos.y > 0:
        ball.vel.y -= GRAVITY * dt
    else:
        bounce(ball, 0.75)
    # +++ Start of COLLISIONS -- check for collisions & do the "right" thing
    
    on_table_x = (table.left_x - ball.radius) <= ball.pos.x <= (table.right_x + ball.radius)
    on_table_z = (table.back_z - ball.radius) <= ball.pos.z <= (table.front_z + ball.radius)
    table_surface_y = table.top_y + ball.radius

    # Table surface collision (linear plane at y = table.top_y)
    if on_table_x and on_table_z and ball.pos.y <= table_surface_y and ball.vel.y < 0:
        ball.pos.y = table_surface_y
        bounce(ball, table.bounciness)

    # Net collision
    within_net_z = abs(ball.pos.z) <= (net.half_width + ball.radius)
    below_net_top = ball.pos.y <= (net.top_y + ball.radius) and ball.pos.y >= table.top_y
    if within_net_z and below_net_top and abs(ball.pos.x - net.x) <= (net.half_thickness + ball.radius):
        if ball.pos.x >= net.x:
            ball.pos.x = net.x + net.half_thickness + ball.radius
        else:
            ball.pos.x = net.x - net.half_thickness - ball.radius
        ball.vel.x *= -0.6

    # Paddle collisions
    paddle_bounce(ball, paddle_left)
    paddle_bounce(ball, paddle_right)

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
        paddle_left.vel = paddle_left.vel + vec(0, 0, -amount)
    elif key == 'left' or key in 'aAjJ':
        paddle_left.vel = paddle_left.vel + vec(-amount, 0, 0)
    elif key == 'down' or key in 'sSkK':
        paddle_left.vel = paddle_left.vel + vec(0, 0, amount)
    elif key == 'right' or key in "dDlL":
        paddle_left.vel = paddle_left.vel + vec(amount, 0, 0)
    elif key in ' rR':
        paddle_left.vel = vec(0, 0, 0)
        paddle_left.pos = vec(-1.4, 0.15, 0)
        ball.vel = vec(1.2, 0.4, 0.1)
        ball.pos = vec(-1.2, 0.25, 0)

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
       returns an int from low to hi _inclusive_ (so, it's not 100% Pythonic)Web VPython 3.2
    """
    # for Trinket glowscript, you need the line    GlowScript 3.2 VPython
    if hi < low:
        low, hi = hi, low
    LEN = int(hi) - int(low) + 1.
    randvalue = LEN*random() + int(low)
    return int(randvalue)

def randcolor():
    """Returns a vector of (r, g, b) random from 0.0 to 1.0."""
    r = random()
    g = random()
    b = random()
    return vec(r, g, b)

def paddle_bounce(ball, paddle, bounciness = None):
    """Paddle collision using momentum transfer and bounciness."""
    if bounciness is None:
        bounciness = paddle.bounciness

    half_x = max(paddle.size.x / 2.0, 0.02)
    half_y = paddle.size.y / 2.0
    half_z = paddle.size.z / 2.0

    hit_x = abs(ball.pos.x - paddle.pos.x) <= (half_x + ball.radius)
    hit_y = abs(ball.pos.y - paddle.pos.y) <= (half_y + ball.radius)
    hit_z = abs(ball.pos.z - paddle.pos.z) <= (half_z + ball.radius)

    if hit_x and hit_y and hit_z:
        # Push ball outside the paddle face along the paddle's normal direction
        sign = 1.0 if (ball.pos.x - paddle.pos.x) >= 0 else -1.0
        ball.pos.x = paddle.pos.x + sign * (half_x + ball.radius)
        ball.vel = (paddle.vel * paddle.mass + ball.vel * ball.mass + paddle.mass * bounciness * (paddle.vel - ball.vel)) / (paddle.mass + ball.mass)

def bounce(ball, bounciness = 0.88):
    """Vertical bounce helper using a bounciness coefficient."""
    if abs(ball.vel.y) > 0.1:
        ball.vel.y *= (-bounciness)
    else:
        ball.vel.y = 0

"""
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

# combined paddle_weight and paddle_color, added spin transfer and bounciness

paddle_specs = {
    # grams, bounciness, and spin transfer multiplier
    "blue":   {"weight": 150, "bounciness": 0.90, "spin_factor": 1.15, "color": color.blue},
    "red":    {"weight": 175, "bounciness": 0.85, "spin_factor": 1.00, "color": color.red},
    "orange": {"weight": 200, "bounciness": 0.80, "spin_factor": 0.85, "color": color.orange},
}


def make_table(length = 2.74, width = 1.525, thickness = 0.03, table_color = vec(0.0, 0.4, 0.2), bounciness = 0.88):
    """Creates a ping pong table with its playing surface at y = 0.
       Returns a box object with boundary and bounce.
    """
    top_y = 0.0
    table = box(pos = vec(0, top_y - thickness / 2.0, 0),
                size = vec(length, thickness, width),
                color = table_color)
    # Center dividing line along the length of the table
    box(pos = vec(0, top_y + 0.0005, 0),
        size = vec(length, 0.001, 0.005),
        color = color.white)
    table.length = length
    table.width = width
    table.top_y = top_y
    table.left_x = -length / 2.0
    table.right_x = length / 2.0
    table.back_z = -width / 2.0
    table.front_z = width / 2.0
    table.bounciness = bounciness
    return table

def make_net(table, net_height = 0.1525, overhang = 0.15, net_color = color.white, opacity = 0.75):
    """Creates a net across the middle (x = 0) of the given table. Returns a box object.
    """
    full_width = table.width + overhang
    net = box(pos = vec(0, table.top_y + net_height / 2.0, 0),
              size = vec(0.02, net_height, full_width),
              color = net_color,
              opacity = opacity)
    net.height = net_height
    net.top_y = table.top_y + net_height
    net.x = 0.0
    net.half_thickness = 0.01
    net.half_width = full_width / 2.0
    return net

def make_paddle(color_name = "blue", pos = vec(0, 0.15, 0), normal = vec(1, 0, 0)):
    """makes a paddle and returns it
       color_name is "blue", "red", or "orange" (heavier = more mass).
    """
    spec = paddle_specs.get(color_name, paddle_specs["blue"])
    paddle = box(pos = pos,
                 size = vec(0.02, 0.15, 0.15),
                 color = spec["color"])
    paddle.color_name = color_name
    paddle.weight = spec["weight"]
    paddle.mass = paddle.weight / 1000.0
    paddle.bounciness = spec["bounciness"]
    paddle.spin_factor = spec["spin_factor"]
    paddle.vel = vec(0, 0, 0)
    paddle.normal = norm(normal)     # Direction the paddle face points
    return paddle

#def make_ball(start_random = False, vertical_velocity = 10, table, side = "blue"):
#    if start_random:
#        rand_pos =
#        if side == "blue":
#            start_pos = vec(-1.38, 0.15, 0)
#        else:
#            start_pos = vec(1.38, 0.15, 0)
#
#    ball = sphere(size = .04 * vec(1, 1, 1),
#                          pos = start_pos,
#                          color = color.orange)

def make_ball(vel = vec(1.3, 0.2, 0.25), vertical_velocity = 10, side = "blue"):
    """makes a ping pong ball with velocity, mass, and velocity fields"""
#    if start_random:
#        rand_offset = 0.9 * table.width * random()
#        if side == "blue":
#            start_pos = vec(-1.38, 0.15, -(0.9 * table.width / 2) + rand_offset)
#        else:
#            start_pos = vec(1.38, 0.15, -(0.9 * table.width / 2) + rand_offset)
    if side == "blue":
        start_pos = vec(-1.38, 0.15, 0)
    else:
        start_pos = vec(1.38, 0.15, 0)
    ball = sphere(pos = start_pos,
                  radius = 0.02,
                  color = color.white)
    ball.radius = 0.02
    ball.mass = 0.0027
    ball.vel = vel
    return ball


# to show the objects
scene.range = 1.8
scene.forward = vec(0, -1, -1.5)    # look down at the table from an angle

table = make_table()
paddle_left = make_paddle("blue", pos = vec(-1.4, 0.15, 0), normal = vec(1, 0, 0))
paddle_right = make_paddle("red", pos = vec(1.4, 0.15, 0), normal = vec(-1, 0, 0))
ground = box(size = vec(20, 1, 20),
             pos = vec(0, -1, 0),
             color = .4*vec(1, 1, 1))
ball = make_ball(vel = vec(0, 0, 0), True, 0, table)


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
    # start simple dude
#    paddle_space = [paddle_pos - dot(paddle.size, paddle.normal) / 2, paddle_pos + dot(paddle.size, paddle.normal)]
#    if mag(ball.pos - paddle.pos) < ball.radius:
#        ball.vel = (paddle.vel * paddle.mass + ball.vel * ball.mas + paddle.mass * res_coef * (paddle.vel - ball.vel)) / (paddle.mass + ball.mass)
    if paddle.pos - paddle.width - ball.radius <= ball.pos.x <= paddle.pos + paddle.width + ball.radius and paddle.pos - paddle.height - ball.radius <=

def bounce(ball, res_coef = 1):
    if abs(ball.vel.y) > .1:
        ball.vel.y *= (-res_coef)
    else:
        ball.vel.y = 0
