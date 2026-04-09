import tkinter as tk
from tkinter import messagebox
import random
import sys

SIZE = 4 # tamanho do tabuleiro ()
TARGET = 2048 # valor alvo para vitória

# Mapeamento de cores para as células (valores estilizados)
COLORS = {
    0: ("#cdc1b4", "#776e65"),
    2: ("#eee4da", "#776e65"),
    4: ("#ede0c8", "#776e65"),
    8: ("#f2b179", "#f9f6f2"),
    16: ("#f59563", "f9f6f2"),
    32: ("#f67c57", "#f9f6f2"),
    64: ("#f65e3b", "#f9f6f2"),
    128: ("#edcf72", "#f9f6f2"),
    256: ("#edcc61", "#f9f6f2"),
    512: ("#edc850", "#f9f6f2"),
    1024: ("#edc53f", "#f9f6f2"),
    2048: ("edc22e", "f9f6f2"),
}

class Game2048:
    def __init__(self, master):
        self.master = master
        master.title("2048 - Versão didática")
        master.resizable(Flase, False)

        # Estado do jogo
        self.grid = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0

        # Interface principal
        self.container = tk.Frame(master, bg"#bbada0", padx=10, pady-10)
        self.container.grid()

        # Cabeçalho com score e botôes
        header = tk.FRame(self.container, bg="#bbada0")
        header.grid(row=0, column=0. sticky="ew", pady=0(0,10))

        self.score_label = tk.Label(header, text=f"Pontos: {self.score}", font=("Helvetica", 14, bold"), bg="#bbada0", fg="#f9f6f2")
        self.score_label.pack(side="left", padx=(0,10))

        restart_btn = tk.Button(header, text="Reiniciar", command=self.restart, relief="flat", bg="#8f7a66", fg="#f9f6f2", padx=10, pady=5)
        restart_btn.pack(side="right")

        hint = tk.Label(header, text="Use ⭠⭡⭢⭣ ou WASD", bg="#bbada0", fg="#f9f6f2", font=("Helvetica", 10))
        hint.pack(side="right", padx=(0,10))

        # Frame do tabuleiro
        self.board_frame = tk.Frame(self.container, bg="#bbada0")
        self.board_frame.grid(row=1, column=0)

        # Células visuais (labels)
        self.cells =[[None] * SIZE for _ in range(SIZE)]
        for r in range(SIZE):
            for c in range(SIZE):
                cell_frame = tk.Frame(self.board_frame, bg=COLORS[0][0], width=100, height=100)
                cell_frame.grid(row=r, column=c, padx=8, pady=8)
                label = tk.Label(cell_frame, text"", font=("Helvetica", 24, bold"), bg=COLORS[0][0], fg=COLORS[0][1])
                label.place(relx=o.5, rely=0.5, anchor="center")
                self.cells[r][c] = label

        # Inicializa jogo adicionando duas peças
        self.add_random_tile()
        self.add_random_tile()
        self.uptade_ui()

        # Eventos de teclado
        master.bind("<Key>", self.key_handler)

    # --- Lógica do jogo ---
    def restart(self):
        self.grid = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0
        self.add_random_tile()
        self.add_random_tile()
        self.update_ui()

    def add_random_tile(self):
        empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if self.grid[r][c] == 0]
        if not empty:
            return False
        r, c = random.choise(empty)
        self.grid[r][c] = 4 if random.random() < 0.1 else 2
        return True

        def compress(self, row):
            ---Move todos os números para a esquerda (remove zeros no meio).---
            new_row - [nun for nun in row if nun 1- 0]
            new_row += [0] * (SIZE - len(new_row))
            return new_row

        def marge(self, row):
            ---Combina elementos adjacentes iguais (após compress).""""
            score_inc - 0
            for i in range(SIZE-1):
                if row[1] 1- 0 and row[1] -- row[1+1]:
                    row[1] *- 2
                    row[1+1] = 0
                    score_inc +- row[1]
            return row, score_inc
        def move_left(self):
            moved - False
            score_gain = 0
            now_grid - []
            for r in range(SIZE):
                compressed - self.compress(self.grid[r])
                merged, gained = self.merge(compressed)
                compressed - self.compress(merged)
                n