import tkinter as tk
import tkinter.messagebox as messagebox
import time
import random

class Minesweeper:
    def __init__(self, master, rows=10, columns=10, mines=10):
        self.master = master
        self.rows = rows
        self.columns = columns
        self.mines = mines
        self.buttons = []
        self.flags = set()
        self.mine_positions = self.generate_mines()
        self.start_time = None
        self.timer_running = False
        self.create_widgets()
        self.center_window()

    def generate_mines(self):
        positions = set()
        while len(positions) < self.mines:
            row = random.randint(0, self.rows - 1)
            col = random.randint(0, self.columns - 1)
            positions.add((row, col))
        return positions

    def create_widgets(self):
        self.top_frame = tk.Frame(self.master, padx=10, pady=10)
        self.top_frame.grid(row=0, column=0, columnspan=self.columns, pady=10)

        self.bombs_label = tk.Label(self.top_frame, text=f'Bombs: {self.mines}')
        self.bombs_label.pack(side=tk.LEFT, padx=5)

        self.reset_button = tk.Button(self.top_frame, text='Reset', command=self.reset_game)
        self.reset_button.pack(side=tk.LEFT, padx=10)

        self.time_label = tk.Label(self.top_frame, text='Time: 0')
        self.time_label.pack(side=tk.RIGHT, padx=5)

        self.button_frame = tk.Frame(self.master, padx=10, pady=10)
        self.button_frame.grid(row=1, column=0, columnspan=self.columns, padx=10, pady=10)

        self.hint_label = tk.Label(self.master, text="Hint", fg="black", cursor="hand2")
        self.hint_label.grid(row=2, column=0, sticky='w', padx=10, pady=10)
        self.hint_label.bind("<Button-1>", lambda e: self.show_hints())

        for row in range(self.rows):
            button_row = []
            for col in range(self.columns):
                button = tk.Button(self.button_frame, width=2)
                button.grid(row=row, column=col, padx=1, pady=1)
                button.bind('<Button-1>', lambda e, r=row, c=col: self.left_click(r, c))
                button.bind('<Button-3>', lambda e, r=row, c=col: self.right_click(r, c))
                button_row.append(button)
            self.buttons.append(button_row)

    def center_window(self):
        self.master.update_idletasks()
        width = self.master.winfo_width()
        height = self.master.winfo_height()
        x = (self.master.winfo_screenwidth() // 2) - (width // 2)
        y = (self.master.winfo_screenheight() // 2) - (height // 2)
        self.master.geometry('{}x{}+{}+{}'.format(width, height, x, y))

    def start_timer(self):
        if not self.timer_running:
            self.start_time = time.time()
            self.timer_running = True
            self.update_timer()

    def update_timer(self):
        if self.timer_running:
            elapsed_time = int(time.time() - self.start_time)
            self.time_label.config(text=f'Time: {elapsed_time}')
            self.master.after(1000, self.update_timer)

    def left_click(self, row, col):
        if not self.timer_running:
            self.start_timer()
        if (row, col) in self.flags:
            return
        if (row, col) in self.mine_positions:
            self.buttons[row][col].config(text='*', bg='red')
            self.game_over()
        else:
            self.reveal(row, col)

    def right_click(self, row, col):
        if (row, col) in self.flags:
            self.buttons[row][col].config(text='', bg='SystemButtonFace')
            self.flags.remove((row, col))
        else:
            self.buttons[row][col].config(text='F', bg='black')
            self.flags.add((row, col))

    def reveal(self, row, col):
        if self.buttons[row][col]['text'] != '':
            return

        mines_count = self.count_mines(row, col)
        self.buttons[row][col].config(text=str(mines_count))

        if mines_count == 0:
            for r in range(max(0, row-1), min(self.rows, row+2)):
                for c in range(max(0, col-1), min(self.columns, col+2)):
                    if (r, c) != (row, col):
                        self.reveal(r, c)

    def count_mines(self, row, col):
        count = 0
        for r in range(max(0, row-1), min(self.rows, row+2)):
            for c in range(max(0, col-1), min(self.columns, col+2)):
                if (r, c) in self.mine_positions:
                    count += 1
        return count

    def game_over(self):
        self.timer_running = False
        for row in range(self.rows):
            for col in range(self.columns):
                if (row, col) in self.mine_positions:
                    self.buttons[row][col].config(text='*', bg='red')
        messagebox.showinfo("Game Over", "You clicked on a mine! Game Over.")

    def reset_game(self):
        self.buttons = []
        self.flags = set()
        self.mine_positions = self.generate_mines()
        self.start_time = None
        self.timer_running = False

        for widget in self.master.winfo_children():
            widget.destroy()

        self.create_widgets()
        self.center_window()    

    def show_hints(self):
        for row, col in self.mine_positions:
            self.buttons[row][col].config(text='*', bg='orange')

        self.master.after(2000, self.hide_hints)

    def hide_hints(self):
        for row, col in self.mine_positions:
            self.buttons[row][col].config(text='', bg='SystemButtonFace')    

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Minesweeper")
    game = Minesweeper(root)
    root.mainloop()
