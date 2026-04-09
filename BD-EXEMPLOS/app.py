import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

BASE_DIR = os.path.dirname(__file__)
DB_DIR = os.path.join(BASE_DIR, "banco_dados")

clientes_file = os.path.join(DB_DIR, "clientes.csv")
pedidos_file = os.path.join(DB_DIR, "pedidos.csv")
pagamentos_file = os.path.join(DB_DIR, "pagamentos.csv")


def proximo_id(arquivo, coluna):
    with open(arquivo, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        ids = [int(row[coluna]) for row in reader if row[coluna].isdigit()]
    return max(ids)+1 if ids else 1


def atualizar_clientes():
    lista = []
    with open(clientes_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            lista.append(f"{r['id_cliente']} - {r['nome']}")
    combo_cliente["values"] = lista
    combo_cliente_consulta["values"] = lista


def atualizar_pedidos():
    lista = []
    with open(pedidos_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            lista.append(f"{r['id_pedido']} - {r['produto']}")
    combo_pedido["values"] = lista
    combo_pedido_consulta["values"] = lista


def salvar_cliente():

    nome = entry_nome.get()
    email = entry_email.get()

    if not nome or not email:
        messagebox.showwarning("Aviso","Preencha todos os campos")
        return

    cid = proximo_id(clientes_file,"id_cliente")

    with open(clientes_file,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow([cid,nome,email])

    entry_nome.delete(0,tk.END)
    entry_email.delete(0,tk.END)

    atualizar_clientes()

    messagebox.showinfo("Sucesso","Cliente cadastrado!")


def salvar_pedido():

    cliente = combo_cliente.get()
    produto = entry_produto.get()
    valor = entry_valor.get()

    if not cliente:
        messagebox.showwarning("Aviso","Selecione um cliente")
        return

    cid = cliente.split(" - ")[0]
    pid = proximo_id(pedidos_file,"id_pedido")

    with open(pedidos_file,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow([pid,cid,produto,valor])

    entry_produto.delete(0,tk.END)
    entry_valor.delete(0,tk.END)

    atualizar_pedidos()

    messagebox.showinfo("Sucesso","Pedido registrado!")


def salvar_pagamento():

    pedido = combo_pedido.get()
    forma = combo_pagamento.get()

    if not pedido:
        messagebox.showwarning("Aviso","Selecione um pedido")
        return

    pid = pedido.split(" - ")[0]
    pgid = proximo_id(pagamentos_file,"id_pagamento")

    with open(pagamentos_file,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow([pgid,pid,forma])

    messagebox.showinfo("Sucesso","Pagamento registrado!")


def limpar():
    resultado.delete("1.0",tk.END)


def mostrar_tudo():

    limpar()

    resultado.insert(tk.END,"CLIENTES\n")

    with open(clientes_file,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            resultado.insert(tk.END,f"{r['id_cliente']} | {r['nome']} | {r['email']}\n")

    resultado.insert(tk.END,"\nPEDIDOS\n")

    with open(pedidos_file,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            resultado.insert(tk.END,f"{r['id_pedido']} | Cliente {r['id_cliente']} | {r['produto']} | {r['valor']}\n")

    resultado.insert(tk.END,"\nPAGAMENTOS\n")

    with open(pagamentos_file,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            resultado.insert(tk.END,f"{r['id_pagamento']} | Pedido {r['id_pedido']} | {r['forma_pagamento']}\n")


def consultar_pedidos_cliente():

    limpar()

    cliente = combo_cliente_consulta.get()

    if not cliente:
        return

    cid = cliente.split(" - ")[0]

    resultado.insert(tk.END,"PEDIDOS DO CLIENTE\n\n")

    with open(pedidos_file,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["id_cliente"] == cid:
                resultado.insert(tk.END,f"Pedido {r['id_pedido']} | {r['produto']} | R$ {r['valor']}\n")


def consultar_pagamento_pedido():

    limpar()

    pedido = combo_pedido_consulta.get()

    if not pedido:
        return

    pid = pedido.split(" - ")[0]

    resultado.insert(tk.END,"FORMA DE PAGAMENTO\n\n")

    with open(pagamentos_file,newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["id_pedido"] == pid:
                resultado.insert(tk.END,f"Pedido {pid} pago com {r['forma_pagamento']}\n")


def encerrar():
    janela.destroy()


janela = tk.Tk()
janela.title("EXEMPLO DE BANCO DE DADOS")
janela.geometry("820x650")
janela.configure(bg="#f2f2f2")


titulo = tk.Label(
    janela,
    text="EXEMPLO DE BANCO DE DADOS",
    font=("Arial",18,"bold"),
    bg="#f2f2f2"
)
titulo.pack(pady=10)


frame_cadastro = tk.LabelFrame(janela,text="Cadastro",padx=10,pady=10)
frame_cadastro.pack(pady=10)


tk.Label(frame_cadastro,text="Nome").grid(row=0,column=0)
entry_nome = tk.Entry(frame_cadastro,width=25)
entry_nome.grid(row=0,column=1)

tk.Label(frame_cadastro,text="Email").grid(row=1,column=0)
entry_email = tk.Entry(frame_cadastro,width=25)
entry_email.grid(row=1,column=1)

tk.Button(frame_cadastro,text="Salvar Cliente",width=18,command=salvar_cliente).grid(row=2,column=1,pady=5)


tk.Label(frame_cadastro,text="Cliente").grid(row=3,column=0)
combo_cliente = ttk.Combobox(frame_cadastro,width=22,state="readonly")
combo_cliente.grid(row=3,column=1)

tk.Label(frame_cadastro,text="Produto").grid(row=4,column=0)
entry_produto = tk.Entry(frame_cadastro,width=25)
entry_produto.grid(row=4,column=1)

tk.Label(frame_cadastro,text="Valor").grid(row=5,column=0)
entry_valor = tk.Entry(frame_cadastro,width=25)
entry_valor.grid(row=5,column=1)

tk.Button(frame_cadastro,text="Salvar Pedido",width=18,command=salvar_pedido).grid(row=6,column=1,pady=5)


tk.Label(frame_cadastro,text="Pedido").grid(row=7,column=0)
combo_pedido = ttk.Combobox(frame_cadastro,width=22,state="readonly")
combo_pedido.grid(row=7,column=1)

tk.Label(frame_cadastro,text="Forma Pagamento").grid(row=8,column=0)

combo_pagamento = ttk.Combobox(
    frame_cadastro,
    width=22,
    state="readonly",
    values=["Cartão","PIX","Dinheiro","Boleto"]
)
combo_pagamento.current(0)
combo_pagamento.grid(row=8,column=1)

tk.Button(frame_cadastro,text="Registrar Pagamento",width=18,command=salvar_pagamento).grid(row=9,column=1,pady=5)


frame_consulta = tk.LabelFrame(janela,text="Consultas",padx=10,pady=10)
frame_consulta.pack(pady=10)


tk.Label(frame_consulta,text="Pedidos do Cliente").grid(row=0,column=0)

combo_cliente_consulta = ttk.Combobox(frame_consulta,width=22,state="readonly")
combo_cliente_consulta.grid(row=0,column=1)

tk.Button(frame_consulta,text="Consultar",command=consultar_pedidos_cliente).grid(row=0,column=2,padx=5)


tk.Label(frame_consulta,text="Pagamento do Pedido").grid(row=1,column=0)

combo_pedido_consulta = ttk.Combobox(frame_consulta,width=22,state="readonly")
combo_pedido_consulta.grid(row=1,column=1)

tk.Button(frame_consulta,text="Consultar",command=consultar_pagamento_pedido).grid(row=1,column=2,padx=5)


frame_botoes = tk.Frame(janela,bg="#f2f2f2")
frame_botoes.pack(pady=10)

tk.Button(frame_botoes,text="Mostrar Todos Registros",width=20,command=mostrar_tudo).grid(row=0,column=0,padx=5)

tk.Button(frame_botoes,text="Limpar Tela",width=15,command=limpar).grid(row=0,column=1,padx=5)

tk.Button(frame_botoes,text="Encerrar Sistema",width=15,command=encerrar).grid(row=0,column=2,padx=5)


resultado = tk.Text(janela,width=95,height=15)
resultado.pack(pady=10)


atualizar_clientes()
atualizar_pedidos()

janela.mainloop()