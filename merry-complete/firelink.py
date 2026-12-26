# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in random, for picking symbols when reels spin
import random
# brings in math, for placing wheel labels in a circle
import math
# brings in os, for finding the assets folder next to this file
import os

# deep plum casino background, like the approved casino
BG = "#050a2a"
# gold color for title, trim, and counters
GOLD = "#f6c453"
# pink color for script lines and messages
PINK = "#ff7a3c"
# cream color inside each reel cell
CREAM = "#fff3df"
# folder this file lives in, so pictures are found anywhere
HERE = os.path.dirname(os.path.abspath(__file__))
# every symbol on this machine and its own picture in assets
SYMBOL_PICTURES = {'FIREBALL': 'assets/cells/firelink/fireball.png', 'LANTERN': 'assets/cells/firelink/lantern.png', 'TEAPOT': 'assets/cells/firelink/teapot.png', 'FORTUNE COOKIE': 'assets/cells/firelink/fortune_cookie.png', 'STEAMER': 'assets/cells/firelink/steamer.png', 'BAMBOO': 'assets/cells/firelink/bamboo.png', 'PANDA': 'assets/cells/firelink/panda.png', 'DRAGON': 'assets/cells/firelink/dragon.png', 'PAGODA': 'assets/cells/firelink/pagoda.png'}
# symbol names the reels pick from
SYMBOLS = list(SYMBOL_PICTURES.keys())
# what three, four, and five in a row pay, times the bet
PAY = {3: 5, 4: 20, 5: 100}
# prizes on the big wheel, times the bet
WHEEL_PRIZES = [10, 25, 50, 100, 250, 500, 1000, 25, 50, 100, 250, 50]
# feature this machine runs: kind, symbol, count needed, wild
FEATURE = ('hold', 'FIREBALL', 4)

# draws a rounded rectangle on a canvas
def rounded(canvas, x1, y1, x2, y2, radius, **options):
    # points that make the rounded shape
    points = [x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius, x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2, x1, y2, x1, y2-radius, x1, y1+radius, x1, y1]
    # draws the smooth rounded shape
    return canvas.create_polygon(points, smooth=True, **options)

