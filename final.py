GlowScript 3.2 VPython
# for Trinket glowscript, you need the line


#
# game_starter.py
#
# Building an interaction with 3D graphics using Python
#   Documentation: http://www.glowscript.org/docs/VPythonDocs/index.html
#   Examples:      http://www.glowscript.org/#/user/GlowScriptDemos/folder/Examples/
#

scene.bind('keydown', keydown_fun)     # Function for key presses
scene.bind('keyup', keyup_fun)         # Function for key releases   #changed (new line)
scene.bind('mousemove', click_fun)         # Function for mouse clicks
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
    net.half_thickness = 0.01
    net.half_width = full_width / 2.0
    return net

def make_paddle(color_name = "blue", pos = vec(0, 0.15, 0), orientation = vec(1, 0, 0)):
    """makes a paddle and returns it
       color_name is "blue", "red", or "orange" (heavier = more mass).
       normal is orientation of paddle (x, z, y)
    """
    spec = paddle_specs[color_name]
    paddle = box(pos = pos,
                 length = 0.15,
                 width = 0.02,
                 height = 0.15,
                 axis= orientation,
                 color = spec["color"])
    paddle.color_name = color_name
    paddle.weight = spec["weight"]
    print(paddle.axis)
    paddle.mass = paddle.weight / 1000.0
    paddle.bounciness = spec["bounciness"]
    paddle.spin_factor = spec["spin_factor"]
    paddle.score = 0
    paddle.vel = vec(0, 0, 0)
#    paddle.rotate(paddle.axis, angle = pi/2)
    return paddle

#changed
def make_ball(vertical_velocity = 10, side = "blue"):
    """makes a ping pong ball with velocity, mass, and velocity fields"""
#    if start_random:
#        rand_offset = 0.9 * table.width * random()
#        if side == "blue":
#            start_pos = vec(-1.38, 0.15, -(0.9 * table.width / 2) + rand_offset)
#        else:
#            start_pos = vec(1.38, 0.15, -(0.9 * table.width / 2GF) + rand_offset)
#   in make_ball  (the start values already have "was" comments)
    if side == "blue":
        start_pos = vec(-1.4, 1.5, 0)       # was vec(-1.38, 0.15, 0)
        start_vel = vec(0, 0.5, 0)        # was vec(1, 0, 0)
    else:
        start_pos = vec(1.4, 1.5, 0)        # was vec(1.38, 0.15, 0)
        start_vel = vec(0.0, 0.5, 0)       # was vec(-1, 0, 0)
    ball = sphere(pos = start_pos,
                  radius = 0.02,
                  color = color.white)
    ball.hit_side = ""
    ball.radius = 0.02
    ball.mass = 0.0027
    ball.vel = start_vel
    ball.hit_table = 0
    return ball

def make_counter(player_points, ai_points):
    display = text(
        pos = vec(1.4, .5, -1),
        text = f"Player: {player_points}\nComputer: {ai_points}",
        billboard = True,
        height = 0.1
    )


# to show the objects
scene.range = 1.5
scene.forward = vec(1, -0.5, 0)    # look down at the table from an angle
scene.autoscale = False  # Avoids changing the view automatically

table = make_table()
paddle_left = make_paddle("blue", pos = vec(-1.4, 0.15, 0), orientation = vec(1, 0, 0))
#paddle_normal = get_normal(paddle_left)
#print("left paddle vertical:", paddle_left.up)
#print("left paddle axis:", paddle_left.axis)
#print("left paddle normal:", paddle_normal)
paddle_right = make_paddle("red", pos = vec(1.4, 0.15, 0), orientation = vec(-1, 0, 0))
paddle_left.rotate(axis = paddle_left.up, angle = -pi/2)
paddle_right.rotate(axis = paddle_right.up, angle = pi/2)
paddle_right.rotate(axis = paddle_right.up, angle = -pi/6)
#paddle_normal = get_normal(paddle_right)
#print("Test")
#test_matrix = [vec(0, 2, 0), vec(-2, 0, 0), vec(0, 0, 2)]
#print("test matrix:", test_matrix)
#test_inverse_matrix = inverse_matrix(test_matrix)
#print("inversed matrix:", test_inverse_matrix)
#test_vector = vec(5, 2, 0)
#transformed_vector = linear_transformation(test_matrix, test_vector)
#reversed_transformation = linear_transformation(inverse_matrix, transformed_vector)
#print("Original vector:", test_vector)
#print("transformed vector:", transformed_vector)
#print("reversed transformed vector:", reversed_transformation)
#print("right paddle vertical:", paddle_right.up)
#print("right paddle axis:", paddle_right.axis)
#print("right paddle normal:", paddle_normal)
ball = make_ball(side = "blue")
ground = box(size = vec(20, 1, 20),
             pos = vec(0, -1, 0),
             color = .4*vec(1, 1, 1))
