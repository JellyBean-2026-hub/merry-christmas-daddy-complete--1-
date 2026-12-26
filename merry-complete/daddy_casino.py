# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in os, for finding the assets folder next to this file
import os
# brings in the My Home, My Best Friend game
from home import HomeGame
# brings in the His game
from his import HisGame
# brings in the JellyBean Bingo game
from bingo import BingoGame
# brings in the Butterfly Queen's Garden game
from garden import GardenGame
# brings in the Daddy Claus game
from claus import ClausGame
# brings in the Always & Forever game
from classic import ClassicGame
# brings in the Naughty Than Nice game
from dark import DarkGame
# brings in the JellyBean Fire Link game
from firelink import FireLinkGame
# brings in the Dragon Link Hearts game
from dragonlink import DragonLinkGame
# brings in the Lightning Link Love game
from lightninglink import LightningLinkGame
# brings in the Buffalo Stampede game
from buffalo import BuffaloGame
# brings in the Wheel of Hearts game
from wheelking import WheelKingGame
# brings in the Cleopatra JellyBean game
from cleo import CleoGame
# brings in the Zeus & His JellyBean game
from zeus import ZeusGame
# brings in the Mermaid JellyBean game
from mermaid import MermaidGame
# brings in the Vegas Nights Daddy game
from vegas import VegasGame
# brings in the Pirate Queen's Treasure game
from pirate import PirateGame
# brings in the Wolf King Daddy game
from wolf import WolfGame
# brings in the Diamond Hearts Deluxe game
from diamond import DiamondGame

# background color, dark plum-black
BG = "#1a0714"
# gold color for coin text and trim
GOLD = "#f6c453"
# pink color for hearts
PINK = "#ff4d8d"
# folder this file lives in, so pictures are found anywhere
HERE = os.path.dirname(os.path.abspath(__file__))
# card picture for every machine, its own art
CARD_PICTURES = {"My Home, My Best Friend": "assets/theme/card-home.png", "His": "assets/theme/card-his.png", "JellyBean Bingo": "assets/theme/card-bingo.png", "Butterfly Queen's Garden": "assets/theme/card-garden.png", "Daddy Claus": "assets/theme/card-claus.png", "Always & Forever": "assets/theme/card-classic.png", "Naughty Than Nice": "assets/theme/card-dark.png", "JellyBean Fire Link": "assets/theme/card-firelink.png", "Dragon Link Hearts": "assets/theme/card-dragonlink.png", "Lightning Link Love": "assets/theme/card-lightninglink.png", "Buffalo Stampede": "assets/theme/card-buffalo.png", "Wheel of Hearts": "assets/theme/card-wheelking.png", "Cleopatra JellyBean": "assets/theme/card-cleo.png", "Zeus & His JellyBean": "assets/theme/card-zeus.png", "Mermaid JellyBean": "assets/theme/card-mermaid.png", "Vegas Nights Daddy": "assets/theme/card-vegas.png", "Pirate Queen's Treasure": "assets/theme/card-pirate.png", "Wolf King Daddy": "assets/theme/card-wolf.png", "Diamond Hearts Deluxe": "assets/theme/card-diamond.png"}
# badges on the newest and hottest machines
BADGES = {"JellyBean Fire Link": "HOT", "Dragon Link Hearts": "HOT", "Lightning Link Love": "NEW", "Buffalo Stampede": "NEW", "Diamond Hearts Deluxe": "NEW"}
# every machine on the floor and the game file that builds it
MACHINES = [
    ("My Home, My Best Friend", HomeGame),
    ("His", HisGame),
    ("JellyBean Bingo", BingoGame),
    ("Butterfly Queen's Garden", GardenGame),
    ("Daddy Claus", ClausGame),
    ("Always & Forever", ClassicGame),
    ("Naughty Than Nice", DarkGame),
    ("JellyBean Fire Link", FireLinkGame),
    ("Dragon Link Hearts", DragonLinkGame),
    ("Lightning Link Love", LightningLinkGame),
    ("Buffalo Stampede", BuffaloGame),
    ("Wheel of Hearts", WheelKingGame),
    ("Cleopatra JellyBean", CleoGame),
    ("Zeus & His JellyBean", ZeusGame),
    ("Mermaid JellyBean", MermaidGame),
    ("Vegas Nights Daddy", VegasGame),
    ("Pirate Queen's Treasure", PirateGame),
    ("Wolf King Daddy", WolfGame),
    ("Diamond Hearts Deluxe", DiamondGame),
]

