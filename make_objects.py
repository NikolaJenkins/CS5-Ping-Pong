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
    

# to show the objects
scene.range = 1.8
scene.forward = vec(0, -1, -1.5)    # look down at the table from an angle

table = make_table()
paddle_left = make_paddle("blue", pos = vec(-1.4, 0.15, 0), normal = vec(1, 0, 0))
paddle_right = make_paddle("red", pos = vec(1.4, 0.15, 0), normal = vec(-1, 0, 0))
