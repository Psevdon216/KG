import tkinter as tk
from PIL import Image, ImageTk
from model import Scene
from renderer import Renderer, WIDTH, HEIGHT
WIN_W = 800
WIN_H = 800
STEP_T = 0.02
STEP_Z = 0.05
STEP_ANGLE = 0.1
class App:
    def __init__(self, obj_path):
        self.root = tk.Tk()
        self.root.title("3D Рендер")
        self.root.geometry(f"{WIN_W}x{WIN_H}")
        self.scene = Scene(obj_path)
        self.renderer = Renderer(WIDTH, HEIGHT)
        self.tk_img = None
        self.label = tk.Label(self.root, bg="black")
        self.label.pack(fill=tk.BOTH, expand=True)
        self.redraw()
        self.root.bind("<Configure>", self._refit)
        self.root.bind("<Key>", self.on_key)
    def redraw(self):
        raw_img = self.renderer.render(self.scene)
        self.pil_img = Image.fromarray(raw_img)
        win_w = self.root.winfo_width()
        win_h = self.root.winfo_height()
        orig_w, orig_h = self.pil_img.size
        k = min(win_w / orig_w, win_h / orig_h)
        new_w = max(1, int(orig_w * k))
        new_h = max(1, int(orig_h * k))
        resized = self.pil_img.resize((new_w, new_h))
        self.tk_img = ImageTk.PhotoImage(resized)
        self.label.config(image=self.tk_img)
    def _refit(self, event):
        win_w = self.root.winfo_width()
        win_h = self.root.winfo_height()
        orig_w, orig_h = self.pil_img.size
        k = min(win_w / orig_w, win_h / orig_h)
        new_w = max(1, int(orig_w * k))
        new_h = max(1, int(orig_h * k))
        resized = self.pil_img.resize((new_w, new_h))
        self.tk_img = ImageTk.PhotoImage(resized)
        self.label.config(image=self.tk_img)
    def on_key(self, event):
        if event.keysym == "space":
            self.pil_img.save("image.png")
            print("saved")
            return "break"
        elif event.keysym == "a":
            self.renderer.tx -= STEP_T
        elif event.keysym == "d":
            self.renderer.tx += STEP_T
        elif event.keysym == "w":
            self.renderer.ty += STEP_T
        elif event.keysym == "s":
            self.renderer.ty -= STEP_T
        elif event.keysym == "z":
            self.renderer.tz -= STEP_Z
        elif event.keysym == "x":
            self.renderer.tz += STEP_Z
        elif event.keysym == "Left":
            self.renderer.beta -= STEP_ANGLE
        elif event.keysym == "Right":
            self.renderer.beta += STEP_ANGLE
        elif event.keysym == "p":
            self.renderer.perspective = not self.renderer.perspective
        else:
            return
        self.redraw()
    def run(self):
        self.root.mainloop()
if __name__ == "__main__":
    app = App("model.obj")
    app.run()