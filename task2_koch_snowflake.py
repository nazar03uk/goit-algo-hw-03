import turtle


def koch(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch(t, order - 1, size / 3)
            t.left(angle)


def draw_snowflake(order, size=300):
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / 4)
    t.pendown()

    for _ in range(3):
        koch(t, order, size)
        t.right(120)

    turtle.done()


if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії (0-6): "))
    draw_snowflake(level)