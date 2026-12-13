"""Консольный интерфейс игры «Жизнь» на модуле curses."""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """Вывод поля в терминал и управление с клавиатуры."""

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        try:
            screen.border()
        except curses.error:
            pass

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()
        # Поле может быть больше терминала — рисуем только то, что помещается
        rows = min(self.life.rows, height - 2)
        cols = min(self.life.cols, width - 2)
        for row in range(rows):
            for col in range(cols):
                char = "o" if self.life.curr_generation[row][col] else " "
                try:
                    screen.addch(row + 1, col + 1, char)
                except curses.error:
                    return

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.curs_set(0)
        except curses.error:
            pass
        screen.keypad(True)
        screen.timeout(100)

        try:
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                key = screen.getch()
                # Выход по 'q' или Esc
                if key in (ord("q"), 27):
                    break
                # Пробел ставит игру на паузу
                if key == ord(" "):
                    continue

                self.life.step()
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break
        finally:
            curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((24, 80), max_generations=50)
    console = Console(game)
    console.run()
