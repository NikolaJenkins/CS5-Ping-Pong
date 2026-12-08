Web VPython 3.2
# object subteam starter
# made the table and paddles so far

paddle_weight = {          # grams
    "blue": 150,
    "red": 175,
    "orange": 200
}

paddle_color = {
    "blue": color.blue,
    "red": color.red,
    "orange": color.orange
}


def make_table():
    """makes table and returns it w/ playing surface at y = 0
    """
    table = box(pos = vec(0, -0.015, 0),
                size = vec(2.74, 0.03, 1.525),
                color = vec(0.0, 0.4, 0.2))
    table.length = 2.74
    table.width = 1.525
    table.top_y = 0.0
    return table

def make_net(table, net_height = 0.1525, overhang = 0.15, net_color = color.white, opacity = 0.75):
    """creates a net across the middle of the table (x=0) and returns it"""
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
    paddle = box(pos = pos, size = vec(0.02, 0.15, 0.15),
                 color = paddle_color[color_name])
    paddle.color_name = color_name
    paddle.weight = paddle_weight[color_name]
    paddle.mass = paddle.weight/1000.0
    paddle.vel = vec(0, 0, 0)
    paddle.normal = normal           # direction the paddle face points
    return paddle

def make_ball(pos = vec(-0.8, 0.35, 0), vel = vec(1.3, 0.2, 0.25)):
    """makes a ping pong ball with velocity, mass, and velocity fields"""
    ball = sphere(pos = pos,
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
