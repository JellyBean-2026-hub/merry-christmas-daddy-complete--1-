# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in random, for shuffling the scratch card symbols
import random
# brings in os, for finding the assets folder next to this file
import os

# background color, deep plum like the approved casino
BG = "#160510"
# gold color for the title and trim
GOLD = "#f6c453"
# pink for script lines
PINK = "#ff9ec4"
# cream inside revealed ovals
CREAM = "#fff3df"
# folder this file lives in
HERE = os.path.dirname(os.path.abspath(__file__))
# every symbol and its own picture, no repeats
SYMBOL_PICTURES = {"DADDY CLAUS": "assets/cells/claus/santa.png", "TREE": "assets/cells/claus/tree.png", "REINDEER": "assets/cells/claus/reindeer.png", "SNOW GLOBE": "assets/cells/claus/snow_globe.png", "CANDY CANE": "assets/cells/claus/candy_cane.png", "PRESENT": "assets/cells/claus/present.png", "STOCKING": "assets/cells/claus/stocking.png", "GINGERBREAD": "assets/cells/claus/gingerbread.png", "SLEIGH": "assets/cells/claus/sleigh.png", "HO HO HO": "assets/cells/claus/santa.png"}
# symbols that can hide under the coating
SYMBOLS = ["DADDY CLAUS", "TREE", "REINDEER", "SNOW GLOBE", "CANDY CANE", "PRESENT", "STOCKING", "GINGERBREAD", "SLEIGH"]
# what three matching pay, times bet
PAY = {"HO HO HO": 100, "DADDY CLAUS": 50, "SLEIGH": 25, "REINDEER": 15, "TREE": 10, "PRESENT": 10, "SNOW GLOBE": 8, "STOCKING": 8, "CANDY CANE": 5, "GINGERBREAD": 5}

# draws a rounded shape, no harsh lines
def rounded(canvas, x1, y1, x2, y2, radius, **kwargs):
    # smooth rounded polygon points
    points = [x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius, x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2, x1, y2, x1, y2-radius, x1, y1+radius, x1, y1]
    # draws it smooth
    return canvas.create_polygon(points, smooth=True, **kwargs)

