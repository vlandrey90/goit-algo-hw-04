import turtle


def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3

        koch_curve(t, length, level - 1)
        t.left(60)

        koch_curve(t, length, level - 1)
        t.right(120)

        koch_curve(t, length, level - 1)
        t.left(60)

        koch_curve(t, length, level - 1)


def draw_koch_snowflake(level):
    screen = turtle.Screen()
    screen.title("Koch Snowflake")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-200, 120)
    t.pendown()

    for _ in range(3):
        koch_curve(t, 400, level)
        t.right(120)

    screen.mainloop()


def main():
    try:
        level = int(input("Введіть рівень рекурсії: "))

        if level < 0:
            print("Рівень рекурсії не може бути від'ємним.")
            return

        draw_koch_snowflake(level)

    except ValueError:
        print("Потрібно ввести ціле число.")


if __name__ == "__main__":
    main()