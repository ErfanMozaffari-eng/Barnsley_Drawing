import turtle
import random
screen = turtle.Screen()
screen.title("Fern Fractal")
screen.setup(width=1200, height=1200)
screen.bgcolor("white")
screen.tracer(0)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.penup()
probabilities = [0.02, 0.15, 0.13, 0.70]
coeffs_a = [0.00, -0.14,  0.17,  0.78]
coeffs_b = [0.00,  0.26, -0.21,  0.03]
coeffs_c = [0.00,  0.25,  0.22, -0.03]
coeffs_d = [0.27, -0.22,  0.18,  0.74]
coeffs_e = [0.50,  0.57,  0.41,  0.11]
coeffs_f = [0.00, -0.04,  0.09,  0.27]
x, y = 0.0, 0.0
num_points = 80000
scale = 200 
for _ in range(num_points):
    r = random.random()
    cumulative_prob = 0
    index = 0
    for i, p in enumerate(probabilities):
        cumulative_prob += p
        if r < cumulative_prob:
            index = i
            break
    new_x = coeffs_a[index] * x + coeffs_b[index] * y + coeffs_e[index]
    new_y = coeffs_c[index] * x + coeffs_d[index] * y + coeffs_f[index]
    x, y = new_x, new_y
    screen_x = x * scale
    screen_y = y * scale - 350
    t.goto(screen_x, screen_y)
    t.dot(3, "green") 
screen.update()
screen.exitonclick()