# builds the Daddy Claus scratch-off window
class ClausGame(tk.Toplevel):
    # setup that runs once when it opens
    def __init__(self, casino):
        # lets Tkinter do its own setup first
        super().__init__(casino)
        # remembers the lobby, shared coins and hearts
        self.casino = casino
        # window title
        self.title("Daddy Claus")
        # plum background
        self.configure(bg=BG)
        # phone-shaped window, same as approved games
        self.geometry("560x860")
        # bet starts at 20
        self.bet = 20
        # win starts zero
        self.win = 0
        # true while scratching
        self.playing = False
        # hidden symbols
        self.hidden = []
        # revealed spots
        self.revealed = []
        # symbol pictures
        self.pictures = {}
        # loads each picture
        for name, path in SYMBOL_PICTURES.items():
            # opens it
            self.pictures[name] = tk.PhotoImage(file=os.path.join(HERE, path))
        # whole face one canvas, like the approved games
        self.cv = tk.Canvas(self, width=560, height=860, bg="#2a0a1e", highlightthickness=0)
        # puts canvas in window
        self.cv.pack()
        # draws the face
        self.draw_face()
        # starting counters
        self.refresh()

    # draws pills, title, panel, ovals, controls, icons
    def draw_face(self):
        # deep plum floor
        self.cv.create_rectangle(0, 0, 560, 860, fill="#2a0a1e", outline="")
        # casino floor pill, rounded
        rounded(self.cv, 14, 12, 150, 52, 20, fill="#3d1230", outline=GOLD, width=1, tags="floor")
        # floor words
        self.cv.create_text(82, 32, text="‹ Casino Floor", fill="white", font=("Arial", 13, "bold"), tags="floor")
        # coins pill
        rounded(self.cv, 160, 12, 268, 52, 20, fill="#3d1230", outline=GOLD, width=1)
        # coins count
        self.coins_text = self.cv.create_text(214, 32, fill="white", font=("Arial", 15, "bold"))
        # hearts pill, pink outline
        rounded(self.cv, 278, 12, 368, 52, 20, fill="#3d1230", outline="#ff4d8d", width=2)
        # hearts count
        self.hearts_text = self.cv.create_text(323, 32, fill="white", font=("Arial", 15, "bold"))
        # level pill
        rounded(self.cv, 378, 12, 472, 52, 14, fill="#3d1230", outline=GOLD, width=1)
        # level words
        self.cv.create_text(425, 27, text="Level 1", fill="#ffe9a8", font=("Arial", 12, "bold"))
        # xp track
        rounded(self.cv, 392, 40, 458, 47, 4, fill="#160510", outline="")
        # sound rose
        self.cv.create_text(522, 32, text="🌹", font=("Arial", 20))
        # gold title
        self.cv.create_text(280, 88, text="Daddy Claus", fill=GOLD, font=("Georgia", 30, "bold"))
        # big rounded panel
        rounded(self.cv, 14, 112, 546, 848, 30, fill="#24102e", outline=GOLD, width=2)
        # tagline inside panel
        self.cv.create_text(280, 148, text="more naughty than nice", fill="#ffe9c9", font=("Arial", 16, "bold"))
        # dark card window, rounded
        rounded(self.cv, 28, 178, 532, 522, 24, fill="#160510", outline=GOLD, width=1)
        # oval scratch boxes
        self.cells = []
        # three rows
        for row in range(3):
            # one row
            row_cells = []
            # three columns
            for col in range(3):
                # oval center
                cx, cy = 112 + col * 168, 242 + row * 112
                # oval box, no squares, no harsh lines
                oval = self.cv.create_oval(cx-74, cy-48, cx+74, cy+48, fill="#7a1f3d", outline=GOLD, width=3)
                # question mark coating
                label = self.cv.create_text(cx, cy, text="?", fill=GOLD, font=("Arial", 28, "bold"))
                # picture spot, hidden until scratched
                picture = self.cv.create_image(cx, cy)
                # tap scratches
                self.cv.tag_bind(oval, "<Button-1>", lambda event, r=row, c=col: self.scratch(r, c))
                # tap label scratches
                self.cv.tag_bind(label, "<Button-1>", lambda event, r=row, c=col: self.scratch(r, c))
                # remembers oval, label, picture
                row_cells.append((oval, label, picture))
            # adds row
            self.cells.append(row_cells)
        # message line
        self.msg = self.cv.create_text(280, 548, text="Buy a card, Daddy.", fill=PINK, font=("Georgia", 15, "italic"))
        # bet pill, rounded, same as approved games
        rounded(self.cv, 34, 612, 196, 682, 35, fill="#160510", outline=GOLD, width=1)
        # bet label
        self.cv.create_text(122, 630, text="BET · COINS", fill=PINK, font=("Arial", 10, "bold"))
        # bet amount
        self.bet_text = self.cv.create_text(122, 660, fill="white", font=("Arial", 19, "bold"))
        # minus circle
        self.cv.create_oval(42, 624, 82, 672, fill="#3d1230", outline=GOLD, width=1, tags="bet_down")
        # minus sign
        self.cv.create_text(62, 648, text="−", fill=GOLD, font=("Arial", 22, "bold"), tags="bet_down")
        # plus circle
        self.cv.create_oval(152, 624, 192, 672, fill="#3d1230", outline=GOLD, width=1, tags="bet_up")
        # plus sign
        self.cv.create_text(172, 648, text="+", fill=GOLD, font=("Arial", 20, "bold"), tags="bet_up")
        # oval BUY CARD, same pink and gold as SPIN
        self.cv.create_oval(210, 612, 360, 702, fill="#e81e6b", outline="#ffe9a8", width=5, tags="buy")
        # shine
        self.cv.create_oval(240, 622, 330, 656, fill="#ff6fa5", outline="", tags="buy")
        # BUY CARD words
        self.cv.create_text(285, 657, text="BUY CARD", fill="white", font=("Arial", 17, "bold"), tags="buy")
        # win box, rounded
        rounded(self.cv, 374, 612, 532, 682, 35, fill="#160510", outline=GOLD, width=1)
        # win label
        self.cv.create_text(453, 632, text="WIN", fill=PINK, font=("Arial", 11, "bold"))
        # win amount
        self.win_text = self.cv.create_text(453, 660, text="0", fill="white", font=("Arial", 19, "bold"))
        # feature hint
        self.cv.create_text(280, 732, text="Three matching wins — HO HO HO pays hearts", fill="#c9a0b8", font=("Georgia", 12, "italic"))
        # bottom icon bar line
        self.cv.create_line(30, 766, 530, 766, fill=GOLD)
        # bottom icons
        self.icons = []
        # each icon
        for i, label in enumerate(["Rules", "Notes", "Shop", "Wheel", "Bonus", "Gallery", "Level"]):
            # icon center
            x = 62 + i * 73
            # icon picture
            icon = tk.PhotoImage(file=os.path.join(HERE, "assets", "theme", f"icon-{label.lower()}.png"))
            # keeps alive
            self.icons.append(icon)
            # shows icon
            self.cv.create_image(x, 802, image=icon)
            # label under
            self.cv.create_text(x, 840, text=label, fill="#ffe9a8", font=("Arial", 11, "bold"))
        # floor goes back
        self.cv.tag_bind("floor", "<Button-1>", lambda event: self.destroy())
        # bet down
        self.cv.tag_bind("bet_down", "<Button-1>", lambda event: self.change_bet(-5))
        # bet up
        self.cv.tag_bind("bet_up", "<Button-1>", lambda event: self.change_bet(5))
        # buy card
        self.cv.tag_bind("buy", "<Button-1>", lambda event: self.buy())

    # rewrites counters
    def refresh(self):
        # bet
        self.cv.itemconfig(self.bet_text, text=str(self.bet))
        # win
        self.cv.itemconfig(self.win_text, text=f"{self.win:,}")
        # coins
        self.cv.itemconfig(self.coins_text, text="● " + format(self.casino.coins, ","))
        # hearts
        self.cv.itemconfig(self.hearts_text, text="♥ " + str(self.casino.hearts))

    # changes bet
    def change_bet(self, amount):
        # clamps
        self.bet = max(5, min(500, self.bet + amount))
        # shows
        self.refresh()

    # buys a card
    def buy(self):
        # ignores while scratching
        if self.playing:
            return
        # not enough coins
        if self.casino.coins < self.bet:
            # message
            self.cv.itemconfig(self.msg, text="Out of coins, Daddy.")
            return
        # takes bet
        self.casino.coins -= self.bet
        # lobby counters
        self.casino.refresh_top()
        # win cleared
        self.win = 0
        # counters
        self.refresh()
        # winning symbol sometimes none
        winner = random.choice(SYMBOLS + ["HO HO HO", None, None])
        # nine hidden
        self.hidden = random.sample(SYMBOLS, 9)
        # winning card three of winner
        if winner:
            # random spots
            for spot in random.sample(range(9), 3):
                # places winner
                self.hidden[spot] = winner
        # none revealed
        self.revealed = []
        # covers ovals again
        for row in self.cells:
            # each oval
            for oval, label, picture in row:
                # coating color
                self.cv.itemconfig(oval, fill="#7a1f3d")
                # question mark
                self.cv.itemconfig(label, text="?", fill=GOLD, font=("Arial", 28, "bold"))
                # picture hidden
                self.cv.itemconfig(picture, image="")
        # scratching now
        self.playing = True
        # message
        self.cv.itemconfig(self.msg, text="Scratch all nine, Daddy.")

    # scratches an oval
    def scratch(self, row, col):
        # only while playing
        if not self.playing:
            return
        # spot number
        spot = row * 3 + col
        # already open
        if spot in self.revealed:
            return
        # remembers open
        self.revealed.append(spot)
        # oval parts
        oval, label, picture = self.cells[row][col]
        # oval turns cream
        self.cv.itemconfig(oval, fill=CREAM)
        # question mark gone
        self.cv.itemconfig(label, text="")
        # symbol picture revealed
        self.cv.itemconfig(picture, image=self.pictures[self.hidden[spot]])
        # all nine done
        if len(self.revealed) == 9:
            # pays
            self.finish()

    # pays finished card
    def finish(self):
        # done scratching
        self.playing = False
        # counts symbols
        counts = {}
        # each hidden
        for symbol in self.hidden:
            # counts it
            counts[symbol] = counts.get(symbol, 0) + 1
        # winner three matching
        winner = None
        # checks counts
        for symbol, count in counts.items():
            # three wins
            if count >= 3:
                # winner
                winner = symbol
        # pays winner
        if winner:
            # prize
            self.win = PAY[winner] * self.bet
            # coins paid
            self.casino.coins += self.win
            # HO HO HO hearts
            if winner == "HO HO HO":
                # hearts paid
                self.casino.hearts += 3
                # jackpot message
                self.cv.itemconfig(self.msg, text=f"HO HO HO! Jackpot {self.win:,} coins!")
            # regular win
            else:
                # win message
                self.cv.itemconfig(self.msg, text=f"Three {winner}, Daddy! +{self.win:,} coins")
        # no win
        else:
            # message
            self.cv.itemconfig(self.msg, text="No match this card, Daddy.")
        # lobby counters
        self.casino.refresh_top()
        # counters
        self.refresh()
