# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in random, for shuffling the scratch card symbols
import random
# brings in os, for finding the assets folder next to this file
import os

# background color, deep plum like the approved casino
BG = "#2a0505"
# gold color for the title and trim
GOLD = "#f6c453"
# pink for script lines
PINK = "#ffd700"
# cream inside revealed ovals
CREAM = "#fff3df"
# folder this file lives in
HERE = os.path.dirname(os.path.abspath(__file__))
# every symbol and its own picture, no repeats
SYMBOL_PICTURES = {"SEVEN": "assets/cells/classic/seven.png", "CHERRIES": "assets/cells/classic/cherries.png", "BELL": "assets/cells/classic/bell.png", "DIAMOND": "assets/cells/classic/diamond.png", "HEART": "assets/cells/classic/heart.png", "BAR": "assets/cells/classic/bar.png", "HORSESHOE": "assets/cells/classic/horseshoe.png", "CLOVER": "assets/cells/classic/clover.png", "COINS": "assets/cells/classic/coins.png"}
# symbols that can hide under the coating
SYMBOLS = list(SYMBOL_PICTURES.keys())
# what three matching pay, times bet
PAY = {"SEVEN": 777, "DIAMOND": 100, "HEART": 50, "BELL": 25, "BAR": 15, "CHERRIES": 10, "HORSESHOE": 8, "CLOVER": 8, "COINS": 5}

# draws a rounded shape, no harsh lines
def rounded(canvas, x1, y1, x2, y2, radius, **kwargs):
    # smooth rounded polygon points
    points = [x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius, x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2, x1, y2, x1, y2-radius, x1, y1+radius, x1, y1]
    # draws it smooth
    return canvas.create_polygon(points, smooth=True, **kwargs)

# builds the Always & Forever scratch-off window
class ClassicGame(tk.Toplevel):
    # setup that runs once when it opens
    def __init__(self, casino):
        # lets Tkinter do its own setup first
        super().__init__(casino)
        # remembers the lobby, shared coins and hearts
        self.casino = casino
        # window title
        self.title("Always & Forever")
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
        self.cv.create_text(280, 88, text="Always & Forever", fill=GOLD, font=("Georgia", 30, "bold"))
        # big rounded panel
        rounded(self.cv, 14, 112, 546, 848, 30, fill="#24102e", outline=GOLD, width=2)
        # tagline inside panel
        self.cv.create_text(280, 148, text="the classic, for us", fill="#ffe9c9", font=("Arial", 16, "bold"))
        # dark card window, rounded
        rounded(self.cv, 28, 178, 532, 522, 24, fill="#160510", outline=GOLD, width=1)
        # three classic reels, rounded, own graphics
        self.cells = []
        # showing symbols
        self.showing = ["", "", ""]
        # three reels
        for col in range(3):
            # reel center
            cx, cy = 112 + col * 168, 350
            # oval reel window, no squares
            oval = self.cv.create_oval(cx-78, cy-120, cx+78, cy+120, fill="#160510", outline=GOLD, width=3)
            # symbol picture
            picture = self.cv.create_image(cx, cy)
            # symbol name under picture
            label = self.cv.create_text(cx, cy+92, fill="white", font=("Arial", 11, "bold"))
            # remembers reel
            self.cells.append((oval, label, picture))
        # fills reels to start
        self.show_random()
        # message line
        self.msg = self.cv.create_text(280, 548, text="Good luck, Daddy.", fill=PINK, font=("Georgia", 15, "italic"))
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
        self.cv.create_oval(210, 612, 360, 702, fill="#e81e6b", outline="#ffe9a8", width=5, tags="spin")
        # shine
        self.cv.create_oval(240, 622, 330, 656, fill="#ff6fa5", outline="", tags="spin")
        # BUY CARD words
        self.cv.create_text(285, 657, text="SPIN", fill="white", font=("Arial", 17, "bold"), tags="spin")
        # win box, rounded
        rounded(self.cv, 374, 612, 532, 682, 35, fill="#160510", outline=GOLD, width=1)
        # win label
        self.cv.create_text(453, 632, text="WIN", fill=PINK, font=("Arial", 11, "bold"))
        # win amount
        self.win_text = self.cv.create_text(453, 660, text="0", fill="white", font=("Arial", 19, "bold"))
        # feature hint
        self.cv.create_text(280, 732, text="Three sevens pays the jackpot and hearts", fill="#c9a0b8", font=("Georgia", 12, "italic"))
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
        self.cv.tag_bind("spin", "<Button-1>", lambda event: self.spin())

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

    # fills reels random
    def show_random(self):
        # each reel
        for col in range(3):
            # random symbol
            name = random.choice(SYMBOLS)
            # remembers
            self.showing[col] = name
            # reel parts
            oval, label, picture = self.cells[col]
            # picture
            self.cv.itemconfig(picture, image=self.pictures[name])
            # name
            self.cv.itemconfig(label, text=name)
    # spins
    def spin(self):
        # ignores while spinning
        if self.playing:
            return
        # not enough
        if self.casino.coins < self.bet:
            # message
            self.cv.itemconfig(self.msg, text="Out of coins, Daddy.")
            return
        # takes bet
        self.casino.coins -= self.bet
        # lobby
        self.casino.refresh_top()
        # win cleared
        self.win = 0
        # counters
        self.refresh()
        # spinning
        self.playing = True
        # ticks
        self.ticks = 0
        # message
        self.cv.itemconfig(self.msg, text="Spinning...")
        # animate
        self.animate()
    # reel animation
    def animate(self):
        # random pictures
        self.show_random()
        # counts
        self.ticks += 1
        # 14 steps
        if self.ticks < 14:
            # next step
            self.after(160, self.animate)
        # stop and pay
        else:
            # finish
            self.finish()
    # pays stopped reels
    def finish(self):
        # done
        self.playing = False
        # three matching
        if self.showing[0] == self.showing[1] == self.showing[2]:
            # prize
            self.win = PAY[self.showing[0]] * self.bet
            # coins
            self.casino.coins += self.win
            # sevens hearts
            if self.showing[0] == "SEVEN":
                # hearts
                self.casino.hearts += 7
                # message
                self.cv.itemconfig(self.msg, text=f"777! Jackpot {self.win:,} coins, Daddy!")
            # regular
            else:
                # message
                self.cv.itemconfig(self.msg, text=f"Three {self.showing[0]}, Daddy! +{self.win:,} coins")
        # pair
        elif len(set(self.showing)) == 2:
            # pair symbol
            pair = max(set(self.showing), key=self.showing.count)
            # prize
            self.win = PAY.get(pair, 5) * self.bet // 5
            # coins
            self.casino.coins += self.win
            # message
            self.cv.itemconfig(self.msg, text=f"Pair of {pair}, Daddy! +{self.win:,} coins")
        # no win
        else:
            # message
            self.cv.itemconfig(self.msg, text="Good luck next spin, Daddy.")
        # lobby
        self.casino.refresh_top()
        # counters
        self.refresh()
