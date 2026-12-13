"""Общий абстрактный каркас интерфейса игры «Жизнь»."""

import abc

from life import GameOfLife


class UI(abc.ABC):
    """Базовый класс интерфейса, работающего с объектом GameOfLife."""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        """Запустить интерфейс."""
