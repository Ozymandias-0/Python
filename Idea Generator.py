import random
import tkinter as tk
import customtkinter as ctk
from PIL import Image, ImageDraw, ImageColor, ImageTk

# ------------------------------------------------------------
# Settings
# ------------------------------------------------------------
BOXES = [
    ("Word Theme",  ["Connection", "Isolation", "Growth", "Decay", "Loop", "Sacrifice", "Discovery", "Mutation", "Duality", "Minimalism", "Beneath", "Combine", "Escape", "Shapeshift", "Rewind", "Unstable", "Indirect", "Joined", "Delay", "Shift", "Alone", "Together", "Lost", "Broken", "Fragile", "Chaos", "Calm", "Forgotten", "Trapped", "Free", "Cycles", "Waves", "Dimensions", "Parallel", "Reversed", "Simultaneous", "Ancient", "Future", "Moment", "Infinite", "Roots", "Flow", "Storm", "Shadows", "Light", "Gravity", "Temperature", "Seasons", "Ecosystem", "Void", "Evolution", "Corruption", "Restoration", "Transmission", "Adaptation", "Metamorphosis", "Dissolution", "Fusion", "Division", "Rebirth", "Backwards", "Inside-Out", "Upside-Down", "Mirrors", "Echoes", "Glitch", "Random", "Recursive", "Asymmetry", "Scarce", "Abundance", "Exchange", "Harvest", "Consume", "Generate", "Waste", "Recycle", "Waste", "Share", "Steal", "Boundaries", "Illusion", "Companion", "Sacrifice", "Stronger-Together", "Tiny-World", "Overwhelming", "Repair", "Extinction", "Beginning"]),
    ("Twist", ["One-Button", "Ten-Seconds", "Dual-Purpose", "Chain-Reaction", "Limited-Space", "No-Combat", "Consequences", "Momentum", "Scale", "Perspective", "One Jump", "No Stopping", "Backwards Only", "Gravity Shifts", "Slippery", "Bouncing", "Delayed Input", "Health Timer", "Bullets Heal", "Death Currency", "Light Limited", "Sound-Based", "Sound Costs", "Color Drains", "Time Shrinks", "Ammo Ages", "Energy", "Breath Meter", "Mouse Only", "Keys Rotate", "Controls Decay", "Randomly Inverted", "Blind mode", "Sound Only", "Indirect Control", "Magnet Hands", "Sticky Keys", "Friendly Fire", "Damage Spreads", "Pain is Shared", "Bullets Return", "Melee Only", "Reflected Damage", "Healing Hurts", "Contact Damage", "Explosive Touch", "Time Stops", "Rewind Only", "Age Rapidly", "Pause Limited", "Turn Based", "Time Zones", "Bullet Time", "Size Shifting", "Portal Loops", "Wraparound World", "Shrinking Arena", "Expanding Hitbox", "Heavy Air", "Magnetic Floors", "Rubber Physics", "Liquid Movement", "One Color", "Darkness Spreads", "Zoom Locked", "Split Vision", "Fog Everywhere", "Pixel Perfect", "Realistic Images", "Lose Upgrades", "Reverse Progression", "Temporary Powerups", "Cursed Items", "Heavy Inventory", "Melting Points", "Expiring Currency", "Random Rewards", "Random Effects", "Permadeath", "Destructible Only", "No Platforms", "Sliding Only", "Opposite Day", "Dice Decides", "Memory Limited", "One Level", "No UI", "Health is Ammo", "The Level is Alive", "Electricity", "Leave Things Behind", "Ten Seconds", "You are the Bullet", "Genre Swap", "Kill to Heal", "One Room", "Rules Change", "No Text", "Your Past Self"]),
    ("Time",  ["2 Weeks", "1 Month", "3 Months", "1 Week", "4 Days"]),
]

# Vibrant theme
PURPLE_TOP = "#5A2BD4"
PURPLE_BOTTOM = "#9B5CFF"

DARK_RED_TOP = "#7A001C"
DARK_RED_BOTTOM = "#D00036"

BG_DARK = "#1e1e1e"  # Canvas background (dark appearance mode)
TEXT_FONT = ("Segoe UI", 18, "bold")
TITLE_FONT = ("Segoe UI", 14, "bold")
BTN_FONT = ("Segoe UI", 16, "bold")