net = make_net(table)
scene.title = f"Player: {paddle_left.score}\nComputer: {paddle_right.score}"
#display = make_counter(player_points = 0, ai_points = 0)


# +++ end of OBJECT_CREATION section


# +++ start of ANIMATION section

# Other constants
#
RATE = 200                # The number of times the while loop runs each second   #changed (was 30)
dt = 1.0/(1.0*RATE)      # The time step each time through the while loop
GRAVITY = 9.8
paddle_speed = 1.5                      # meters per second
paddle_rot_speed = .05                   # radians per second

user_bounce_count = 0
computer_bounce_count = 0


# This is the "event loop" or "animation loop"
# Each pass through the loop will animate one step in time, dt
#
while True:

    rate(RATE)                              # Maximum number of times per second
                                            # ..that the while loop runs
    # smooth paddle movement: check which keys are held down right now   #changed (new block)
    keys = keysdown()
    if 'w' in keys or 'W' in keys or 'i' in keys or 'I' in keys or 'up' in keys:
        paddle_left.rotate(axis = paddle_left.axis, paddle_rot_speed)
        print(f"Rotating, paddle axis: {paddle_left.axis}, paddle vertical: {paddle_left.up}")
    if 's' in keys or 'S' in keys or 'k' in keys or 'K' in keys or 'down' in keys:
        paddle_left.rotate(axis = paddle_left.axis, -paddle_rot_speed)
    if 'a' in keys or 'A' in keys or 'j' in keys or 'J' in keys or 'left' in keys:
        paddle_left.rotate(axis = paddle_left.up, paddle_rot_speed)
    if 'd' in keys or 'D' in keys or 'l' in keys or 'L' in keys or 'right' in keys:
        paddle_left.rotate(axis = paddle_left.up, -paddle_rot_speed)
    # +++ Start of PHYSICS UPDATES -- update all positions here, every time step

    ball.pos = ball.pos + ball.vel*dt       # Update the ball's position
    paddle_left.pos = paddle_left.pos + paddle_left.vel * dt   # update the paddle's position
#    paddle_right.pos = paddle_right.pos + paddle_right.vel * dt
    simple_ai(ball, paddle_right)

    if paddle_left.pos.x > -0.1:                #changed (keeps paddle on player side)
        paddle_left.pos.x = -0.1
    if paddle_left.pos.x < -1.8:
        paddle_left.pos.x = -1.8


    # Apply gravity while airborne
    ball.vel.y -= GRAVITY * dt

    # removed: second gravity/bounce block (it applied gravity twice and bounced anywhere low)   #changed
    """here it is:
    if ball.pos.y > table.pos.y + ball.radius:
        ball.vel.y -= GRAVITY * dt
    else:
        bounce(ball, 0.75)
    # +++ Start of COLLISIONS -- check for collisions & do the "right" thing"""

    on_table_x = (table.left_x - ball.radius) <= ball.pos.x <= (table.right_x + ball.radius)
    on_table_z = (table.back_z - ball.radius) <= ball.pos.z <= (table.front_z + ball.radius)
    table_surface_y = table.top_y + ball.radius

    # Table surface collision (linear plane at y = table.top_y)
    if on_table_x and on_table_z and ball.pos.y <= table_surface_y and ball.vel.y < 0:
        ball.pos.y = table_surface_y
        bounce(ball, table.bounciness)

