import copy
import random
import tkinter as tk

spaces_to_find = 0

mines_clicked = []
mines = []

class GridApp:
    def __init__(self, root, size=10, cell_size=40):
        self.score = 0
        self.game_over = False
        self.root = root
        self.size = size
        self.cell_size = cell_size
        self.canvas = tk.Canvas(root, width=size * cell_size, height=size * cell_size)
        self.canvas.pack()
        self.draw_grid()
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<Button-3>", self.on_canvas_right_click)

    def draw_grid(self):
        for row in range(self.size):
            for col in range(self.size):
                x1, y1 = col * self.cell_size, row * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size
                # print("!!!!!!!! generating square coords x1 x2 y1 y2:", x1, y1, x2, y2)
                # print(x1, y1, x2, y2)
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="black", tags="cell")

    def on_canvas_click(self, event):
        x = event.x // self.cell_size
        y = event.y // self.cell_size
        # print('mouse click: x, y = ', event.x, event.y)
        # print('this is the cell number', x, y)
        col = x * self.cell_size + self.cell_size // 2
        row = y * self.cell_size + self.cell_size // 2
        if mines[x][y] == 1:
            print('Game over, you opened a mine!')
            self.game_over = True
        # if self.score >= spaces_to_find:
            # print('Game over, you found all the safe places!')
            # self.game_over = True

        counter = 0

        if x - 1 >= 0:
            counter += mines[x - 1][y]
            if y - 1 >= 0:
                counter += mines[x - 1][y - 1]
            if y + 1 <= m - 1:
                counter += mines[x - 1][y + 1]

        if x + 1 <= n - 1:
            counter += mines[x + 1][y]
            if y - 1 >= 0:
                counter += mines[x + 1][y - 1]
            if y + 1 <= m - 1:
                counter += mines[x + 1][y + 1]

        if y - 1 >= 0:
            counter += mines[x][y - 1]
        if y + 1 <= m - 1:
            counter += mines[x][y + 1]
       # print('mines around = ', counter)
       # print('mines', mines)
       # print('mines_clicked', mines_clicked)

        if self.game_over == True:
            exit(0)
        self.score = self.score + 1
        self.canvas.create_text(col, row, text=str(counter), font=("Arial", 12, "bold"))

    def on_canvas_right_click(self, event):
        def count_ones(l):
            c = 0
            for i in range(len(l)):
                for j in range(len(l[i])):
                    if l[i][j] == 1:
                        c = c + 1
            return c
        t = 0
        x = event.x // self.cell_size
        y = event.y // self.cell_size
        # print('!!!!!! mouse click: x, y = ', event.x, event.y)
        # print('!!!!!! this is the cell number', x, y)
        col = x * self.cell_size + self.cell_size // 2
        row = y * self.cell_size + self.cell_size // 2
        if asterisk[x][y] == 0:
            self.canvas.create_text(col, row, text='*', font=("Arial", 12, "bold"))
            asterisk[x][y] = 1
        else:
            # print("!!!!!! We are trying to find text in the row col", x * self.cell_size, y * self.cell_size, (x + 1) * self.cell_size, (y +1) * self.cell_size)
            text_id = self.canvas.find_overlapping(x * self.cell_size + 2, y * self.cell_size + 2, (x + 1) * self.cell_size - 2, (y +1) * self.cell_size - 2)
            # print(text_id)
            self.canvas.delete(text_id[0])
            asterisk[x][y] = 0
        if mines_clicked[x][y] == 1:
            mines_clicked[x][y] = 0
        else:
            mines_clicked[x][y] = 1
        if count_ones(mines_clicked) == 0:
            print("Congrats, you have found all the mines)")
            self.game_over = True
        if self.game_over == True:
            exit(0)
        print('mines', mines)
        print('mines_clicked', mines_clicked)


if __name__ == "__main__":

    Level = input("Choosse a level: Begginer/Intermediate/Advanced/Proffessional (1/2/3/4): ")

    if Level == '1':
        n = 10
        m = 10
        total = 15
    elif Level == '2':
        n = 20
        m = 20
        total = 50
    elif Level == '3':
        n = 40
        m = 40
        total = 300
    elif Level == '4':
        n = 100
        m = 100
        total = 3000
    else:
        print('!!!')
        exit(0)

    # mines = [[0, 0, 0, 1, 0], [0, 1, 0, 1, 0], [0, 1, 0, 1, 1], [1, 0, 0, 1, 0],
    #         [1, 0, 1, 1, 0]]

    # random.seed(42)

    c = 0
    for i in range(n):
        tmp = []
        for j in range(m):
            a = random.randint(1, 80)
            b = random.randint(0, 20)
            gen = b // a
            if gen >= 1:
                gen = 1
                c = c + 1
            else:
                spaces_to_find = spaces_to_find + 1
            if c >= total:
                gen = 0
            tmp.append(gen)
        mines.append(tmp)

    mines_clicked = copy.deepcopy(mines)
    asterisk = [[0 for x in range(m)] for y in range(n)]
    '''
    # now we will print it
    for x in range(m):
        for y in range(n):
            print(mines[y][x], end=', ')
        print()
    '''
    my_screen  = tk.Tk()
    my_screen.title("N*N Grid")
    app = GridApp(my_screen, size=n)
    my_screen.mainloop()
