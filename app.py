import random
import turtle

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20
DELAY = 0.1


class SnakeGame:
    def __init__(self) -> None:
        self.screen = turtle.Screen()
        self.screen.title("Snake Game")
        self.screen.bgcolor("#111827")
        self.screen.setup(width=WIDTH, height=HEIGHT)
        self.screen.tracer(0)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.penup()
        self.pen.color("#F9FAFB")

        self.food = turtle.Turtle()
        self.food.shape("circle")
        self.food.color("#EF4444")
        self.food.penup()
        self.food.speed(0)

        self.segments: list[turtle.Turtle] = []
        self.score = 0
        self.high_score = 0
        self.direction = "stop"
        self.game_over = False

        self.bind_controls()
        self.reset_game()

    def bind_controls(self) -> None:
        self.screen.listen()
        self.screen.onkeypress(self.go_up, "Up")
        self.screen.onkeypress(self.go_up, "w")
        self.screen.onkeypress(self.go_down, "Down")
        self.screen.onkeypress(self.go_down, "s")
        self.screen.onkeypress(self.go_left, "Left")
        self.screen.onkeypress(self.go_left, "a")
        self.screen.onkeypress(self.go_right, "Right")
        self.screen.onkeypress(self.go_right, "d")
        self.screen.onkeypress(self.restart, "r")

    def go_up(self) -> None:
        if self.direction != "down":
            self.direction = "up"

    def go_down(self) -> None:
        if self.direction != "up":
            self.direction = "down"

    def go_left(self) -> None:
        if self.direction != "right":
            self.direction = "left"

    def go_right(self) -> None:
        if self.direction != "left":
            self.direction = "right"

    def create_segment(self, x: float, y: float, is_head: bool = False) -> turtle.Turtle:
        seg = turtle.Turtle()
        seg.shape("square")
        seg.color("#10B981" if is_head else "#34D399")
        seg.penup()
        seg.goto(x, y)
        return seg

    def spawn_food(self) -> None:
        max_x = (WIDTH // 2) - CELL_SIZE
        max_y = (HEIGHT // 2) - CELL_SIZE
        occupied = {(round(s.xcor()), round(s.ycor())) for s in self.segments}

        while True:
            x = random.randrange(-max_x, max_x + 1, CELL_SIZE)
            y = random.randrange(-max_y, max_y + 1, CELL_SIZE)
            if (x, y) not in occupied:
                self.food.goto(x, y)
                return

    def reset_game(self) -> None:
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()

        head = self.create_segment(0, 0, is_head=True)
        self.segments.append(head)

        self.score = 0
        self.direction = "stop"
        self.game_over = False
        self.spawn_food()
        self.draw_hud()

    def restart(self) -> None:
        if self.game_over:
            self.reset_game()

    def draw_hud(self) -> None:
        self.pen.clear()
        self.pen.goto(0, HEIGHT // 2 - 40)
        self.pen.write(
            f"Score: {self.score}   High Score: {self.high_score}",
            align="center",
            font=("Arial", 16, "bold"),
        )

        if self.game_over:
            self.pen.goto(0, 20)
            self.pen.write(
                "GAME OVER",
                align="center",
                font=("Arial", 28, "bold"),
            )
            self.pen.goto(0, -20)
            self.pen.write(
                "Press 'R' to play again",
                align="center",
                font=("Arial", 14, "normal"),
            )

    def move(self) -> None:
        if self.direction == "stop" or self.game_over:
            return

        # Move body segments from tail to head
        for idx in range(len(self.segments) - 1, 0, -1):
            prev_x = self.segments[idx - 1].xcor()
            prev_y = self.segments[idx - 1].ycor()
            self.segments[idx].goto(prev_x, prev_y)

        head = self.segments[0]
        x, y = head.xcor(), head.ycor()

        if self.direction == "up":
            head.sety(y + CELL_SIZE)
        elif self.direction == "down":
            head.sety(y - CELL_SIZE)
        elif self.direction == "left":
            head.setx(x - CELL_SIZE)
        elif self.direction == "right":
            head.setx(x + CELL_SIZE)

    def check_collisions(self) -> None:
        if self.direction == "stop" or self.game_over:
            return

        head = self.segments[0]
        hx, hy = head.xcor(), head.ycor()
        bound_x = (WIDTH // 2) - (CELL_SIZE // 2)
        bound_y = (HEIGHT // 2) - (CELL_SIZE // 2)

        # Wall collision
        if abs(hx) > bound_x or abs(hy) > bound_y:
            self.game_over = True
            self.draw_hud()
            return

        # Self collision
        for seg in self.segments[1:]:
            if seg.distance(head) < CELL_SIZE * 0.5:
                self.game_over = True
                self.draw_hud()
                return

        # Food collision
        if head.distance(self.food) < CELL_SIZE * 0.5:
            tail = self.segments[-1]
            self.segments.append(self.create_segment(tail.xcor(), tail.ycor()))
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
            self.spawn_food()
            self.draw_hud()

    def run(self) -> None:
        while True:
            self.move()
            self.check_collisions()
            self.screen.update()
            turtle.time.sleep(DELAY)


if __name__ == "__main__":
    SnakeGame().run()