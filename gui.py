import tkinter as tk
from tkinter import messagebox

from game import GameLogic

class TicTacToeGUI:
    def __init__(self, game_logic, network_peer, player_symbol='X'):
        self.game : GameLogic = game_logic
        self.network = network_peer
        self.gui_player = player_symbol
        self.current_turn = 'X'
        self.root = tk.Tk()
        self.root.title('Peer-to-Peer Tic-Tac-Toe')
        self.status_var = tk.StringVar()
        self.status_var.set(self._status_text())
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        board_frame = tk.Frame(self.root)
        board_frame.pack()
        for r in range(3):
            for c in range(3):
                btn = tk.Button(board_frame, text='', width=6, height=3, font=('Arial', 24),
                                command=lambda row=r, col=c: self.on_button_click(row, col))
                btn.grid(row=r, column=c)
                self.buttons[r][c] = btn
        status_label = tk.Label(self.root, textvariable=self.status_var, font=('Arial', 14))
        status_label.pack(pady=(10, 0))
        self.restart_btn = tk.Button(self.root, text="Restart", font=('Arial', 12), command=self.on_restart)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.update_gui_board()
            
    def _status_text(self):
        if all(cell is None for row in self.game.board for cell in row):
            return "Board empty: either player can start"
        if self.current_turn == self.gui_player:
            return "Your turn"
        else:
            return "Waiting for opponent…"

    def start(self):
        self.root.mainloop()

    def on_button_click(self, row, col):
        if not all(cell is None for row_ in self.game.board for cell in row_):
            if self.current_turn != self.gui_player:
                self.status_var.set(self._status_text())
                return
        if self.game.board[row][col] is not None:
            return
        move_ok = self.game.place_move(row, col, self.gui_player)
        if move_ok:
            self.network.send_message({'type': 'move', 'position': [row, col], 'player': self.gui_player})
            self.current_turn = 'O' if self.gui_player == 'X' else 'X'
            self.update_gui_board()
            self.update_status()

    def update_gui_board(self):
        for r in range(3):
            for c in range(3):
                val = self.game.board[r][c]
                self.buttons[r][c]['text'] = val if val else ''
                self.buttons[r][c]['state'] = 'normal' if self.game.board[r][c] is None else 'disabled'

    def update_status(self):
        winner = self.game.check_win()
        if winner:
            self.status_var.set(f"Player {winner} wins!")
            self.disable_all_buttons()
            self.restart_btn.pack(pady=5)
            self.restart_btn['state'] = 'normal'
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
        elif self.game.check_draw():
            self.status_var.set("Draw!")
            self.disable_all_buttons()
            self.restart_btn.pack(pady=5)
            self.restart_btn['state'] = 'normal'
            messagebox.showinfo("Game Over", "Draw!")
        else:
            self.restart_btn.pack_forget()
            self.status_var.set(self._status_text())

    def on_restart(self):
        self.game.restart_board()
        self.current_turn = 'X'
        self.update_gui_board()
        self.update_status()
        self.restart_btn.pack_forget()
        self.network.send_message({'type': 'restart'})

    def disable_all_buttons(self):
        for row in self.buttons:
            for btn in row:
                btn['state'] = 'disabled'

    def on_close(self):
        self.network.stop()
        self.root.destroy()

    def handle_network_message(self, message):
        if message.get('type') == 'move':
            row, col = message['position']
            player = message.get('player', 'O')
            if self.game.board[row][col] is None:
                if self.game.place_move(row, col, player):
                    self.current_turn = 'O' if player == 'X' else 'X'
                    self.update_gui_board()
                    self.update_status()
        elif message.get('type') == 'restart':
            self.game.restart_board()
            self.current_turn = 'X'
            self.update_gui_board()
            self.update_status()
            self.restart_btn.pack_forget()