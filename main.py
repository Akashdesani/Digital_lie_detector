
import tkinter as tk
from tkinter import messagebox
from voice_record import record_audio
from stress_analyzer import analyze_audio

def start_test():
    filename = "recorded_voice.wav"
    record_audio(filename)
    result, score = analyze_audio(filename)
    messagebox.showinfo("Lie Detector Result", f"Prediction: {result}\nStress Score: {score:.2f}")

app = tk.Tk()
app.title("AI Voice Lie Detector")
app.geometry("400x250")

title = tk.Label(app, text="Digital Lie Detector", font=("Arial", 18, "bold"))
title.pack(pady=20)

btn = tk.Button(app, text="Start Voice Test", command=start_test, height=2, width=20)
btn.pack(pady=20)

app.mainloop()
