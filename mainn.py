import tkinter as tk 
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from PIL import Image, ImageTk

import numpy as np

from sklearn.metrics import classification_report

data=pd.read_excel("iris_dataset.xlsx")
train,test=train_test_split(data,test_size=0.2)
train.to_excel("train.xlsx",index=False)
test.to_excel("test.xlsx",index=False)
x=train[["SepalLengthCm"	,"SepalWidthCm",	"PetalLengthCm",	"PetalWidthCm",]]
y=train["Species"]

maghz=LogisticRegression()
maghz.fit(x,y)

def click():
    global img
    t=float(e1.get())
    h=float(e2.get())
    l=float(e3.get())
    c=float(e4.get())
    pred=maghz.predict(np.array([t,h,l,c]).reshape((1,-1)))[0]
    if pred== "setosa":
        img=ImageTk.PhotoImage(Image.open("1.jpg").resize((100,100)))
        l6=tk.Label(image=img).place(x=300,y=400,anchor="center")

    if pred=="virginica":
        img=ImageTk.PhotoImage(Image.open("2.jpg").resize((100,100)))
        l6=tk.Label(image=img).place(x=300,y=400,anchor="center")


    else:
        img=ImageTk.PhotoImage(Image.open("0.jpg").resize((100,100)))
        l6=tk.Label(image=img).place(x=300,y=400,anchor="center")


screen=tk.Tk()
screen.geometry("400x600")
screen.config(bg="#960020")

e1=tk.Entry()
e1.place(x=175,y=100,anchor="center")
l1=tk.Label(text="SepalLengthCm",bg="#FFD900").place(x=50,y=100,anchor="center")


e2=tk.Entry()
e2.place(x=175,y=150,anchor="center")
l2=tk.Label(text="SepalWidthCm",bg="#2BFF00").place(x=50,y=150,anchor="center")


e3=tk.Entry()
e3.place(x=175,y=200,anchor="center")
l3=tk.Label(text="PetalLengthCm",bg="#E100FF").place(x=50,y=200,anchor="center")


e4=tk.Entry()
e4.place(x=175,y=250,anchor="center")
l3=tk.Label(text="PetalWidthCm",bg="#006633").place(x=50,y=250,anchor="center")




b=tk.Button(text="click here",bg="#FFFFFF",command=click).place(x=180,y=320,anchor="center")


















































































screen.mainloop()