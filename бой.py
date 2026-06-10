import tkinter as tk
from tkinter import messagebox
import random
SIZE = 10
CELL = 30
class SeaBattle:
    def __init__(self, root):
        self.root = root
        self.root.title("Морской бой")
        self.player_field = []
        self.enemy_field = []
        self.player_shots = []
        self.enemy_shots = []
        for i in range(SIZE):
            self.player_field.append([0] * SIZE)
            self.enemy_field.append([0] * SIZE)
            self.player_shots.append([0] * SIZE)
            self.enemy_shots.append([0] * SIZE)
        self.is_hunting = False
        self.last_hit_r = -1
        self.last_hit_c = -1
        self.create_widgets()
        self.generate_ships(self.player_field)
        self.generate_ships(self.enemy_field)
        self.draw_all()
    def create_widgets(self):
        self.lbl_p = tk.Label(self.root, text="Игрок 1", font=("Arial", 14))
        self.lbl_p.grid(row=0, column=0)
        self.lbl_e = tk.Label(self.root, text="Игрок 2", font=("Arial", 14))
        self.lbl_e.grid(row=0, column=1)
        self.canvas_p = tk.Canvas(self.root, width=SIZE*CELL, height=SIZE*CELL, bg="lightcyan")
        self.canvas_p.grid(row=1, column=0, padx=10, pady=10)
        self.canvas_e = tk.Canvas(self.root, width=SIZE*CELL, height=SIZE*CELL, bg="lightcyan")
        self.canvas_e.grid(row=1, column=1, padx=10, pady=10)
        self.canvas_e.bind("<Button-1>", self.player_click)
    def generate_ships(self, field):
        ships = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
        for size in ships:
            placed = False
            while not placed:
                direction = random.choice(["H", "V"]) 
                r = random.randint(0, SIZE - 1)
                c = random.randint(0, SIZE - 1)
                fits = True
                for i in range(size):
                    curr_r = r + (i if direction == "V" else 0)
                    curr_c = c + (i if direction == "H" else 0)
                    if not (0 <= curr_r < SIZE and 0 <= curr_c < SIZE) or field[curr_r][curr_c] == 1:
                        fits = False
                        break
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            nr, nc = curr_r + dr, curr_c + dc
                            if 0 <= nr < SIZE and 0 <= nc < SIZE:
                                if field[nr][nc] == 1:
                                    fits = False
                if fits:
                    for i in range(size):
                        curr_r = r + (i if direction == "V" else 0)
                        curr_c = c + (i if direction == "H" else 0)
                        field[curr_r][curr_c] = 1
                    placed = True
    def draw_all(self):
        self.canvas_p.delete("all")
        self.canvas_e.delete("all")
        for r in range(SIZE):
            for c in range(SIZE):
                x1, y1 = c * CELL, r * CELL
                x2, y2 = x1 + CELL, y1 + CELL
                self.canvas_p.create_rectangle(x1, y1, x2, y2, outline="gray")
                self.canvas_e.create_rectangle(x1, y1, x2, y2, outline="gray")
                if self.player_field[r][c] == 1:
                    self.canvas_p.create_rectangle(x1+2, y1+2, x2-2, y2-2, fill="blue")
                if self.enemy_shots[r][c] == 2: 
                    self.canvas_p.create_oval(x1+10, y1+10, x2-10, y2-10, fill="gray")
                elif self.enemy_shots[r][c] == 3: 
                    self.canvas_p.create_line(x1, y1, x2, y2, fill="red", width=2)
                    self.canvas_p.create_line(x1, y2, x2, y1, fill="red", width=2)
                if self.player_shots[r][c] == 2:
                    self.canvas_e.create_oval(x1+10, y1+10, x2-10, y2-10, fill="gray")
                elif self.player_shots[r][c] == 3: 
                    self.canvas_e.create_line(x1, y1, x2, y2, fill="red", width=2)
                    self.canvas_e.create_line(x1, y2, x2, y1, fill="red", width=2)
    def player_click(self, event):
        c = event.x // CELL
        r = event.y // CELL
        if not (0 <= r < SIZE and 0 <= c < SIZE) or self.player_shots[r][c] != 0:
            return
        if self.enemy_field[r][c] == 1:
            self.player_shots[r][c] = 3 
            self.draw_all()
            if self.check_win(self.player_shots, self.enemy_field):
                messagebox.showinfo("Победа", "Вы уничтожили все корабли!")
                self.root.destroy()
        else:
            self.player_shots[r][c] = 2 
            self.draw_all()
            self.root.after(400, self.computer_turn)
    def computer_turn(self):
        fired = False
        while not fired:
            if self.is_hunting:
                directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                dr, dc = random.choice(directions)
                r = self.last_hit_r + dr
                c = self.last_hit_c + dc
                if not (0 <= r < SIZE and 0 <= c < SIZE) or self.enemy_shots[r][c] != 0:
                    if random.random() < 0.2: 
                        self.is_hunting = False
                    continue
            else:
                r = random.randint(0, SIZE - 1)
                c = random.randint(0, SIZE - 1)
                if self.enemy_shots[r][c] != 0:
                    continue 
            if self.player_field[r][c] == 1:
                self.enemy_shots[r][c] = 3
                self.is_hunting = True 
                self.last_hit_r = r
                self.last_hit_c = c
                self.draw_all()
                if self.check_win(self.enemy_shots, self.player_field):
                    messagebox.showinfo("Поражение", "Игрок 1 победил!")
                    self.root.destroy()
                    return
                self.root.after(500, self.computer_turn)
            else:
                self.enemy_shots[r][c] = 2 
                self.draw_all()
            fired = True 
    def check_win(self, shots, field):
        for r in range(SIZE):
            for c in range(SIZE):
                if field[r][c] == 1 and shots[r][c] != 3:
                    return False
        return True
if __name__ == "__main__":
    root = tk.Tk()
    app = SeaBattle(root)
    root.mainloop()