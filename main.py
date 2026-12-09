import tkinter as tk
from tkinter import ttk
import random

class App:
    def __init__(self, root):
        self.root = root; root.title("Big Button Accuracy Tester"); root.geometry("800x620")
        self.size = tk.IntVar(value=90); self.attempts = 0; self.hits = 0
        ttk.Label(root, text="Big Button Accuracy Tester", font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=20, pady=16)
        bar = ttk.Frame(root, padding=12); bar.pack(fill="x")
        ttk.Label(bar, text="Target size").pack(side="left")
        self.size_text = ttk.Label(bar, text="90 px"); self.size_text.pack(side="left", padx=8)
        ttk.Scale(bar, from_=35, to=150, variable=self.size, command=self.resize).pack(side="left", fill="x", expand=True, padx=8)
        ttk.Button(bar, text="New target", command=self.place).pack(side="left")
        self.stats = ttk.Label(root, text="Attempts: 0 | Hits: 0 | Accuracy: 0%", font=("Segoe UI", 11, "bold"))
        self.stats.pack(anchor="w", padx=20, pady=6)
        self.board = tk.Canvas(root, bg="#eef3f8", highlightthickness=1, highlightbackground="#b8c5d3")
        self.board.pack(fill="both", expand=True, padx=20, pady=8); self.board.bind("<Button-1>", self.click)
        ttk.Label(root, text="Attempt log", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)
        self.log = tk.Text(root, height=6, state="disabled", font=("Consolas", 9)); self.log.pack(fill="x", padx=20, pady=(3,14))
        root.after(200, self.place)

    def resize(self, value):
        self.size_text.config(text=f"{int(float(value))} px"); self.place()

    def place(self):
        self.board.delete("all"); self.root.update_idletasks()
        w, h, s = max(400,self.board.winfo_width()), max(250,self.board.winfo_height()), int(self.size.get())
        x = random.randint(8, max(9,w-s-8)); y = random.randint(8,max(9,h-s-8))
        self.bounds = (x,y,x+s,y+s)
        self.board.create_oval(*self.bounds, fill="#2463c5", outline="#17458b", width=3, tags="target")
        self.board.create_text(x+s/2,y+s/2,text="TAP",fill="white",font=("Segoe UI",max(9,s//7),"bold"),tags="target")

    def click(self, event):
        self.attempts += 1; x1,y1,x2,y2 = self.bounds
        hit = x1 <= event.x <= x2 and y1 <= event.y <= y2
        if hit: self.hits += 1; result = "HIT"; self.place()
        else: result = "MISS"
        pct = 100*self.hits/self.attempts
        self.stats.config(text=f"Attempts: {self.attempts} | Hits: {self.hits} | Accuracy: {pct:.1f}%")
        self.log.config(state="normal"); self.log.insert("end",f"{self.attempts:03d}  {result}  target={int(self.size.get())} px  point=({event.x},{event.y})\\n")
        self.log.see("end"); self.log.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