#       # checks for double-bouncing
#        if ball.pos.x < 0:
#            user_bounce_count += 1
#            computer_bounce_count = 0
#            if user_bounce_count >= 2:
#                point_scored(ball, "computer")
#                sleep(1)
#
#        elif ball.pos.x > 0:
#            computer_bounce_count += 1
#            user_bounce_count = 0
#            if computer_bounce_count >= 2:
#                point_scored(ball, "user")
#                sleep(1)

    # Net collision
    within_net_z = abs(ball.pos.z) <= (net.half_width + ball.radius)
    below_net_top = ball.pos.y <= (net.top_y + ball.radius) and ball.pos.y >= table.top_y
    if within_net_z and below_net_top and abs(ball.pos.x - net.pos.x) <= (net.half_thickness + ball.radius):
        if ball.pos.x >= net.pos.x:
            ball.pos.x = net.pos.x + net.half_thickness + ball.radius
        else:
            ball.pos.x = net.pos.x - net.half_thickness - ball.radius
        ball.vel.x *= -0.6

    # Paddle collisions
    paddle_bounce(ball, paddle_left, 1)
    paddle_bounce(ball, paddle_right, 1)

    # +++ End of COLLISIONS

    # Rule restraints (vectors updated)
    if isoutofBounds(ball) == True and ball.pos.x > 0:
        ball.pos = vec(-1.2, 0.3, 0)        # was vec(-1.38, 0.15, 0)
        ball.vel = vec(2.0, 0.5, 0)         # was vec(1, 0, 0)
    elif isoutofBounds(ball) == True and ball.pos.x < 0:
        ball.pos = vec(1.2, 0.3, 0)         # was vec(1.38, 0.15, 0)
        ball.vel = vec(-2.0, 0.5, 0)        # was vec(-1, 0, 0)

# +++ Start of EVENT-HANDLING section--separate functions for
#                                keypresses and mouse clicks...

def keydown_fun(event):
    """This function is called each time a key is pressed."""
    # ball.color = randcolor()  # This turns out to be very distracting!
    key = event.key
    ri = randint(0, 10)
    print("key:", key, ri)      # Prints the key pressed--caps only...

    if key in ' rR':            # was elif; the movement branches now live in the while loop
        paddle_left.vel = vec(0, 0, 0)
        paddle_left.pos = vec(-1.4, 0.15, 0)
        ball.vel = vec(1.2, 0.4, 0.1)
        ball.pos = vec(-1.2, 0.25, 0)
'''def keydown_fun(event): #old keydown_fun()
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
        ball.pos = vec(-1.2, 0.25, 0)'''



#changed (new function)
def keyup_fun(event):
    """This function is called each time a key is released."""
    paddle_left.vel = vec(0, 0, 0)


def click_fun(event):
    """This function is called each time the mouse is held down."""
    print("event is", event.event, event.which)
    paddle_left.pos.y = clamp(0, 1, scene.mouse.pos.y)
    paddle_left.pos.z = clamp(-2, 2, scene.mouse.pos.z)
    print(f"mouse position: {scene.mouse.pos}")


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

#def paddle_bounce(ball, paddle, bounciness):
#    """Paddle collision using momentum transfer and bounciness."""
#    if bounciness is None:
#        bounciness = paddle.bounciness
#
#    half_x = max(paddle.size.x / 2.0, 0.02)
#    half_y = paddle.size.y / 2.0
#    half_z = paddle.size.z / 2.0
#
#    hit_x = abs(ball.pos.x - paddle.pos.x) <= (half_x + ball.radius)
#    hit_y = abs(ball.pos.y - paddle.pos.y) <= (half_y + ball.radius)
#    hit_z = abs(ball.pos.z - paddle.pos.z) <= (half_z + ball.radius)
#
#    if hit_x and hit_y and hit_z:
#        # Push ball outside the paddle face along the paddle's normal direction
#        sign = 1.0 if (ball.pos.x - paddle.pos.x) >= 0 else -1.0
#        ball.pos.x = paddle.pos.x + sign * (half_x + ball.radius)
#        ball.vel = (paddle.vel * paddle.mass + ball.vel * ball.mass + paddle.mass * bounciness * (paddle.vel - ball.vel)) / (paddle.mass + ball.mass)
#        if ball.hit_by == "blue" or ball.hit_by == None:
#            ball.hit_by = "red"
#        if ball.hit_by == "red":
#            ball.hit_by = "blue"