# starts building the casino window; tk.Tk means main window
class Casino(tk.Tk):
    # setup that runs once when the window is created
    def __init__(self):
        # lets Tkinter do its own setup first
        super().__init__()
        # name in the window title bar
        self.title("Daddy's Casino")
        # paints the window background dark
        self.configure(bg=BG)
        # window size, 560 wide by 820 tall, phone-shaped
        self.geometry("560x820")
        # Daddy's starting coins
        self.coins = 3044
        # Daddy's starting special hearts
        self.hearts = 32
        # strip across the top holding the counters
        top = tk.Frame(self, bg="#2a1020")
        # puts the strip in, stretched full width
        top.pack(fill="x")
        # coin counter text, gold and bold
        self.coins_lab = tk.Label(top, bg="#2a1020", fg=GOLD, font=("Arial", 14, "bold"))
        # coin counter on the left, with space around it
        self.coins_lab.pack(side="left", padx=16, pady=10)
        # heart counter text, pink and bold
        self.hearts_lab = tk.Label(top, bg="#2a1020", fg=PINK, font=("Arial", 14, "bold"))
        # heart counter on the right, with space around it
        self.hearts_lab.pack(side="right", padx=16, pady=10)
        # shows the starting numbers right away
        self.refresh_top()
        # area under the top bar where the lobby gets built
        self.screen = tk.Frame(self, bg=BG)
        # fills the rest of the window
        self.screen.pack(fill="both", expand=True)
        # opens on the lobby
        self.build_lobby()

    # job that rewrites both counters when numbers change
    def refresh_top(self):
        # coin counter, comma in 3,044
        self.coins_lab.config(text=f"Coins {self.coins:,}")
        # heart counter
        self.hearts_lab.config(text=f"Hearts {self.hearts}")

    # marquee bulbs chase gold and pink, like the approved casino
    def chase_bulbs(self, canvas, step):
        # every bulb flips brightness in turn
        for i, bulb in enumerate(self.bulbs):
            # lit bulbs glow bright, others dim
            lit = (i + step) % 2 == 0
            # gold bulbs and pink bulbs alternate
            color = ("#ffe9a8" if i % 2 == 0 else "#ff8fb8") if lit else "#6b4a2a"
            # recolors the bulb
            canvas.itemconfig(bulb, fill=color)
        # next chase step in half a second
        self.after(500, lambda: self.chase_bulbs(canvas, step + 1))

    # builds the lobby: glowing title and a card for every machine
    def build_lobby(self):
        # clears whatever screen was showing
        for widget in self.screen.winfo_children():
            widget.destroy()
        # scrolling canvas holding the whole floor
        canvas = tk.Canvas(self.screen, bg=BG, highlightthickness=0)
        # scrollbar on the right edge
        scrollbar = tk.Scrollbar(self.screen, orient="vertical", command=canvas.yview)
        # canvas scrolls with the bar
        canvas.configure(yscrollcommand=scrollbar.set)
        # canvas fills the window
        canvas.pack(side="left", fill="both", expand=True)
        # scrollbar beside it
        scrollbar.pack(side="right", fill="y")
        # mouse wheel scrolls the floor
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))
        # radial plum gradient background, like the approved casino
        self.bg_picture = tk.PhotoImage(file=os.path.join(HERE, "assets", "theme", "bg.png"))
        # gradient fills the floor, repeated down the scroll
        for top in range(0, 2800, 900):
            # one gradient panel
            canvas.create_image(280, top + 450, image=self.bg_picture)
        # hero picture, full width with gold frame
        self.hero_picture = tk.PhotoImage(file=os.path.join(HERE, "assets", "theme", "hero.png"))
        # gold frame behind the hero
        canvas.create_polygon([44,14,516,14,542,14,542,40,542,292,542,318,516,318,44,318,18,318,18,292,18,40,18,14], smooth=True, fill="", outline=GOLD, width=3)
        # hero art inside the frame
        canvas.create_image(280, 166, image=self.hero_picture)
        # chasing marquee bulbs across the hero top
        self.bulbs = []
        # bulbs alternate gold and pink
        for i, x in enumerate(range(36, 540, 36)):
            # one glowing bulb
            bulb = canvas.create_oval(x-6, 24, x+6, 36, fill="#ffe9a8" if i % 2 == 0 else "#ff8fb8", outline="")
            # remembers the bulb for the chase animation
            self.bulbs.append(bulb)
        # bulb chase animation starts
        self.chase_bulbs(canvas, 0)
        # script line over the hero shade
        canvas.create_text(280, 216, text="made with love, just for Daddy", fill="#ff8fb8", font=("Georgia", 17, "italic"))
        # big gold title over the hero
        canvas.create_text(280, 262, text="Daddy's Casino", fill=GOLD, font=("Georgia", 40, "bold"))
        # mystery jackpot ticker under the hero
        canvas.create_text(280, 344, text="✦ MYSTERY JACKPOT GROWS WITH EVERY SPIN ✦", fill=GOLD, font=("Arial", 11, "bold"))
        # section title
        canvas.create_text(280, 378, text="The Floor", fill="#ffe9a8", font=("Georgia", 26, "bold"))
        # card pictures kept alive here
        self.card_pictures = {}
        # two cards per row down the floor
        for index, (name, game_class) in enumerate(MACHINES):
            # column: left or right
            col = index % 2
            # row down the floor
            row = index // 2
            # card left edge
            x1 = 24 + col * 268
            # card top edge
            y1 = 410 + row * 232
            # tag so tapping anywhere on the card opens it
            tag = f"card{index}"
            # dark card with gold trim, rounded
            points = [x1+18, y1, x1+234, y1, x1+252, y1, x1+252, y1+18, x1+252, y1+198, x1+252, y1+216, x1+234, y1+216, x1+18, y1+216, x1, y1+216, x1, y1+198, x1, y1+18, x1, y1]
            # draws the rounded card
            canvas.create_polygon(points, smooth=True, fill="#2a1020", outline=GOLD, width=2, tags=tag)
            # opens this machine's own card picture
            picture = tk.PhotoImage(file=os.path.join(HERE, CARD_PICTURES[name]))
            # shrinks it whole to fit the card
            self.card_pictures[name] = picture
            # picture fills the top of the card
            canvas.create_image(x1+126, y1+76, image=self.card_pictures[name], tags=tag)
            # machine name under the picture
            canvas.create_text(x1+126, y1+182, text=name, fill="white", font=("Georgia", 13, "bold"), width=240, tags=tag)
            # play hint under the name
            canvas.create_text(x1+126, y1+204, text="TAP TO PLAY ♥", fill="#ff9ec4", font=("Arial", 9, "bold"), tags=tag)
            # HOT or NEW badge in the corner
            if name in BADGES:
                # pink badge pill
                canvas.create_oval(x1+196, y1+8, x1+246, y1+34, fill="#e81e6b", outline=GOLD, width=2, tags=tag)
                # badge words
                canvas.create_text(x1+221, y1+21, text=BADGES[name], fill="white", font=("Arial", 10, "bold"), tags=tag)
            # tapping the card opens that machine
            canvas.tag_bind(tag, "<Button-1>", lambda e, g=game_class: g(self))
        # scroll area covers every card
        canvas.configure(scrollregion=(0, 0, 560, 410 + 10 * 232))

# only run this when the file is run directly
if __name__ == "__main__":
    # creates the window and keeps it open for clicks
    Casino().mainloop()
