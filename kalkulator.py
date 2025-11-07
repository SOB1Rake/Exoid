# import tkinter as tk
# import random

# class SnakeGame:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("🐍 Snake Game - Tkinter")
#         self.root.resizable(False, False)

#         self.WIDTH = 400
#         self.HEIGHT = 400
#         self.SIZE = 20
#         self.speed = 150  # ms

#         self.direction = "Right"
#         self.running = True

#         self.canvas = tk.Canvas(root, width=self.WIDTH, height=self.HEIGHT, bg="black")
#         self.canvas.pack()

#         # Boshlang‘ich holat
#         self.snake = [(100, 100), (80, 100), (60, 100)]
#         self.food = self.place_food()

#         # Ilk chizish
#         self.draw_snake()
#         self.draw_food()

#         # Tugmalar
#         self.root.bind("<KeyPress>", self.change_direction)

#         self.move_snake()

#     def draw_snake(self):
#         self.canvas.delete("snake")
#         for x, y in self.snake:
#             self.canvas.create_rectangle(x, y, x+self.SIZE, y+self.SIZE, fill="lime", tag="snake")

#     def draw_food(self):
#         self.canvas.delete("food")
#         x, y = self.food
#         self.canvas.create_oval(x, y, x+self.SIZE, y+self.SIZE, fill="red", tag="food")

#     def place_food(self):
#         x = random.randrange(0, self.WIDTH, self.SIZE)
#         y = random.randrange(0, self.HEIGHT, self.SIZE)
#         while (x, y) in self.snake:
#             x = random.randrange(0, self.WIDTH, self.SIZE)
#             y = random.randrange(0, self.HEIGHT, self.SIZE)
#         return (x, y)

#     def change_direction(self, event):
#         if event.keysym in ["Up", "Down", "Left", "Right"]:
#             # qarama-qarshi yo‘lga qaytib ketishni taqiqlaymiz
#             opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
#             if opposites[event.keysym] != self.direction:
#                 self.direction = event.keysym

#     def move_snake(self):
#         if not self.running:
#             return

#         x, y = self.snake[0]
#         if self.direction == "Up":
#             y -= self.SIZE
#         elif self.direction == "Down":
#             y += self.SIZE
#         elif self.direction == "Left":
#             x -= self.SIZE
#         elif self.direction == "Right":
#             x += self.SIZE

#         new_head = (x, y)

#         # Tekshiruvlar
#         if (x < 0 or x >= self.WIDTH or y < 0 or y >= self.HEIGHT or new_head in self.snake):
#             self.game_over()
#             return

#         self.snake = [new_head] + self.snake

#         # Ovqat yeyish
#         if new_head == self.food:
#             self.food = self.place_food()
#             self.draw_food()
#         else:
#             self.snake.pop()

#         self.draw_snake()
#         self.root.after(self.speed, self.move_snake)

#     def game_over(self):
#         self.running = False
#         self.canvas.create_text(
#             self.WIDTH/2, self.HEIGHT/2,
#             text="GAME OVER", fill="white",
#             font=("Helvetica", 24, "bold")
#         )

# if __name__ == "__main__":
#     root = tk.Tk()
#     game = SnakeGame(root)
#     root.mainloop()
