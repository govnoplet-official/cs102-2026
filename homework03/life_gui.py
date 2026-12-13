"""Графический интерфейс игры «Жизнь» на pygame."""

import pygame
from life import GameOfLife
from pygame.locals import K_ESCAPE, K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT, K_q
from ui import UI


class GUI(UI):
    """Окно игры, пауза и редактирование клеток мышью."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовать состояние клеток"""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = pygame.Color("green") if self.life.curr_generation[row][col] else pygame.Color("white")
                pygame.draw.rect(
                    self.screen,
                    color,
                    pygame.Rect(
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def toggle_cell(self, position: pygame.typing.Point) -> None:
        """Переключить состояние клетки под курсором."""
        x, y = int(position[0]), int(position[1])
        row, col = y // self.cell_size, x // self.cell_size
        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            self.life.curr_generation[row][col] ^= 1

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key in (K_ESCAPE, K_q):
                        running = False
                    elif event.key == K_SPACE:
                        self.paused = not self.paused
                elif event.type == MOUSEBUTTONDOWN and self.paused:
                    self.toggle_cell(event.pos)

            if not self.paused:
                self.life.step()
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    self.paused = True

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((48, 64), max_generations=500)
    gui = GUI(game)
    gui.run()
