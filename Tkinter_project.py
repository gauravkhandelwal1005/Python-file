import tkinter as tk
import random

window = tk.Tk()
window.title("Guess the Number")
window.geometry("300x200")

question = "Guess a number from 1 to 100"
info = tk.Label(window, text=question)
info.pack(pady=10)

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text="Guess")
button.pack(pady=10)

result = tk.Label(window)
result.pack()

window.mainloop()