# builds the JellyBean Fire Link machine window
class FireLinkGame(tk.Toplevel):
    # setup that runs once when the machine opens
    # casino is the lobby, so coins and hearts stay shared
    def __init__(self, casino):
        # lets Tkinter do its own setup first
        super().__init__(casino)
        # remembers the lobby so it can change coins and hearts
        self.casino = casino
        # name in the window title bar
        self.title('JellyBean Fire Link')
        # paints the window background dark plum
        self.configure(bg=BG)
        # window size, phone-shaped like the lobby
        self.geometry("560x860")
        # bet starts at 20 coins
        self.bet = 20
        # win starts at zero
        self.win = 0
        # free games waiting to play
        self.free_left = 0
        # true while reels are spinning
        self.spinning = False
        # true during hold-and-respin
        self.holding = False
        # respins left in the bonus
        self.respins = 0
        # symbols locked in place during the bonus
        self.locked = []
        # auto spins left
        self.auto_left = 0
        # fairies unlocked in the gallery
        self.unlocked = 0
        # loads every symbol picture whole, no crop
        self.pictures = {}
        # goes through each symbol and its picture file
        for name, path in SYMBOL_PICTURES.items():
            # opens the picture from assets
            picture = tk.PhotoImage(file=os.path.join(HERE, path))
            # shrinks it to fit the reel cell whole
            self.pictures[name] = picture
        # canvas the whole machine face is drawn on
        self.cv = tk.Canvas(self, width=560, height=860, bg=BG, highlightthickness=0)
        # puts the canvas in the window
        self.cv.pack()
        # draws the rich machine face
        self.draw_face()
        # fills the reels with random pictures to start
        self.show_random()
        # shows starting bet, win, coins, hearts
        self.refresh()

    # draws background glow, title, panel, cells, and controls
    def draw_face(self):
        # deep plum floor
        self.cv.create_rectangle(0, 0, 560, 860, fill="#2a0a1e", outline="")
        # top pill bar: Casino Floor, coins, hearts, level, sound
        rounded(self.cv, 14, 12, 150, 52, 20, fill="#3d1230", outline=GOLD, width=1, tags="floor")
        # back to the lobby
        self.cv.create_text(82, 32, text="‹ Casino Floor", fill="white", font=("Arial", 13, "bold"), tags="floor")
        # coins pill
        rounded(self.cv, 160, 12, 268, 52, 20, fill="#3d1230", outline=GOLD, width=1)
        # coins count
        self.coins_text = self.cv.create_text(214, 32, fill="white", font=("Arial", 15, "bold"))
        # hearts pill, pink glow outline
        rounded(self.cv, 278, 12, 368, 52, 20, fill="#3d1230", outline="#ff4d8d", width=2)
        # hearts count
        self.hearts_text = self.cv.create_text(323, 32, fill="white", font=("Arial", 15, "bold"))
        # level pill
        rounded(self.cv, 378, 12, 472, 52, 14, fill="#3d1230", outline=GOLD, width=1)
        # level words
        self.cv.create_text(425, 27, text="Level 1", fill="#ffe9a8", font=("Arial", 12, "bold"))
        # xp bar track
        rounded(self.cv, 392, 40, 458, 47, 4, fill="#160510", outline="")
        # sound rose
        self.cv.create_text(522, 32, text="🌹", font=("Arial", 20))
        # gold serif machine title
        self.cv.create_text(280, 88, text='JellyBean Fire Link', fill=GOLD, font=("Georgia", 30, "bold"))
        # big rounded machine panel
        rounded(self.cv, 14, 112, 546, 848, 30, fill="#24102e", outline=GOLD, width=2)
        # cream bold tagline inside the panel
        self.cv.create_text(280, 148, text='four fireballs light the link', fill="#ffe9c9", font=("Arial", 16, "bold"), width=480)
        # dark reel window
        rounded(self.cv, 28, 188, 532, 522, 24, fill="#160510", outline=GOLD, width=1)
        # what each cell is showing right now
        self.showing = [[None]*5 for _ in range(3)]
        # cell picture spots
        self.cell_pictures = []
        # cell label spots
        self.cell_labels = []
        # three rows
        for row in range(3):
            # this row's pictures
            picture_row = []
            # this row's labels
            label_row = []
            # five columns
            for col in range(5):
                # cell left edge
                x1 = 38 + col * 100
                # cell top edge
                y1 = 198 + row * 108
                # full-bleed art fills the whole cell
                picture_row.append(self.cv.create_image(x1+48, y1+48))
                # white label on the art itself
                label_row.append(self.cv.create_text(x1+48, y1+86, fill="white", font=("Arial", 9, "bold")))
            # keeps the row
            self.cell_pictures.append(picture_row)
            # keeps the labels
            self.cell_labels.append(label_row)
        # message line
        self.msg = self.cv.create_text(280, 548, text="Good luck, Daddy.", fill=PINK, font=("Georgia", 15, "italic"))
        # bet pill with minus and plus circles
        rounded(self.cv, 34, 612, 196, 682, 35, fill="#160510", outline=GOLD, width=1)
        # bet label
        self.cv.create_text(122, 630, text="BET · COINS", fill=PINK, font=("Arial", 10, "bold"))
        # bet amount
        self.bet_text = self.cv.create_text(122, 660, text="", fill="white", font=("Arial", 19, "bold"))
        # minus circle
        self.cv.create_oval(42, 624, 82, 672, fill="#3d1230", outline=GOLD, width=1, tags="bet_down")
        # minus sign
        self.cv.create_text(62, 648, text="−", fill=GOLD, font=("Arial", 22, "bold"), tags="bet_down")
        # plus circle
        self.cv.create_oval(152, 624, 192, 672, fill="#3d1230", outline=GOLD, width=1, tags="bet_up")
        # plus sign
        self.cv.create_text(172, 648, text="+", fill=GOLD, font=("Arial", 20, "bold"), tags="bet_up")
        # round pink SPIN with gold ring
        self.cv.create_oval(210, 600, 330, 720, fill="#e81e6b", outline="#ffe9a8", width=5, tags="spin")
        # spin shine
        self.cv.create_oval(232, 614, 308, 668, fill="#ff6fa5", outline="", tags="spin")
        # SPIN words
        self.cv.create_text(270, 660, text="SPIN", fill="white", font=("Arial", 21, "bold"), tags="spin")
        # win box
        rounded(self.cv, 344, 612, 424, 682, 18, fill="#160510", outline=GOLD, width=1)
        # win label
        self.cv.create_text(384, 632, text="WIN", fill=PINK, font=("Arial", 11, "bold"))
        # win amount
        self.win_text = self.cv.create_text(384, 660, text="0", fill="white", font=("Arial", 19, "bold"))
        # MAX BET stacked right
        rounded(self.cv, 436, 600, 532, 652, 16, fill="#160510", outline=GOLD, width=1, tags="maxbet")
        # MAX BET words
        self.cv.create_text(484, 626, text="MAX BET", fill="#ffe9a8", font=("Arial", 13, "bold"), tags="maxbet")
        # AUTO stacked under it
        rounded(self.cv, 436, 662, 532, 714, 16, fill="#160510", outline=GOLD, width=1, tags="auto")
        # AUTO words
        self.auto_text = self.cv.create_text(484, 688, text="▶ AUTO", fill="#ffe9a8", font=("Arial", 13, "bold"), tags="auto")
        # feature hint
        self.cv.create_text(280, 742, text='4 FIREBALL starts hold-and-respin', fill="#c9a0b8", font=("Georgia", 12, "italic"))
        # bottom icon bar line
        self.cv.create_line(30, 766, 530, 766, fill=GOLD)
        # bottom icons: Rules Notes Shop Wheel Bonus Gallery Level
        self.icons = []
        for i, label in enumerate(["Rules", "Notes", "Shop", "Wheel", "Bonus", "Gallery", "Level"]):
            # icon center
            x = 62 + i * 73
            # real icon picture for this button
            icon = tk.PhotoImage(file=os.path.join(HERE, "assets", "theme", f"icon-{label.lower()}.png"))
            # keeps the icon alive
            self.icons.append(icon)
            # icon in its gold ring
            self.cv.create_image(x, 802, image=icon)
            # icon label
            self.cv.create_text(x, 840, text=label, fill="#ffe9a8", font=("Arial", 11, "bold"))
        # floor pill goes back to lobby
        self.cv.tag_bind("floor", "<Button-1>", lambda event: self.destroy())

    # shows one symbol picture and name in a cell
    def show_symbol(self, row, col, name):
        # remembers what the cell shows
        self.showing[row][col] = name
        # puts the picture in the cell
        self.cv.itemconfig(self.cell_pictures[row][col], image=self.pictures[name])
        # puts the name on the label strip
        self.cv.itemconfig(self.cell_labels[row][col], text=name)

    # fills every cell with a random symbol
    def show_random(self):
        # every row
        for row in range(3):
            # every column
            for col in range(5):
                # random symbol in that cell
                self.show_symbol(row, col, random.choice(SYMBOLS))

    # rewrites bet, win, coins, and hearts
    def refresh(self):
        # bet amount
        self.cv.itemconfig(self.bet_text, text=str(self.bet))
        # win amount
        self.cv.itemconfig(self.win_text, text=f"{self.win:,}")
        # shared coins
        self.cv.itemconfig(self.coins_text, text=f"● {self.casino.coins:,}")
        # shared hearts
        self.cv.itemconfig(self.hearts_text, text=f"♥ {self.casino.hearts}")
        # lobby counters stay in sync
        self.casino.refresh_top()

    # changes the bet, never below 10 or above 500
    def change_bet(self, amount):
        # adds or subtracts, clamped to the allowed range
        self.bet = max(10, min(500, self.bet + amount))
        # shows the new bet
        self.refresh()

    # sets the biggest bet
    def max_bet(self):
        # max bet is 500
        self.bet = 500
        # shows it
        self.refresh()

    # starts 25 auto spins
    def auto(self):
        # auto spins waiting
        self.auto_left = 25
        # first auto spin
        self.auto_step()

    # one auto spin, then waits for the next
    def auto_step(self):
        # stops when auto runs out
        if self.auto_left <= 0:
            return
        # counts this auto spin
        self.auto_left -= 1
        # spins the reels
        self.spin()
        # waits, then the next auto spin
        self.after(1400, self.auto_step)

    # spins the reels
    def spin(self):
        # no double spins while reels move
        if self.spinning:
            return
        # hold-and-respin has its own spin
        if self.holding:
            # respins the unlocked cells
            self.respin()
            return
        # free games cost nothing
        if self.free_left > 0:
            # uses one free game
            self.free_left -= 1
        # paid spin needs enough coins
        elif self.casino.coins < self.bet:
            # tells Daddy why nothing happened
            self.cv.itemconfig(self.msg, text="Out of coins, Daddy.")
            # stops auto
            self.auto_left = 0
            return
        # paid spin takes the bet
        else:
            self.casino.coins -= self.bet
        # reels are moving now
        self.spinning = True
        # win clears for the new spin
        self.win = 0
        # spinning message
        self.cv.itemconfig(self.msg, text="Spinning...")
        # shows counters
        self.refresh()
        # animation steps left
        self.steps = 90
        # labels hide while reels blur
        for row in range(3):
            for col in range(5):
                self.cv.itemconfig(self.cell_labels[row][col], text='')
        # starts the reel animation
        self.animate()

    # columns scroll down like real reels, then land
    def animate(self):
        # each column scrolls
        for col in range(5):
            # column stops later left to right
            if self.steps <= (4-col) * 12:
                continue
            # each cell in column moves down
            for row in range(3):
                # picture moves down
                self.cv.move(self.cell_pictures[row][col], 0, 54)
                # label moves down
                self.cv.move(self.cell_labels[row][col], 0, 54)
                # past bottom wraps to top with new symbol
                if self.cv.coords(self.cell_pictures[row][col])[1] > 522:
                    # back to top
                    self.cv.coords(self.cell_pictures[row][col], 86 + col * 100, 246)
                    # label back
                    self.cv.coords(self.cell_labels[row][col], 86 + col * 100, 284)
                    # new symbol enters
                    self.show_symbol(row, col, random.choice(SYMBOLS))
        # one step done
        self.steps -= 1
        # keep scrolling
        if self.steps > 0:
            # next scroll step
            self.after(16, self.animate)
        # landed: snap cells home and pay
        else:
            # snap every cell to its home spot
            for row in range(3):
                # each column
                for col in range(5):
                    # picture home
                    self.cv.coords(self.cell_pictures[row][col], 86 + col * 100, 246 + row * 108)
                    # label home
                    self.cv.coords(self.cell_labels[row][col], 86 + col * 100, 284 + row * 108)
            # final symbols
            self.show_random()
            # pay
            self.finish()

    # counts line wins and feature triggers after landing
    def finish(self):
        # reels stopped
        self.spinning = False
        # feature kind for this machine
        kind = FEATURE[0] if FEATURE else None
        # feature symbol for this machine
        feature_symbol = FEATURE[1] if FEATURE else None
        # how many feature symbols trigger it
        needed = FEATURE[2] if FEATURE and len(FEATURE) > 2 else 99
        # wild symbol, if this machine has one
        wild = FEATURE[3] if FEATURE and len(FEATURE) > 3 else None
        # total win this spin
        total = 0
        # each of the three rows can pay
        for row in range(3):
            # first symbol in the row sets the line
            first = self.showing[row][0]
            # wild first means the next real symbol sets the line
            if wild and first == wild:
                # finds the first non-wild symbol
                for name in self.showing[row]:
                    # first real symbol wins the line name
                    if name != wild:
                        first = name
                        break
            # counts matching symbols left to right, wilds count
            count = 0
            # walks the row left to right
            for name in self.showing[row]:
                # match or wild keeps the line going
                if name == first or name == wild:
                    count += 1
                # first miss ends the line
                else:
                    break
            # three or more in a row pays
            if count >= 3:
                total += PAY[count] * self.bet // 20
        # garden butterflies multiply the win
        if kind == "wildmult":
            # counts butterflies anywhere
            butterflies = sum(row.count(feature_symbol) for row in self.showing)
            # each butterfly adds a multiplier step
            if butterflies and total:
                total *= (1 + butterflies)
        # feature symbols anywhere on the reels
        feature_count = sum(row.count(feature_symbol) for row in self.showing) if feature_symbol else 0
        # adds the win to shared coins
        self.casino.coins += total
        # remembers the win for the win box
        self.win = total
        # win or spin-again message
        self.cv.itemconfig(self.msg, text=f"You won {total:,} coins, Daddy!" if total else "Spin again, Daddy.")
        # confetti rains on a win
        if total:
            self.confetti()
        # free games trigger
        if kind in ("free", "freewild") and feature_count >= needed:
            # eight free games
            self.free_left += 8
            # tells Daddy
            self.cv.itemconfig(self.msg, text=f"{feature_count} {feature_symbol}! 8 free games, Daddy!")
            # themed animation plays first
            self.feature_intro("BONUS!")
        # gallery unlock trigger
        elif kind == "gallery" and feature_count >= needed and self.unlocked < 6:
            # unlocks the next fairy
            self.unlocked += 1
            # hearts for the unlock
            self.casino.hearts += 1
            # tells Daddy
            self.cv.itemconfig(self.msg, text=f"Fairy {self.unlocked} of 6 unlocked, Daddy!")
        # hold-and-respin trigger
        elif kind == "hold" and feature_count >= needed:
            # bonus starts
            self.holding = True
            # three respins to start
            self.respins = 3
            # feature symbols lock in place
            self.locked = [(r, c) for r in range(3) for c in range(5) if self.showing[r][c] == feature_symbol]
            # tells Daddy
            self.cv.itemconfig(self.msg, text=f"{feature_count} {feature_symbol} locked! {self.respins} respins — hit SPIN!")
            # themed animation plays first
            self.feature_intro("BONUS!")
        # big wheel trigger
        elif kind in ("wheel", "wheelwild") and feature_count >= needed:
            # spins the big wheel
            self.spin_wheel()
        # shows counters
        self.refresh()

    # one hold-and-respin step
    def respin(self):
        # uses one respin
        self.respins -= 1
        # feature symbol that locks
        feature_symbol = FEATURE[1]
        # new feature symbols found this respin
        found = 0
        # every cell that is not locked respins
        for row in range(3):
            # every column
            for col in range(5):
                # locked cells stay
                if (row, col) in self.locked:
                    continue
                # new random symbol
                name = random.choice(SYMBOLS)
                # shows it
                self.show_symbol(row, col, name)
                # feature symbols lock too
                if name == feature_symbol:
                    # locks this cell
                    self.locked.append((row, col))
                    # counts the find
                    found += 1
        # a new lock resets respins to three
        if found:
            self.respins = 3
        # bonus ends when respins run out or the board fills
        if self.respins <= 0 or len(self.locked) >= 15:
            # each locked symbol pays
            prize = len(self.locked) * self.bet * 2
            # full board pays the grand prize
            if len(self.locked) >= 15:
                prize += self.bet * 100
            # adds the prize to shared coins
            self.casino.coins += prize
            # win box shows the bonus prize
            self.win = prize
            # bonus over
            self.holding = False
            # tells Daddy
            self.cv.itemconfig(self.msg, text=f"Bonus done! {len(self.locked)} locked paid {prize:,} coins, Daddy!")
        # bonus continues
        else:
            self.cv.itemconfig(self.msg, text=f"{len(self.locked)} locked. {self.respins} respins left — hit SPIN!")
        # shows counters
        self.refresh()

    # rains hearts and sparkles over a win
    def confetti(self):
        # forty falling pieces
        for i in range(40):
            # random spot across the machine
            x = random.randint(20, 540)
            # random height
            y = random.randint(150, 700)
            # heart or sparkle, pink or gold
            self.cv.create_text(x, y, text=random.choice(["♥", "✦", "♥"]), fill=random.choice([PINK, GOLD, "#ff4d8d"]), font=("Arial", random.randint(12, 26), "bold"), tags="confetti")
        # confetti clears after two seconds
        self.after(2000, lambda: self.cv.delete("confetti"))

    # full-screen themed animation before a feature starts
    def feature_intro(self, words):
        # dark overlay covering the machine
        self.cv.create_rectangle(0, 0, 560, 860, fill="#12040d", outline="", tags="intro")
        # sparkles around the words
        for x in range(40, 560, 60):
            # top sparkle row
            self.cv.create_text(x, 300, text="✦", fill=GOLD, font=("Arial", 20), tags="intro")
            # bottom sparkle row
            self.cv.create_text(x, 520, text="♥", fill=PINK, font=("Arial", 20), tags="intro")
        # big gold feature words
        self.cv.create_text(280, 410, text=words, fill=GOLD, font=("Georgia", 30, "bold"), tags="intro", width=500)
        # intro clears after two seconds, feature screen underneath
        self.after(2000, lambda: self.cv.delete("intro"))

    # spins the big wheel for a prize
    def spin_wheel(self):
        # picks the wheel prize
        prize = random.choice(WHEEL_PRIZES) * self.bet // 20
        # adds it to shared coins
        self.casino.coins += prize
        # win box shows it
        self.win += prize
        # tells Daddy
        self.cv.itemconfig(self.msg, text=f"The wheel paid {prize:,} coins, Daddy!")
        # shows counters
        self.refresh()
