# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in random, for shuffling balls and making the card
import random
# brings in os, for finding the assets folder next to this file
import os
# brings in subprocess, for the voice that calls the balls
import subprocess
# brings in sys, for knowing this is Windows
import sys

# background color, deep plum like the approved casino
BG = "#160510"
# gold color for the title and trim
GOLD = "#f6c453"
# cream color inside each bingo circle
CREAM = "#fff3df"
# folder this file lives in, so pictures are found anywhere
HERE = os.path.dirname(os.path.abspath(__file__))
# column ring colors, B I N G O in order
COLUMN_COLORS = ["#7cc7ff", "#ff8fb5", "#7ee8a2", "#ffd166", "#c9a7ff"]
# column letters across the top of the card
LETTERS = ["B", "I", "N", "G", "O"]

# one bingo circle on the card
class BingoCell:
    # setup for one circle
    def __init__(self, canvas, x, y, ring):
        # remembers the canvas it is drawn on
        self.canvas = canvas
        # circle center across
        self.x = x
        # circle center down
        self.y = y
        # ring color for its column
        self.ring = ring
        # number shown, empty for free
        self.text = ""
        # true once daubed
        self.daubed = False
        # draws the cream circle
        self.circle = canvas.create_oval(x-34, y-34, x+34, y+34, fill=CREAM, outline=ring, width=3)
        # draws the number
        self.label = canvas.create_text(x, y, text="", fill="#7a1f3d", font=("Arial", 18, "bold"))
    # sets the number shown
    def set_number(self, number):
        # remembers the number
        self.text = str(number)
        # not daubed yet
        self.daubed = False
        # cream circle again
        self.canvas.itemconfig(self.circle, fill=CREAM, outline=self.ring)
        # shows the number
        self.canvas.itemconfig(self.label, text=self.text, fill="#7a1f3d")
    # sets the free space
    def set_free(self):
        # no number
        self.text = ""
        # already daubed
        self.daubed = True
        # pink free circle
        self.canvas.itemconfig(self.circle, fill="#ff4d8d", outline="#7ee8a2")
        # FREE with a heart
        self.canvas.itemconfig(self.label, text="FREE\n♥", fill="white", font=("Arial", 13, "bold"))
    # daubs this circle pink
    def daub(self):
        # marks it daubed
        self.daubed = True
        # turns pink
        self.canvas.itemconfig(self.circle, fill="#ff4d8d")
        # number turns white
        self.canvas.itemconfig(self.label, text=self.text, fill="white", font=("Arial", 18, "bold"))