# ------------------------------------------------------------
# Helpers for gradient + color math
# ------------------------------------------------------------
def rgb(c):
    # Accept "#RRGGBB" strings OR (r,g,b)/(r,g,b,a) tuples
    if isinstance(c, str):
        from PIL import ImageColor
        return ImageColor.getrgb(c)
    if isinstance(c, (tuple, list)):
        if len(c) == 4:
            return tuple(int(c[0])), int(c[1]), int(c[2])
        if len(c) == 3:
            return tuple(int(x) for x in c)
    raise ValueError(f"Unsupported color format: {c!r}")

def clamp(x, lo=0, hi=255):
    return max(lo, min(hi, int(x)))

def lerp(a, b, t):
    return tuple(clamp(a[i] + (b[i] - a[i]) * t) for i in range(3))

def blend(c, target, amt):
    return lerp(c, target, amt)

def lighten(c, amt):  # amt in [0,1]
    return blend(c, (255, 255, 255), amt)

def darken(c, amt):   # amt in [0,1]
    return blend(c, (0, 0, 0), amt)

def ease_out_cubic(x):
    return 1 - (1 - x) ** 3

def rounded_vertical_gradient(
    w, h,
    top_color, bottom_color,
    radius=18,
    border=1,
    border_rgba=(255, 255, 255, 72),
    bottom_highlight_frac=0.28,
    bottom_highlight_strength=0.20,
):
    """
    Create an RGBA image with:
    - vertical gradient from top_color -> bottom_color
    - subtle bottom highlight (lighter towards the bottom)
    - rounded corners
    - optional border
    """
    top = rgb(top_color)
    bottom = rgb(bottom_color)

    grad = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(grad)

    cutoff = int(h * (1 - bottom_highlight_frac))
    for y in range(h):
        t = y / max(h - 1, 1)
        col = lerp(top, bottom, t)
        if y >= cutoff:
            # Increase brightness toward the bottom
            ht = (y - cutoff) / max(h - cutoff, 1)
            fac = bottom_highlight_strength * ease_out_cubic(ht)
            col = lighten(col, fac)
        draw.line([(0, y), (w, y)], fill=(*col, 255), width=1)

    # Rounded mask
    mask = Image.new("L", (w, h), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(grad, (0, 0), mask)

    # Border on top
    if border and border_rgba is not None:
        bdraw = ImageDraw.Draw(out)
        bdraw.rounded_rectangle(
            (0.5, 0.5, w - 0.5, h - 0.5),
            radius=radius,
            outline=border_rgba,
            width=border
        )
    return out

def adjust_pair(top_hex, bottom_hex, lighten_amt=0.0, darken_amt=0.0):
    t = rgb(top_hex)
    b = rgb(bottom_hex)
    if lighten_amt > 0:
        t = lighten(t, lighten_amt)
        b = lighten(b, lighten_amt)
    if darken_amt > 0:
        t = darken(t, darken_amt)
        b = darken(b, darken_amt)
    # back to hex-like rgb tuple (Pillow accepts tuples)
    return (t, b)

# ------------------------------------------------------------
# UI Components (Gradient Card + Gradient Button)
# ------------------------------------------------------------
class GradientCard(ctk.CTkFrame):
    def __init__(self, master, title, w=240, h=180,
                 top=PURPLE_TOP, bottom=PURPLE_BOTTOM, radius=18):
        super().__init__(master, fg_color="transparent", width=w, height=h)
        self.w, self.h = w, h
        self.top = top
        self.bottom = bottom
        self.radius = radius

        # Let the canvas fill the frame
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(self, bd=0, highlightthickness=0, bg=BG_DARK)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.canvas.config(width=w, height=h)

        # Generate background image
        self.bg_img = rounded_vertical_gradient(
            w, h, self.top, self.bottom, radius=self.radius,
            border=1, border_rgba=(255, 255, 255, 60),
            bottom_highlight_frac=0.30, bottom_highlight_strength=0.22
        )
        self.bg_photo = ImageTk.PhotoImage(self.bg_img)
        self.bg_item = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Title and main word
        self.title_item = self.canvas.create_text(
            self.w // 2, 26, text=title, font=TITLE_FONT, fill="#FFFFFF", anchor="n"
        )
        self.word_item = self.canvas.create_text(
            self.w // 2, self.h // 2 + 8, text="—", font=TEXT_FONT, fill="#FFFFFF", anchor="c"
        )

    def set_word(self, word):
        self.canvas.itemconfigure(self.word_item, text=word)


class GradientButton(ctk.CTkFrame):
    def __init__(self, master, text, command,
                 w=360, h=50, top=DARK_RED_TOP, bottom=DARK_RED_BOTTOM, radius=20):
        super().__init__(master, fg_color="transparent", width=w, height=h)
        self.command = command
        self.w, self.h = w, h
        self.radius = radius

        # Let the canvas fill the frame
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(self, bd=0, highlightthickness=0, bg=BG_DARK, cursor="hand2")
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.canvas.config(width=w, height=h)

        # Pre-render states
        self.normal_img = rounded_vertical_gradient(
            w, h, top, bottom, radius=radius,
            border=1, border_rgba=(255, 255, 255, 64),
            bottom_highlight_frac=0.30, bottom_highlight_strength=0.20
        )
        hover_top, hover_bottom = adjust_pair(top, bottom, lighten_amt=0.06)
        self.hover_img = rounded_vertical_gradient(
            w, h, hover_top, hover_bottom, radius=radius,
            border=1, border_rgba=(255, 255, 255, 80),
            bottom_highlight_frac=0.34, bottom_highlight_strength=0.26
        )
        press_top, press_bottom = adjust_pair(top, bottom, darken_amt=0.07)
        self.press_img = rounded_vertical_gradient(
            w, h, press_top, press_bottom, radius=radius,
            border=1, border_rgba=(255, 255, 255, 80),
            bottom_highlight_frac=0.28, bottom_highlight_strength=0.18
        )

        self._photo_normal = ImageTk.PhotoImage(self.normal_img)
        self._photo_hover = ImageTk.PhotoImage(self.hover_img)
        self._photo_press = ImageTk.PhotoImage(self.press_img)

        self.bg_item = self.canvas.create_image(0, 0, image=self._photo_normal, anchor="nw")
        self.text_item = self.canvas.create_text(self.w // 2, self.h // 2, text=text, font=BTN_FONT, fill="#FFFFFF")

        # Events
        self.canvas.bind("<Enter>", self._on_enter)
        self.canvas.bind("<Leave>", self._on_leave)
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)

    def _on_enter(self, _): self.canvas.itemconfigure(self.bg_item, image=self._photo_hover)
    def _on_leave(self, _): self.canvas.itemconfigure(self.bg_item, image=self._photo_normal)
    def _on_press(self, _): self.canvas.itemconfigure(self.bg_item, image=self._photo_press)
    def _on_release(self, e):
        if 0 <= e.x <= self.w and 0 <= e.y <= self.h and callable(self.command):
            self.command()
        self.canvas.itemconfigure(self.bg_item,
            image=self._photo_hover if (0 <= e.x <= self.w and 0 <= e.y <= self.h) else self._photo_normal)
        
# ------------------------------------------------------------
# App
# ------------------------------------------------------------
ctk.set_appearance_mode("dark")  # consistent dark background for vibrancy
ctk.set_default_color_theme("dark-blue")  # not critical; canvas handles main visuals

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Game Idea Generator")
        self.geometry("860x360")

        # Layout
        for c in range(3):
            self.grid_columnconfigure(c, weight=1, uniform="col")
        self.grid_rowconfigure(0, weight=1)

        self.cards = {}
        self._build_cards()
        self._build_button()

        # Keyboard shortcuts
        self.bind("<Return>", lambda e: self.randomize_all())
        self.bind("<space>", lambda e: self.randomize_all())

        # Initial values
        self.randomize_all()

    def _build_cards(self):
        for col, (name, words) in enumerate(BOXES):
            card = GradientCard(self, name, w=260, h=190,
                                top=PURPLE_TOP, bottom=PURPLE_BOTTOM, radius=18)
            card.grid(row=0, column=col, padx=14, pady=(16, 8), sticky="n")
            self.cards[name] = (card, words)

    def _build_button(self):
        btn = GradientButton(self, "🎲 Randomize All",
                             command=self.randomize_all,
                             w=360, h=52,
                             top=DARK_RED_TOP, bottom=DARK_RED_BOTTOM, radius=22)
        btn.grid(row=1, column=0, columnspan=3, pady=(4, 16))
        self.random_btn = btn

    def randomize_all(self):
        for name, (card, words) in self.cards.items():
            card.set_word(random.choice(words))

if __name__ == "__main__":
    app = App()
    app.mainloop()