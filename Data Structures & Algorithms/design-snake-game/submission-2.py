class SnakeGame:

    def __init__(self, width: int, height: int, food: List[List[int]]):
        self.ROWS = height
        self.COLS = width
        self.food_idx = 0
        self.snake = deque()
        self.snake.append((0,0))
        self.tail = (0,0)
        self.food = food
        self.visited = set([(0,0)])
        

    def move_helper(self, row, col, direction):
        if direction == "U":
            return row - 1, col
        if direction == "D":
            return row + 1, col
        if direction == "L":
            return row, col - 1
        if direction == "R":
            return row, col + 1

    def move(self, direction: str) -> int:
        row, col = self.snake[0]
        new_row, new_col = self.move_helper(row, col, direction)
        if not (0 <= new_row < self.ROWS and 0 <= new_col < self.COLS):
            return -1
        if (new_row, new_col) in self.visited and (new_row, new_col) != self.tail:
            return -1
        if self.food_idx < len(self.food):
            if  self.food[self.food_idx][0] == new_row and self.food[self.food_idx][1] == new_col:
                self.visited.add((row, col))
                self.food_idx += 1
            else:
                row, col = self.snake.pop()
                self.visited.remove((row, col))
        else:
            row, col = self.snake.pop()
            self.visited.remove((row, col))
        self.visited.add((new_row, new_col))
        self.snake.appendleft((new_row, new_col))
        print(self.snake)
        return len(self.snake) - 1



        


# Your SnakeGame object will be instantiated and called as such:
# obj = SnakeGame(width, height, food)
# param_1 = obj.move(direction)