# builds the JellyBean Bingo window
class BingoGame(tk.Toplevel):
    # setup that runs once when bingo opens
    def __init__(self, casino):
        # lets Tkinter do its own setup first
        super().__init__(casino)
        # remembers the lobby so coins and hearts stay shared
        self.casino = casino
        # name in the window title bar
        self.title("JellyBean Bingo")
        # paints the window background plum
        self.configure(bg=BG)
        # window size, phone-shaped
        self.geometry("560x980")
        # bet starts at 25 coins, like the approved screen
        self.bet = 25
        # score starts at zero
        self.score = 0
        # balls already called
        self.called = []
        # true while a game is running
        self.playing = False
        # cards chosen, 1 to 4
        self.card_count = 1
        # daubs since the last GIMME MORE
        self.daubs = 0
        # the whole face is one canvas, drawn in code
        canvas = tk.Canvas(self, width=560, height=980, bg=BG, highlightthickness=0)
        # puts the canvas in the window
        canvas.pack()
        # remembers the canvas
        self.canvas = canvas
        # top pills: casino floor, coins, hearts, level
        canvas.create_polygon([18,18,150,18,162,18,162,30,162,48,162,60,150,60,18,60,6,60,6,48,6,30,6,18], smooth=True, fill="#2e0d24", outline=GOLD)
        # floor text, tap goes back
        floor = canvas.create_text(84, 39, text="‹ Casino Floor", fill=CREAM, font=("Georgia", 11, "bold"))
        # tapping floor closes bingo
        canvas.tag_bind(floor, "<Button-1>", lambda event: self.destroy())
        # coins pill
        canvas.create_polygon([180,18,280,18,292,18,292,30,292,48,292,60,280,60,180,60,168,60,168,48,168,30,168,18], smooth=True, fill="#2e0d24", outline=GOLD)
        # coins text
        self.coins_text = canvas.create_text(230, 39, text="● 3,044", fill=CREAM, font=("Georgia", 12, "bold"))
        # hearts pill, pink glow
        canvas.create_polygon([310,18,390,18,402,18,402,30,402,48,402,60,390,60,310,60,298,60,298,48,298,30,298,18], smooth=True, fill="#2e0d24", outline="#ff4d8d", width=2)
        # hearts text
        self.hearts_text = canvas.create_text(350, 39, text="♥ 32", fill="#ff9ec4", font=("Georgia", 12, "bold"))
        # level pill
        canvas.create_polygon([420,18,500,18,512,18,512,30,512,48,512,60,500,60,420,60,408,60,408,48,408,30,408,18], smooth=True, fill="#2e0d24", outline=GOLD)
        # level text
        canvas.create_text(460, 39, text="Level 1", fill=CREAM, font=("Georgia", 11, "bold"))
        # gold title
        canvas.create_text(280, 92, text="JellyBean Bingo", fill=GOLD, font=("Georgia", 32, "bold"))
        # teal panel with blue border, like the approved screen
        canvas.create_polygon([40,122,520,122,546,122,546,148,546,932,546,958,520,958,40,958,14,958,14,932,14,148,14,122], smooth=True, fill="#0b2a3a", outline="#4da6ff", width=3)
        # Cards label
        canvas.create_text(92, 152, text="Cards:", fill="#7cc7ff", font=("Georgia", 15, "bold"))
        # card count circles 1 to 4
        self.card_circles = []
        # builds each count circle
        for i in range(4):
            # circle center
            cx = 170 + i * 82
            # pink for chosen, dark for the rest
            fill = "#ff4d8d" if i == 0 else "#0b2a3a"
            # the circle
            circle = canvas.create_oval(cx-30, 122, cx+30, 182, fill=fill, outline="#7cc7ff", width=2)
            # the number
            label = canvas.create_text(cx, 152, text=str(i+1), fill="white", font=("Arial", 20, "bold"))
            # tap chooses that many cards
            canvas.tag_bind(circle, "<Button-1>", lambda event, n=i+1: self.choose_cards(n))
            # tap on the number too
            canvas.tag_bind(label, "<Button-1>", lambda event, n=i+1: self.choose_cards(n))
            # remembers it
            self.card_circles.append(circle)
        # tagline, exact approved words
        canvas.create_text(280, 205, text="Her bingo hall is open, Daddy. Pick 1 to 4", fill="#ffe9a8", font=("Georgia", 15, "bold"))
        # tagline second line
        canvas.create_text(280, 230, text="cards — every bingo pays special hearts.", fill="#ffe9a8", font=("Georgia", 15, "bold"))
        # score under the tagline
        self.score_text = canvas.create_text(280, 258, text="0", fill=GOLD, font=("Arial", 20, "bold"))
        # READY ball, pink circle
        self.ball_circle = canvas.create_oval(472, 286, 532, 346, fill="#ffb3d1", outline="#ff4d8d", width=3)
        # ball text
        self.ball_text = canvas.create_text(502, 316, text="READY\n♥", fill="#7a1f3d", font=("Arial", 10, "bold"), justify="center")
        # called balls roll across here, left to right
        self.called_row = []
        # card panel inside
        canvas.create_polygon([52,392,508,392,528,392,528,412,528,782,528,802,508,802,52,802,32,802,32,782,32,412,32,392], smooth=True, fill="#08202e", outline="#2e5a74", width=2)
        # letter row
        for col, letter in enumerate(LETTERS):
            # colored letter
            canvas.create_text(88 + col * 96, 374, text=letter, fill=COLUMN_COLORS[col], font=("Georgia", 20, "bold"))
        # card circles, five by five
        self.cells = []
        # five rows
        for row in range(5):
            # one row
            row_cells = []
            # five columns
            for col in range(5):
                # one circle
                cell = BingoCell(canvas, 88 + col * 96, 438 + row * 76, COLUMN_COLORS[col])
                # tap daubs it
                canvas.tag_bind(cell.circle, "<Button-1>", lambda event, c=cell: self.daub(c))
                # tap on number daubs too
                canvas.tag_bind(cell.label, "<Button-1>", lambda event, c=cell: self.daub(c))
                # adds to row
                row_cells.append(cell)
            # adds row to card
            self.cells.append(row_cells)
        # makes the first card
        self.new_card()
        # bet pill
        canvas.create_polygon([52,822,190,822,206,822,206,838,206,862,206,878,190,878,52,878,36,878,36,862,36,838,36,822], smooth=True, fill="#2e0d24", outline=GOLD, width=2)
        # minus
        minus = canvas.create_text(66, 850, text="−", fill=CREAM, font=("Arial", 22, "bold"))
        # tap lowers bet
        canvas.tag_bind(minus, "<Button-1>", lambda event: self.change_bet(-5))
        # bet text
        self.bet_text = canvas.create_text(121, 850, text="● 25", fill=CREAM, font=("Georgia", 14, "bold"))
        # plus
        plus = canvas.create_text(176, 850, text="+", fill=CREAM, font=("Arial", 20, "bold"))
        # tap raises bet
        canvas.tag_bind(plus, "<Button-1>", lambda event: self.change_bet(5))
        # PLAY circle
        play = canvas.create_oval(238, 808, 322, 892, fill="#e81e6b", outline=GOLD, width=3)
        # PLAY text
        play_text = canvas.create_text(280, 850, text="PLAY", fill="white", font=("Arial", 16, "bold"))
        # tap starts
        canvas.tag_bind(play, "<Button-1>", lambda event: self.start())
        # tap text starts too
        canvas.tag_bind(play_text, "<Button-1>", lambda event: self.start())
        # AUTO pill
        canvas.create_polygon([380,822,500,822,516,822,516,838,516,862,516,878,500,878,380,878,364,878,364,862,364,838,364,822], smooth=True, fill="#2e0d24", outline=GOLD, width=2)
        # AUTO text
        canvas.create_text(440, 850, text="▶ AUTO", fill="#ffe9a8", font=("Georgia", 13, "bold"))
        # message line
        self.msg_text = canvas.create_text(280, 926, text="Good luck, Daddy.", fill="#ff9ec4", font=("Georgia", 12, "italic"))
        # shows starting counters
        self.refresh()

    # chooses how many cards
    def choose_cards(self, count):
        # remembers the count
        self.card_count = count
        # recolors the circles
        for i, circle in enumerate(self.card_circles):
            # chosen pink, rest dark
            self.canvas.itemconfig(circle, fill="#ff4d8d" if i + 1 == count else "#0b2a3a")
        # message
        self.canvas.itemconfig(self.msg_text, text=f"{count} card{'s' if count > 1 else ''}, Daddy.")

    # makes a fresh card
    def new_card(self):
        # each column its own range
        for col in range(5):
            # low number for the column
            low = col * 15 + 1
            # five different numbers
            numbers = random.sample(range(low, low + 15), 5)
            # writes them down
            for row in range(5):
                # center is free
                if row == 2 and col == 2:
                    # free space
                    self.cells[row][col].set_free()
                # others get numbers
                else:
                    # sets the number
                    self.cells[row][col].set_number(numbers[row])

    # rewrites counters
    def refresh(self):
        # bet
        self.canvas.itemconfig(self.bet_text, text="● " + str(self.bet))
        # score
        self.canvas.itemconfig(self.score_text, text=str(self.score))
        # coins from lobby
        self.canvas.itemconfig(self.coins_text, text="● " + format(self.casino.coins, ","))
        # hearts from lobby
        self.canvas.itemconfig(self.hearts_text, text="♥ " + str(self.casino.hearts))

    # changes the bet
    def change_bet(self, amount):
        # clamps 5 to 500
        self.bet = max(5, min(500, self.bet + amount))
        # shows it
        self.refresh()

    # starts a new game
    def start(self):
        # ignores while running
        if self.playing:
            return
        # total cost for chosen cards
        cost = self.bet * self.card_count
        # not enough coins
        if self.casino.coins < cost:
            # tells him
            self.canvas.itemconfig(self.msg_text, text="Out of coins, Daddy.")
            return
        # takes the cost
        self.casino.coins -= cost
        # updates lobby
        self.casino.refresh_top()
        # fresh card
        self.new_card()
        # clears called
        self.called = []
        # shuffled balls
        self.balls = random.sample(range(1, 76), 75)
        # score reset
        self.score = 0
        # daubs reset
        self.daubs = 0
        # running
        self.playing = True
        # message
        self.canvas.itemconfig(self.msg_text, text="Daub your numbers, Daddy!")
        # counters
        self.refresh()
        # first ball
        self.call_ball()

    # calls the next ball
    def call_ball(self):
        # stops when ended
        if not self.playing:
            return
        # balls out
        if not self.balls:
            # game over
            self.playing = False
            # message
            self.canvas.itemconfig(self.msg_text, text="All balls called. No bingo this time, Daddy.")
            return
        # next ball
        ball = self.balls.pop()
        # remembers it
        self.called.append(ball)
        # its letter
        letter = LETTERS[(ball - 1) // 15]
        # ball circle takes the column color
        self.canvas.itemconfig(self.ball_circle, fill=COLUMN_COLORS[(ball - 1) // 15])
        # shows letter and number
        self.canvas.itemconfig(self.ball_text, text=f"{letter}\n{ball}", fill="white", font=("Arial", 18, "bold"))
        # called ball rolls across the top row
        slot = len(self.called_row) % 10
        # row for rolled balls
        roll_y = 372
        # small ball in the roll row
        rolled = self.canvas.create_oval(492 - slot * 52, roll_y - 22, 536 - slot * 52, roll_y + 22, fill=COLUMN_COLORS[(ball - 1) // 15], outline="white", width=2)
        # number on the rolled ball
        self.canvas.create_text(514 - slot * 52, roll_y, text=str(ball), fill="white", font=("Arial", 13, "bold"))
        # remembers it
        self.called_row.append(rolled)
        # calls it out loud
        self.call_out_loud(letter, ball)
        # next ball in 3.2 seconds
        self.after(3200, self.call_ball)

    # speaks the ball out loud
    def call_out_loud(self, letter, ball):
        # Windows voice
        if sys.platform.startswith("win"):
            # PowerShell speech, hidden
            command = f"Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('{letter} {ball}')"
            # speaks without blocking
            subprocess.Popen(["powershell", "-WindowStyle", "Hidden", "-Command", command], creationflags=0x08000000)

    # daubs a tapped circle
    def daub(self, cell):
        # only while running
        if not self.playing:
            return
        # free or already daubed
        if cell.text == "" or cell.daubed:
            return
        # called number daubs
        if int(cell.text) in self.called:
            # turns pink
            cell.daub()
            # score up
            self.score += 10
            # counts daubs
            self.daubs += 1
            # every four daubs, GIMME MORE hearts
            if self.daubs % 4 == 0:
                # bonus heart
                self.casino.hearts += 1
                # praise
                self.canvas.itemconfig(self.msg_text, text="GIMME MORE! +1 ♥")
                # lobby counters
                self.casino.refresh_top()
            # counters
            self.refresh()
            # checks for bingo
            self.check_win()
        # not called yet
        else:
            # tells him
            self.canvas.itemconfig(self.msg_text, text="That one hasn't been called yet.")

    # checks for a finished line or full card
    def check_win(self):
        # full card pays 60x
        if all(cell.daubed for row in self.cells for cell in row):
            # stops calling
            self.playing = False
            # full card prize
            prize = self.bet * 60
            # pays coins
            self.casino.coins += prize
            # pays hearts
            self.casino.hearts += 5
            # message
            self.canvas.itemconfig(self.msg_text, text=f"FULL CARD, Daddy! +{prize} coins, +5 ♥")
            # counters
            self.casino.refresh_top()
            # refresh
            self.refresh()
            return
        # lines that can win
        lines = []
        # rows
        lines += self.cells
        # columns
        lines += [[self.cells[r][c] for r in range(5)] for c in range(5)]
        # diagonal
        lines.append([self.cells[i][i] for i in range(5)])
        # other diagonal
        lines.append([self.cells[i][4 - i] for i in range(5)])
        # checks each
        for line in lines:
            # all daubed wins
            if all(cell.daubed for cell in line):
                # stops calling
                self.playing = False
                # line prize 10x
                prize = self.bet * 10
                # pays coins
                self.casino.coins += prize
                # pays a heart
                self.casino.hearts += 1
                # message
                self.canvas.itemconfig(self.msg_text, text=f"BINGO, Daddy! +{prize} coins, +1 ♥")
                # counters
                self.casino.refresh_top()
                # refresh
                self.refresh()
                return
