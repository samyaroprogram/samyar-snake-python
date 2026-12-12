"""Terminal Snake with persistent high score; standard library only."""
import json
import os
import random
import sys

WIDTH, HEIGHT = 24, 12
SCORE_FILE = os.path.join(os.path.dirname(__file__), "highscore.json")


def load_high_score(path=SCORE_FILE):
    try:
        with open(path, encoding="utf-8") as f:
            value = json.load(f).get("high_score", 0)
            return max(0, int(value))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return 0


def save_high_score(score, path=SCORE_FILE):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    temporary = path + ".tmp"
    with open(temporary, "w", encoding="utf-8") as f:
        json.dump({"high_score": max(0, int(score))}, f)
    os.replace(temporary, path)


def step(snake, direction, food, width=WIDTH, height=HEIGHT):
    """Return (new_snake, ate_food, alive); snake is head-first."""
    dx, dy = direction
    head = (snake[0][0] + dx, snake[0][1] + dy)
    eating = head == food
    body = snake if eating else snake[:-1]
    alive = (0 <= head[0] < width and 0 <= head[1] < height and head not in body)
    return ([head] + body if alive else snake[:]), eating, alive


def place_food(snake, width=WIDTH, height=HEIGHT, rng=random):
    free = [(x, y) for y in range(height) for x in range(width) if (x, y) not in snake]
    return rng.choice(free) if free else None


def main():
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        print("Run this game in an interactive terminal.")
        return
    import msvcrt
    snake, direction = [(WIDTH // 2, HEIGHT // 2)], (1, 0)
    food, score, high = place_food(snake), 0, load_high_score()
    print("SNAKE | W A S D to move | Q to quit")
    while True:
        import time
        time.sleep(0.12)
        if msvcrt.kbhit():
            key = msvcrt.getwch().lower()
            directions = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
            candidate = directions.get(key)
            if key == "q":
                break
            if candidate and candidate != (-direction[0], -direction[1]):
                direction = candidate
        snake, ate, alive = step(snake, direction, food)
        if not alive:
            break
        if ate:
            score += 10
            food = place_food(snake)
            if food is None:
                break
        os.system("cls")
        print("SNAKE | W A S D to move | Q to quit")
        print("Score: {}   Best: {}".format(score, max(high, score)))
        for y in range(HEIGHT):
            print("".join("@" if (x, y) == snake[0] else "o" if (x, y) in snake else "*" if (x, y) == food else " " for x in range(WIDTH)))
    high = max(high, score)
    save_high_score(high)
    print("Game over. Score: {} | High score: {}".format(score, high))


if __name__ == "__main__":
    main()