def paddle_bounce(ball, paddle, bounciness):
    """Paddle collision using momentum transfer and bounciness."""
    if bounciness is None:
        bounciness = paddle.bounciness

    paddle_normal = get_normal(paddle)
    paddle_vectors = [norm(paddle.up), norm(paddle_normal), norm(paddle.axis)]
    paddle_vectors_inverse = inverse_matrix(paddle_vectors)
    translated_ball_pos = ball.pos - paddle.pos
    transformed_ball_pos = linear_transformation(paddle_vectors, translated_ball_pos)

    half_x = max(paddle.size.x / 2.0, 0.02)
    half_y = paddle.size.y / 2.0
    half_z = paddle.size.z / 2.0

    hit_x = abs(transformed_ball_pos.x) <= (half_x + ball.radius)
    hit_y = abs(transformed_ball_pos.y) <= (half_y + ball.radius)
    hit_z = abs(transformed_ball_pos.z) <= (half_z + ball.radius)

    if hit_x and hit_y and hit_z:
        # Push ball outside the paddle face along the paddle's normal direction
        transformed_ball_vel = linear_transformation(paddle_vectors, ball.vel)
        transformed_paddle_vel = linear_transformation(paddle_vectors, paddle.vel)
#        sign = 1.0 if (ball.pos.x - paddle.pos.x) >= 0 else -1.0
#        ball.pos.x = paddle.pos.x + sign * (half_x + ball.radius)
#        transformed_ball_vel = (transformed_ball_vel * paddle.mass + transformed_ball_vel * ball.mass + paddle.mass * bounciness * (transformed_paddle_vel - transformed_ball_vel)) / (paddle.mass + ball.mass)
        transformed_ball_vel.y = -bounciness * transformed_ball_vel.y
        transformed_ball_vel_reversed = linear_transformation(paddle_vectors_inverse, transformed_ball_vel)
        ball.vel = transformed_ball_vel_reversed

        if ball.hit_by == "blue" or ball.hit_by == None:
            ball.hit_by = "red"
        if ball.hit_by == "red":
            ball.hit_by = "blue"

def simple_ai(ball, paddle):
    """tells opp paddle to go to ball location"""
    paddle.pos.y = ball.pos.y
    paddle.pos.z = ball.pos.z

def get_normal(paddle):
    """compute normal vector of paddle"""
    return rotate(paddle.axis, -pi/2, paddle.up)

def clamp(smallest, largest, value):
    """return value clamped to given range"""
    return min(largest, max(smallest, value))

def in_region(x_low, x_high, z_low, z_high, pos):
    """determine if ball is between x and z range"""
    return x_low <= pos.x < x_high and z_low <= pos.z < z_high

def linear_transformation(basis_vectors, input):
    """Compute transformed vector input with basis vectors"""
    return vec(dot(basis_vectors[0], input), dot(basis_vectors[1], input), dot(basis_vectors[2], input))

def inverse_matrix(matrix):
    """Compute inverse of matrix"""
    row_0 = vec(0, 0, 0)
    row_1 = vec(0, 0, 0)
    row_2 = vec(0, 0, 0)
    output = [row_0, row_1, row_2]
    adj_matrix = adjoint(matrix)
    det_matrix = determinant(matrix)
    for i in range(3):
        output[i] = adj_matrix[i] / det_matrix
    return output

def adjoint(matrix):
    """Compute adjoint of 3x3 matrix"""
    row_0 = vec(0, 0, 0)
    row_1 = vec(0, 0, 0)
    row_2 = vec(0, 0, 0)
    output = [row_0, row_1, row_2]
    for i in range(3):
        output[i].x = sub_determinant(matrix, i, "x")
        output[i].y = sub_determinant(matrix, i, "y")
        output[i].z = sub_determinant(matrix, i, "z")
    return output

