# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in random, for picking reel symbols
import random
# brings in os, for finding the assets folder
import os

# dark red machine background
BG = "#2b0714"
# gold color for title and trim
GOLD = "#f6c453"
# pink color for messages
PINK = "#ff9ec4"
# cream color inside reel cells
CREAM = "#fff3df"
# folder this file lives in
HERE = os.path.dirname(os.path.abspath(__file__))
# classic symbols and their pictures
SYMBOL_PICTURES = {"SEVEN": "assets/classic/seven.png", "CHERRIES": "assets/classic/cherries.png", "BELL": "assets/classic/bell.png", "DIAMOND": "assets/classic/diamond.png", "HEART": "assets/classic/heart.png", "BAR": "assets/classic/bar.png"}
# symbol names the reels pick from
SYMBOLS = list(SYMBOL_PICTURES.keys())
# pay for three matching symbols, times bet
PAYS = {"SEVEN": 777, "DIAMOND": 100, "BELL": 60, "BAR": 50, "HEART": 40, "CHERRIES": 30}

# builds Daddy's Lucky 777 window
class Lucky777(tk.Tk):
    # setup that runs once when it opens
    def __init__(self):
        # lets Tkinter do its own setup first
        super().__init__()
        # name in the window title bar
        self.title("Daddy's Lucky 777")
        # paints the window dark red
        self.configure(bg=BG)
        # window size, phone-shaped
        self.geometry("560x760")
        # starting coins
        self.coins = 2500
        # starting hearts
        self.hearts = 25
        # current bet
        self.bet = 25
        # loads every symbol picture, shrunk whole
        self.pictures = {}
        # goes through each symbol and picture
        for name, path in SYMBOL_PICTURES.items():
            # opens the picture
            picture = tk.PhotoImage(file=os.path.join(HERE, path))
            # shrinks it to fit the reel cell
            self.pictures[name] = picture.subsample(2, 2)
        # big gold title
        tk.Label(self, text="Daddy's Lucky 777", bg=BG, fg=GOLD, font=("Georgia", 32, "bold")).pack(pady=(20, 4))
        # script line under the title
        tk.Label(self, text="Always and forever, Daddy.", bg=BG, fg=PINK, font=("Georgia", 14, "italic")).pack(pady=(0, 14))
        # strip holding coins and hearts
        top = tk.Frame(self, bg="#3d0a1e")
        # puts the strip in full width
        top.pack(fill="x")
        # coin counter
        self.coins_lab = tk.Label(top, bg="#3d0a1e", fg=GOLD, font=("Arial", 15, "bold"))
        # coin counter left
        self.coins_lab.pack(side="left", padx=16, pady=8)
        # hearts counter
        self.hearts_lab = tk.Label(top, bg="#3d0a1e", fg=PINK, font=("Arial", 15, "bold"))
        # hearts counter right
        self.hearts_lab.pack(side="right", padx=16, pady=8)
        # reel panel with gold trim
        panel = tk.Frame(self, bg="#1a0714", highlightbackground=GOLD, highlightthickness=3, padx=14, pady=14)
        # puts the panel in the window
        panel.pack(pady=20)
        # the three reel cells
        self.cells = []
        # builds each reel cell
        for i in range(3):
            # cream cell showing a symbol picture
            cell = tk.Label(panel, bg=CREAM, width=150, height=150)
            # cells side by side
            cell.grid(row=0, column=i, padx=8)
            # remembers the cell
            self.cells.append(cell)
        # red dotted payline under the reels
        tk.Label(self, text="- - - - - - - - - - - - - - - - - - -", bg=BG, fg="#ff3355", font=("Arial", 14, "bold")).pack()
        # message line
        self.msg = tk.Label(self, text="Hit SPIN, Daddy.", bg=BG, fg=PINK, font=("Georgia", 15, "italic"))
        # puts the message line in
        self.msg.pack(pady=14)
        # bet and win row
        row = tk.Frame(self, bg=BG)
        # puts the row in
        row.pack()
        # bet label
        self.bet_lab = tk.Label(row, bg=BG, fg=GOLD, font=("Arial", 15, "bold"))
        # bet label left
        self.bet_lab.pack(side="left", padx=14)
        # win label
        self.win_lab = tk.Label(row, bg=BG, fg=PINK, font=("Arial", 15, "bold"))
        # win label right
        self.win_lab.pack(side="left", padx=14)
        # round pink spin button look
        tk.Button(self, text="SPIN", bg="#e81e6b", fg="white", font=("Arial", 20, "bold"), width=14, height=2, command=self.spin).pack(pady=18)
        # shows starting counters
        self.refresh()
        # shows sevens on the reels at start
        self.show(["SEVEN", "SEVEN", "SEVEN"])

    # rewrites counters
    def refresh(self):
        # coin counter
        self.coins_lab.config(text=f"Coins {self.coins:,}")
        # hearts counter
        self.hearts_lab.config(text=f"♥ {self.hearts}")
        # bet label
        self.bet_lab.config(text=f"BET {self.bet}")

    # shows three symbols on the reels
    def show(self, symbols):
        # goes through each cell
        for cell, symbol in zip(self.cells, symbols):
            # puts that symbol's picture in the cell
            cell.config(image=self.pictures[symbol])

    # spins the three reels
    def spin(self):
        # stops if coins run out
        if self.coins < self.bet:
            # tells Daddy why
            self.msg.config(text="Out of coins, Daddy.")
            return
        # bet comes out of coins
        self.coins -= self.bet
        # picks three symbols
        symbols = [random.choice(SYMBOLS) for _ in range(3)]
        # shows them
        self.show(symbols)
        # win starts at zero
        win = 0
        # three matching pays the symbol pay
        if symbols[0] == symbols[1] == symbols[2]:
            # win is pay times bet share
            win = PAYS[symbols[0]] * self.bet // 25
            # three sevens also pay hearts
            if symbols[0] == "SEVEN":
                # jackpot hearts
                self.hearts += 7
        # any pair pays double bet
        elif symbols[0] == symbols[1] or symbols[1] == symbols[2] or symbols[0] == symbols[2]:
            # pair win
            win = self.bet * 2
        # adds the win to coins
        self.coins += win
        # win label
        self.win_lab.config(text=f"WIN {win:,}" if win else "")
        # message for a win
        self.msg.config(text=f"You won {win:,} coins, Daddy!" if win else "Spin again, Daddy.")
        # updates counters
        self.refresh()

# only run this when the file is run directly
if __name__ == "__main__":
    # creates the window and keeps it open
    Lucky777().mainloop()
