# brings in Tkinter, Python's window toolkit, short name tk
import tkinter as tk
# brings in os, for finding files next to this one
import os
# brings in subprocess, for opening the casino and 777 files
import subprocess
# brings in sys, for using this same Python to open them

import sys
# brings in webbrowser, for opening the Wilson website
import webbrowser

# dark green Christmas background
GREEN = "#0d2818"
# gold color for headings and trim
GOLD = "#f6c453"
# cream color for body text
CREAM = "#fff3df"
# folder this file lives in, with every gift file beside it
HERE = os.path.dirname(os.path.abspath(__file__))
# Wilson Residential Services website address
WILSON_SITE = "https://wilson-residential-services.github.io/"

# builds the Merry Christmas unwrapping window
class MerryChristmasDaddy(tk.Tk):
    # setup that runs once when it opens
    def __init__(self):
        # lets Tkinter do its own setup first
        super().__init__()
        # name in the window title bar
        self.title("Merry Christmas Daddy")
        # paints the window dark green
        self.configure(bg=GREEN)
        # window size, phone-shaped
        self.geometry("560x820")
        # gifts opened so far, in order
        self.opened = 0
        # scrolling page, gifts stacked down it
        canvas = tk.Canvas(self, bg=GREEN, highlightthickness=0, width=560, height=820)
        # scrollbar on the right
        scrollbar = tk.Scrollbar(self, orient="vertical", command=canvas.yview)
        # page frame inside the canvas
        inner = tk.Frame(canvas, bg=GREEN)
        # inner frame grows with the page
        inner.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
        # puts the page in the canvas
        canvas.create_window((280, 0), window=inner, anchor="n")
        # canvas follows the scrollbar
        canvas.configure(yscrollcommand=scrollbar.set)
        # canvas fills the window
        canvas.pack(side="left", fill="both", expand=True)
        # scrollbar beside it
        scrollbar.pack(side="right", fill="y")
        # mouse wheel scrolls the page
        canvas.bind_all("<MouseWheel>", lambda event: canvas.yview_scroll(-event.delta // 120, "units"))
        # small gold line at the top
        tk.Label(inner, text="DECEMBER 25 · FOR MY FAVORITE PERSON", bg=GREEN, fg=GOLD, font=("Georgia", 11, "bold")).pack(pady=(22, 6))
        # big gold title
        tk.Label(inner, text="Merry Christmas,\nDaddy", bg=GREEN, fg=GOLD, font=("Georgia", 40, "bold")).pack()
        # script line under the title
        tk.Label(inner, text="Good morning, Daddy Claus. Your JellyBean has been busy...", bg=GREEN, fg=CREAM, font=("Georgia", 13, "italic"), wraplength=480).pack(pady=10)
        # loads the couple picture from assets
        self.couple = tk.PhotoImage(file=os.path.join(HERE, "assets", "theme", "couple-arch.png"))
        # arch picture, gold edge, no square frame
        tk.Label(inner, image=self.couple, bg=GREEN, bd=0).pack()
        # caption under the picture
        tk.Label(inner, text="Daddy Claus and his More-Naughty-Than-Nice girl. Ho ho ho.", bg=GREEN, fg=CREAM, font=("Georgia", 12, "italic"), wraplength=480).pack(pady=10)
        # instructions, tap in order
        tk.Label(inner, text="I wrapped you three gifts, Daddy. Tap each box to unwrap it — in order, one at a time. No peeking ahead. The last one is the big one.", bg=GREEN, fg=CREAM, font=("Georgia", 13), wraplength=480).pack(pady=6)
        # gifts stacked one under another, like the approved page
        labels = ["GIFT ONE", "GIFT TWO", "GIFT THREE · THE BIG ONE"]
        # tap hints under each gift
        hints = ["TAP TO UNWRAP", "Unwrap Gift One first...", "Save this one for last..."]
        # the three gift buttons
        self.gifts = []
        # gift pictures kept alive
        self.gift_pictures = []
        # builds each gift, stacked vertical
        for i in range(3):
            # gift label above the box
            tk.Label(inner, text=labels[i], bg=GREEN, fg=GOLD, font=("Georgia", 11, "bold")).pack(pady=(16, 4))
            # gift box drawn in code to the approved design: lid, body, ribbon, bow
            box = tk.Canvas(inner, width=400, height=400, bg=GREEN, highlightthickness=0)
            # wrap colors: red gold dots, pink white dots, green gold stripes
            base, dot = [("#8f1030", "#e8c46a"), ("#c2185b", "#ffffff"), ("#0c3d2a", "#e8c46a")][i]
            # locked gifts dimmed until their turn
            if i > 0:
                # darker wrap for locked gifts
                base = "#5c2438" if i == 1 else "#173d2c"
            # box body, narrower than the lid
            box.create_polygon([50,140,350,140,366,140,366,156,366,384,366,400,350,400,50,400,34,400,34,384,34,156,34,140], smooth=True, fill=base, outline="")
            # depth shading: light at top of body, dark at bottom
            for shade_y in range(140, 400, 10):
                # darker as it goes down
                level = int(70 * (shade_y - 140) / 260)
                # one shade band
                box.create_rectangle(34, shade_y, 366, shade_y + 10, fill=f"#{level:02x}{level//3:02x}{level//3:02x}", outline="", stipple="gray25")
            # pattern on the body
            if i < 2:
                # scattered polka dots
                for row_y in range(165, 390, 52):
                    # dots across
                    for dot_x in range(60, 350, 58):
                        # one dot
                        box.create_oval(dot_x, row_y, dot_x+14, row_y+14, fill=dot, outline="")
            else:
                # diagonal gold stripes
                for stripe_x in range(-220, 400, 56):
                    # one stripe
                    box.create_polygon([max(34,stripe_x),400,min(366,stripe_x+14),400,min(366,stripe_x+104),140,max(34,stripe_x+90),140], fill="#2e7d52", outline="")
            # gold ribbon down the center of the body
            box.create_rectangle(178, 140, 222, 400, fill=GOLD, outline="")
            # lid, wider than the body
            box.create_polygon([26,86,374,86,392,86,392,104,392,140,392,158,374,158,26,158,8,158,8,140,8,104,8,86], smooth=True, fill=base, outline="")
            # lid top shine
            box.create_rectangle(8, 86, 392, 104, fill="#ffffff", outline="", stipple="gray12")
            # lid bottom shadow
            box.create_rectangle(8, 140, 392, 158, fill="#000000", outline="", stipple="gray25")
            # ribbon over the lid
            box.create_rectangle(178, 86, 222, 158, fill=GOLD, outline="")
            # bow left loop
            box.create_oval(118, 18, 202, 88, fill=GOLD, outline="#c47f1d", width=2)
            # bow right loop
            box.create_oval(198, 18, 282, 88, fill=GOLD, outline="#c47f1d", width=2)
            # bow shading
            box.create_oval(132, 30, 190, 72, fill="#c47f1d", outline="", stipple="gray25")
            # right bow shading
            box.create_oval(214, 30, 270, 72, fill="#c47f1d", outline="", stipple="gray25")
            # bow knot
            box.create_oval(186, 44, 214, 74, fill="#fff8e6", outline="#c47f1d", width=2)
            # tap opens the gift
            box.bind("<Button-1>", lambda event, n=i: self.unwrap(n))
            # puts the gift in the window
            box.pack()
            # cream For Daddy tag under the box
            tk.Label(inner, text=" For Daddy ♥ ", bg="#fff3df", fg="#3d1230", font=("Georgia", 13, "italic", "bold")).pack(pady=4)
            # tap hint under the tag
            tk.Label(inner, text=hints[i], bg=GREEN, fg=CREAM, font=("Georgia", 11, "italic")).pack()
            # remembers the box
            self.gifts.append(box)
        # message line under the gifts
        self.msg = tk.Label(inner, text="Unwrap Gift One first...", bg=GREEN, fg=GOLD, font=("Georgia", 14, "italic"), wraplength=480)
        # puts the message line in the window
        self.msg.pack(pady=12)
        # footer line
        tk.Label(inner, text="Made with love, just for Daddy · Christmas 2026", bg=GREEN, fg=CREAM, font=("Georgia", 11, "italic")).pack(side="bottom", pady=16)

    # opens one of the gift files beside this one
    def open_gift_file(self, filename):
        # full path to the gift file in this same folder
        path = os.path.join(HERE, filename)
        # runs it with this same Python, its own window
        subprocess.Popen([sys.executable, path])

    # runs when Daddy taps a gift box
    def unwrap(self, number):
        # gifts open in order only
        if number != self.opened:
            # tells him which one comes next
            self.msg.config(text="No peeking ahead, Daddy. In order, one at a time.")
            return
        # marks this gift opened
        self.opened += 1
        # box shows opened
        self.gifts[number].config(text="♥\nOpened", state="disabled")
        # first gift opens the casino
        if number == 0:
            # message naming the gift
            self.msg.config(text="Gift One: Daddy Casino — here is a little game created just for you, with love from a very special Jelly.")
            # opens daddy_casino.py, the lobby with all nineteen machines
            self.open_gift_file("daddy_casino.py")
        # second gift opens Lucky 777
        elif number == 1:
            # message naming the gift
            self.msg.config(text="Gift Two: Daddy's Lucky 777 — your lucky machine, Daddy.")
            # opens lucky_777.py
            self.open_gift_file("lucky_777.py")
        # third gift opens the Wilson website
        else:
            # message naming the gift
            self.msg.config(text="Gift Three, the big one: Wilson Residential Services — your business website, live for the world. Merry Christmas, Daddy. I love you.")
            # opens the website in the browser
            webbrowser.open(WILSON_SITE)

# only run this when the file is run directly
if __name__ == "__main__":
    # creates the window and keeps it open for taps
    MerryChristmasDaddy().mainloop()
