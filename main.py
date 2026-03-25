import tkinter as tk

def myfunc():
    # print("Hello!\n")
    inch = box1.get()
    # print(inch)
    # 受け取った値に、2.54掛けてセンチ計算
    cm = float(inch) * 2.54
    # print(cm)
    box2.delete(0,tk.END) # 0文字目まで消す　カーソルを一番最後
    box2.insert(tk.END,cm)
    # tk.END＝カーソルを一番後ろに立てて挿入する


t = ("",20,"")
c = "#336699"

root = tk.Tk() #画面型を作る
root.minsize(400,300) #画面サイズ
root.title("インチ計算アプリ")

box1 = tk.Entry(font=t,width=10)
box2 = tk.Entry(font=t,width=10)

text1 = tk.Label(text="インチ",font=t,fg=c)
text2 = tk.Label(text="センチ",font=t,fg=c)

btn = tk.Button(text="↓変換↓",font=t,command=myfunc)

box1.place(x=70,y=20)
text1.place(x=240,y=20)

btn.place(x=140,y=80)

box2.place(x=70,y=150)
text2.place(x=240,y=150)

root.mainloop() #画面消えない