def determinant(matrix):
    """Compute determinant of 3x3 matrix"""
    return matrix[0].x * sub_determinant(matrix, 0, "x") - matrix[0].y * sub_determinant(matrix, 0, "y") + matrix[0].z * sub_determinant(matrix, 0, "z")

def sub_determinant(matrix, i, j):
    """Compute sub determinant of 3x3 matrix at index (i, j)
       i should be either 0, 1 or 2, and j should be either x, y, or z"""
    rows = [0, 1, 2]
    target_rows = [x for x in rows if x != i]
    if j == "x":
        return matrix[target_rows[0]].y * matrix[target_rows[1]].z - matrix[target_rows[0]].z * matrix[target_rows[1]].y
    elif j == "y":
        return matrix[target_rows[0]].x * matrix[target_rows[1]].z - matrix[target_rows[0]].z * matrix[target_rows[1]].x
    elif j == "z":
        return matrix[target_rows[0]].x * matrix[target_rows[1]].y - matrix[target_rows[0]].y * matrix[target_rows[1]].x

def isoutofBounds(ball):
    """Checks if the ball is out of the bounds of the table"""
    if abs(ball.pos.y - table.pos.y) > 0:
        return False
    else:
        return True

def bounce(ball, bounciness = 0.88):
    """Vertical bounce helper using a bounciness coefficient."""
    if abs(ball.vel.y) > 0.1:
        ball.vel.y *= (-bounciness)
        if in_region(table.left_x, 0, -table.width / 2, table.width / 2, ball.pos):
            ball.hit_side = "left"
        elif in_region(0, table.right_x, -table.width / 2, table.width / 2, ball.pos):
            ball.hit_side = "right"
    else:
        ball.vel.y = 0

#def paddle_bounce(ball, paddle, res_coef):
#   """Paddle collisions!
#      Ball must have a .vel field and a .pos field.
#      Paddle must have a .vel field, a .pos field, and a .angle field
#   """
#   # start simple dude
##    paddle_space = [paddle_pos - dot(paddle.size, paddle.normal) / 2, paddle_pos + dot(paddle.size, paddle.normal)]
##    if mag(ball.pos - paddle.pos) < ball.radius:
##        ball.vel = (paddle.vel * paddle.mass + ball.vel * ball.mas + paddle.mass * res_coef * (paddle.vel - ball.vel)) / (paddle.mass + ball.mass)
#   if paddle.pos.z - paddle.width - ball.radius <= ball.pos.z <= paddle.pos.z + paddle.width + ball.radius and paddle.pos.y - paddle.height - ball.radius <= ball.pos.y <= paddle.pos.y + paddle.height + ball.radius and abs(paddle.pos.x - ball.pos.x) <= ball.radius:
#       ball.vel.x *= -res_coef

def isoutofBounds(ball):
    """Checks if the ball is out of the bounds of the table"""
    return ball.pos.y < -0.3        # was: abs(ball.pos.y - table.pos.y) > 0 (always False)

def point_scored(ball, scorer):
    """Adds 1 point to scorer and resets the ball and paddles"""
    if scorer == "user":
        paddle_left.score = paddle_left.score + 1
        scene.title = f"Player: {paddle_left.score}\nComputer: {paddle_right.score}"
        ball.pos = vec(-1.4, 0.3, 0)
        ball.vel = vec(0, 5, 0)
    elif scorer == "computer":
        paddle_right.score = paddle_right.score + 1
        scene.title = f"Player: {paddle_left.score}\nComputer: {paddle_right.score}"
        ball.pos = vec(1.4, 0.3, 0)
        ball.vel = vec(0, 5, 0)

    user_bounce_count = 0   #resets bounce count to zero
    computer_bounce_count = 0

    paddle_left.pos = vec(-1.4, 0.15, 0)    #resets paddle positions
    paddle_right.pos = vec(1.4, 0.15, 0)
