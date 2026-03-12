#!./.venv/bin/python3.13
from initgame import init_game
from menu import menu
from startgame import start_game


def main():
    screen, clock = init_game()

    game_over = False
    score = 0
    while True:
        menu(screen, clock, game_over, score)
        score = start_game(screen, clock)
        game_over = True


if __name__ == "__main__":
    main()
