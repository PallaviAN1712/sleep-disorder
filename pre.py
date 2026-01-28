# sleep_gui.py

import tkinter as tk
from tkinter import ttk, messagebox
import csv
import math
import random

# ==== Load and prepare data ====

def load_dataset(filename):
    data = []
    with open(filename, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if len(row) < 10: continue
            try:
                gender = 1 if row[0].strip().lower()=="male" else 0
                age = float(row[1])
                sleep_dur = float(row[2])
                quality = float(row[3])
                stress = float(row[4])
                activity = float(row[5])
                bmi_map = {"underweight":0,"normal":1,"overweight":2,"obese":3}
                bmi = bmi_map.get(row[6].strip().lower(),1)
                hr = float(row[7]); steps = float(row[8])
                label = row[9].strip().lower()
                data.append(([gender, age, sleep_dur, quality, stress, activity, bmi, hr, steps], label))
            except:
                continue
    return data

dataset = load_dataset("sleep_data.csv")
random.shuffle(dataset)
train_set = dataset[:int(0.7*len(dataset))]

def euclidean(a,b):
    return math.sqrt(sum((a[i]-b[i])**2 for i in range(len(a))))

def knn_predict(train, test_row, k=5):
    dist = [(euclidean(f, test_row), label) for f,label in train]
    dist.sort(key=lambda x: x[0])
    neighbors = dist[:k]
    votes = {}
    for _,lab in neighbors:
        votes[lab] = votes.get(lab,0)+1
    return max(votes, key=votes.get)

# ==== Tkinter GUI ====

root = tk.Tk()
root.title("Sleep Disorder Prediction")

fields = [
    ("Gender (male/female)", tk.StringVar()),
    ("Age", tk.StringVar()),
    ("Sleep Duration (hrs)", tk.StringVar()),
    ("Quality of Sleep (1-10)", tk.StringVar()),
    ("Stress Level (1-10)", tk.StringVar()),
    ("Physical Activity (min/day)", tk.StringVar()),
    ("BMI Category (underweight/normal/overweight/obese)", tk.StringVar()),
    ("Heart Rate (bpm)", tk.StringVar()),
    ("Daily Steps", tk.StringVar()),
]

for i,(label,var) in enumerate(fields):
    tk.Label(root, text=label).grid(row=i, column=0, padx=5, pady=5, sticky="w")
    tk.Entry(root, textvariable=var).grid(row=i, column=1, padx=5, pady=5)

def on_predict():
    try:
        g = fields[0][1].get().strip().lower()
        gender_val = 1 if g=="male" else 0
        vals = [
            gender_val,
            float(fields[1][1].get()),
            float(fields[2][1].get()),
            float(fields[3][1].get()),
            float(fields[4][1].get()),
            float(fields[5][1].get()),
            {"underweight":0,"normal":1,"overweight":2,"obese":3}.get(fields[6][1].get().strip().lower(),1),
            float(fields[7][1].get()),
            float(fields[8][1].get())
        ]
        pred = knn_predict(train_set, vals, k=5)
        messagebox.showinfo("Prediction Result", f"Predicted Sleep Disorder: {pred.title()}")
    except:
        messagebox.showerror("Error", "Please enter valid numbers for all fields.")

tk.Button(root, text="Predict", command=on_predict).grid(row=len(fields), column=0, columnspan=2, pady=10)

root.mainloop()
