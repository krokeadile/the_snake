"""
Docstring for import.

Ну модули импортируем
"""
from random import randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject:
    """
    Это базовый класс, от которого наследуются другие игровые объекты.

    Он содержит общие атрибуты игровых объектов — например,
    эти атрибуты описывают позицию и цвет объекта.
    """

    def __init__(self):
        """
        Docstring для __init__.

        position - объекта
        body_color - цвет объекта
        """
        self.position = (320, 240)
        self.body_color = (0, 0, 0)

    def draw(self):
        """
        Docstring для draw.

        Будет пееопределён в кллассах - наследниках
        """
        pass


class Apple(GameObject):
    """
    Docstring для Apple.

    Класс, унаследованный от GameObject, описывающий яблоко и действия с ним.
    Яблоко должно отображаться в случайных клетках игрового поля.
    """

    def __init__(self):
        """
        Docstring для __init__.

        Переопределим позицию и цвет объекта.
        """
        self.body_color = (255, 0, 0)
        self.position = (randint(0, 31) * 20, randint(0, 23) * 20)
        while (self.position == (320, 240)):
            self.position = (randint(0, 31) * 20, randint(0, 23) * 20)

    def randomize_position(self):
        """
        Docstring для randomize_position.

        Генерация новых координат для яблока.
        """
        self.position = (randint(0, 31) * 20, randint(0, 23) * 20)

    def draw(self):
        """
        Docstring для draw.

        Отрисовка яблока.
        """
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """
    Docstring для Snake.

    Класс для змеюки.
    """

    def __init__(self):
        """
        Docstring для __init__.

        Ну тут переопределяем атрибуты и новые добавляем.
        """
        self.position = 1
        self.length = 1
        self.positions = [(GRID_WIDTH * 20 / 2, GRID_HEIGHT * 20 / 2)]
        self.direction = RIGHT
        self.next_direction = None
        self.body_color = SNAKE_COLOR

    def update_direction(self):
        """
        Docstring для update_direction.

        Для обновления направления.
        """
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def get_head_position(self):
        """
        Docstring для get_head_position.

        Возвращаем голову змеюки
        """
        return self.positions[0]

    def move(self):
        """
        Docstring для move.

        Ну тут голову двигаем очевидно.
        """
        pos_x = self.get_head_position()[0] + GRID_SIZE * self.direction[0]
        pos_y = self.get_head_position()[1] + GRID_SIZE * self.direction[1]
        self.positions.insert(0, (pos_x, pos_y))
        self.positions.pop()

    def draw(self):
        """
        Docstring для draw.

        Отрисовка змеюки
        """
        self.last = self.positions[-1]
        self.move()
        for position in self.positions[:-1]:
            rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        # Отрисовка головы змейки
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)

        # Затирание последнего сегмента
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def reset(self):
        """
        Docstring для reset.

        ох писать как лень стало, тут проверяем столкнулась ли змея с собой.
        """
        pos_x = self.get_head_position()[0] + self.direction[0] * 20
        pos_y = self.get_head_position()[1] + self.direction[1] * 20
        for i in range(1, self.length):
            if (pos_x, pos_y) == self.positions[i]:
                return True
        return False


# Функция обработки действий пользователя
def handle_keys(game_object):
    """
    Docstring для handle_keys.

    обработка нажатий кнопок.
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def eat_apple(apple_object, snake_object):
    """
    Docstring для eat_apple.

    если яблочко поглотилось, добавляем квадратик.
    """
    if snake_object.get_head_position() == apple_object.position:
        apple_object.randomize_position()
        while (apple_object.position in snake_object.positions):
            apple_object.randomize_position()
        snake_object.length += 1
        pos_x = snake_object.positions[-1][0] - 20 * snake_object.direction[0]
        pos_y = snake_object.positions[-1][1] - 20 * snake_object.direction[1]
        snake_object.positions.append((pos_x, pos_y))


def main():
    """
    Docstring для main.

    Основная логика игры
    """
    # Инициализация PyGame:
    pygame.init()
    # Тут нужно создать экземпляры классов.
    apple = Apple()
    snake = Snake()
    while True:
        clock.tick(SPEED)
        if snake.reset():
            for coor in snake.positions:
                rect = pygame.Rect(coor, (GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, rect)
            snake.positions = [(GRID_WIDTH * 20 / 2, GRID_HEIGHT * 20 / 2)]
            snake.direction = RIGHT
            snake.length = 1
        for i in range(snake.length):
            pos_x = snake.positions[i][0]
            pos_y = snake.positions[i][1]
            snake.positions[i] = (0 if pos_x > 620 else pos_x, pos_y)
            pos_x = snake.positions[i][0]
            snake.positions[i] = (640 if pos_x < 0 else pos_x, pos_y)
            pos_x = snake.positions[i][0]
            snake.positions[i] = (pos_x, 0 if pos_y > 460 else pos_y)
            pos_y = snake.positions[i][1]
            snake.positions[i] = (pos_x, 480 if pos_y < 0 else pos_y)
            pos_y = snake.positions[i][1]
        handle_keys(snake)
        snake.update_direction()
        eat_apple(apple, snake)
        snake.draw()
        apple.draw()
        pygame.display.update()
        # Тут опишите основную логику игры.


if __name__ == '__main__':
    main()
