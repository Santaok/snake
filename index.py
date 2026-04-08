import os
import time
import random
import msvcrt  


FIELD_CELL = '⬛'
SNAKE_CELL = '🟩'  
FOOD_CELL  = '🍎'  

FIELD_SIZE = 10  

UP    = 'w'
DOWN  = 's'
LEFT  = 'a'
RIGHT = 'd'

DIRECTIONS = {
    UP:    (-1, 0),
    DOWN:  (1, 0),
    LEFT:  (0, -1),
    RIGHT: (0, 1)
}

OPPOSITE = {
    UP: DOWN,
    DOWN: UP,
    LEFT: RIGHT,
    RIGHT: LEFT
}

def clear_screen():
    """Очистка консоли"""
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_field(size):
    """Создает пустое поле"""
    return [[FIELD_CELL for _ in range(size)] for _ in range(size)]

def spawn_food(snake_body, size):
    """Создает еду в случайной свободной клетке"""
    while True:
        pos = (random.randint(0, size-1), random.randint(0, size-1))
        if pos not in snake_body:
            return pos

def draw_field(field, snake, food):
    """Отрисовка поля с учетом змейки и еды"""
    display = [row[:] for row in field]
    
    for i, (r, c) in enumerate(snake):
        display[r][c] = SNAKE_CELL
    
    fr, fc = food
    display[fr][fc] = FOOD_CELL
    
    for row in display:
        print(' '.join(row))

def get_key_press():
    """Неблокирующее чтение клавиши (Windows)"""
    if msvcrt.kbhit():
        return msvcrt.getch().decode('utf-8', errors='ignore').lower()
    return None

def main():
    print("Выберите размер поля: 10, 15 или 20")
    try:
        size = int(input("Размер: "))
        if size not in [10, 15, 20]:
            size = 10
    except:
        size = 10

    field = generate_field(size)
    
    head = (size // 2, size // 2)
    snake = [head] 
    direction = RIGHT 
    food = spawn_food(snake, size)
    score = 0
    game_over = False
    

    move_delay = 0.3
    last_move = time.time()
    
    while not game_over:
        key = get_key_press()
        if key:
            if key in DIRECTIONS and DIRECTIONS[key] != OPPOSITE.get(direction):
                direction = key
            elif key == 'q':
                game_over = True
                break
        
        current_time = time.time()
        if current_time - last_move > move_delay:
            dr, dc = DIRECTIONS[direction]
            new_head = (snake[-1][0] + dr, snake[-1][1] + dc)
            
            if not (0 <= new_head[0] < size and 0 <= new_head[1] < size):
                print(f"Игра окончена! Счет: {score}")
                break
                
            if new_head in snake:
                print(f"Игра окончена! Счет: {score}")
                break
            
            snake.append(new_head)
            
            if new_head == food:
                score += 1
                food = spawn_food(snake, size)
            else:
                snake.pop(0)
            
            last_move = current_time
            
            clear_screen()
            draw_field(field, snake, food)
            print(f"Счет: {score} | Управление: WASD | Q - выход")
        time.sleep(0.01)
    
    if not game_over:
        input("Нажмите Enter для выхода...")

if __name__ == '__main__':
    main()