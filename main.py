import tkinter as tk
from tkinter import ttk
import subprocess



def run(cmd: str, dir: tk.StringVar, *arg) -> str:
    if dir.get() == '': return "Diretorio vazio"
    if dir.get()[0] == '~':
        n = dir.get()
        n = "/home/leviks" + n[1:]
        dir.set(n)
    match cmd:
        case 'add':
            try:
                return subprocess.run(["git", "add", "."], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'commit':
            try:
                return subprocess.run(["git", "commit", "-m", arg[0].get()], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'init':
            try:
                return subprocess.run(["git", "init"], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'hub':
            try:
                return subprocess.run(["git", "remote", "add", "origin", arg[0].get()], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'push':
            try:
                return subprocess.run(["git", "push", "-u", "origin", "main"], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'pull':
            try:
                return subprocess.run(["git", "pull", "origin", "main"], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
        case 'fetch':
            try:
                return subprocess.run(["git", "fetch", "origin"], cwd=dir.get(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
            except Exception:
                return "Diretorio invalido"
    return "erro meu"

janela = tk.Tk()
janela.title("janela")
janela.geometry("800x600")

erro = tk.StringVar()
diretorio = tk.StringVar()
commit = tk.StringVar()
ssh = tk.StringVar()

tk.Label(janela, text="Diretorio").pack()
ttk.Entry(janela, textvariable=diretorio, width=40).pack()
tk.Button(janela, text="Init", command=lambda: erro.set(run("init", diretorio))).pack()

tk.Label(janela, text="").pack()

tk.Label(janela, text="SSH github").pack()
ttk.Entry(janela, textvariable=ssh, width=40).pack()
tk.Button(janela, text="Conect", command=lambda: erro.set(run("hub", diretorio, ssh))).pack()

tk.Label(janela, text="").pack()

tk.Button(janela, text="Add .", command=lambda: erro.set(run("add", diretorio))).pack()

tk.Label(janela, text="").pack()

tk.Label(janela, text="Mensagem").pack()
ttk.Entry(janela, textvariable=commit, width=40).pack()
tk.Button(janela, text="Commit", command=lambda: erro.set(run("commit", diretorio, commit))).pack()

tk.Label(janela, text="").pack()

tk.Button(janela, text="Push", command=lambda: erro.set(run("push", diretorio, commit))).pack()
tk.Button(janela, text="Pull", command=lambda: erro.set(run("pull", diretorio, commit))).pack()
tk.Button(janela, text="Fetch", command=lambda: erro.set(run("fetch", diretorio, commit))).pack()

tk.Label(janela, text="").pack()

tk.Label(janela, textvariable=erro).pack()

janela.mainloop()
