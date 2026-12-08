import tkinter as tk
from tkinter import ttk
import subprocess



def run(cmd: str, dir: tk.StringVar, *arg) -> str:
    if dir.get()[0] == '~':
        n = dir.get()
        n = "/home/leviks" + n[1:]
        dir.set(n)
    match cmd:
        case 'add':
            if dir.get() == '': return "Diretorio vazio"
            try:
                return subprocess.run(["git", "add", "."], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'commit':
            if dir.get() == '': return "Diretorio vazio"
            try:
                return subprocess.run(["git", "commit", "-m", arg[0].get()], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'init':
            if dir.get() == '': return "Diretorio vazio"
            try:
                return subprocess.run(["git", "init"], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
    return "erro meu"

janela = tk.Tk()
janela.title("janela")
janela.geometry("800x600")

erro = tk.StringVar()
diretorio = tk.StringVar()
commit = tk.StringVar()

tk.Label(janela, text="Diretorio").pack()
ttk.Entry(janela, textvariable=diretorio, width=40).pack()
tk.Button(janela, text="Init", command=lambda: erro.set(run("init", diretorio))).pack()
tk.Button(janela, text="Add .", command=lambda: erro.set(run("add", diretorio))).pack()
ttk.Entry(janela, textvariable=commit, width=40).pack()
tk.Button(janela, text="Commit", command=lambda: erro.set(run("commit", diretorio, commit))).pack()
tk.Label(janela, textvariable=erro).pack()

janela.mainloop()
