
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from reportlab.pdfgen import canvas
import webbrowser

ARQUIVO_VOTOS = 'votos_feira_esportiva.json'
PDF_RESULTADO = 'resultado_feira_esportiva.pdf'

SALAS_MODALIDADES = [
    "6°A - Dama", "6°B - Futsal", "7°A - Futebol", "7°B - Basquete", "7°C - Tênis de Mesa",
    "8°A - Handebol", "8°B - Voleibol", "9°A - Futebol", "9°B - Jiu-Jitsu",
    "1ªA - Tênis de Mesa", "1ªB - Ginástica Artística", "1ªC - Handebol",
    "2ªA - Tiro ao alvo", "2ªB - Basquete", "2ªC - Futsal",
    "3ªA - Futmesa", "3ªB - Futvôlei", "3ªC - Voleibol"
]

votantes_atuais = set()


def inicializar_votos():
    if not os.path.exists(ARQUIVO_VOTOS):
        votos = {item: 0 for item in SALAS_MODALIDADES}
        salvar_votos(votos)
    else:
        votos = carregar_votos()
        for item in SALAS_MODALIDADES:
            if item not in votos:
                votos[item] = 0
        salvar_votos(votos)


def carregar_votos():
    try:
        with open(ARQUIVO_VOTOS, 'r') as f:
            return json.load(f)
    except:
        return {item: 0 for item in SALAS_MODALIDADES}


def salvar_votos(votos):
    with open(ARQUIVO_VOTOS, 'w') as f:
        json.dump(votos, f)


def validar_nome(nome):
    return len(nome.strip().split()) >= 2


def votar():
    nome = entrada_nome.get().strip()
    escolha = combo.get()

    if not validar_nome(nome):
        messagebox.showwarning(
            "Aviso", "Digite o nome completo (mínimo 2 palavras).")
        return

    if escolha == "":
        messagebox.showwarning(
            "Aviso", "Selecione uma turma/modalidade para votar.")
        return

    nome_normalizado = nome.lower()
    if nome_normalizado in votantes_atuais:
        messagebox.showerror("Erro", "Este nome já votou nesta sessão.")
        return

    votos = carregar_votos()
    votos[escolha] += 1
    salvar_votos(votos)

    votantes_atuais.add(nome_normalizado)
    entrada_nome.delete(0, tk.END)
    combo.set("")

    messagebox.showinfo("Sucesso", f"Voto registrado para: {escolha}")


def ver_resultados():
    votos = carregar_votos()
    resultados = sorted(
        ((turma, votos[turma]) for turma in SALAS_MODALIDADES), key=lambda x: x[1], reverse=True)
    resultados_texto = "\n".join(
        [f"{turma}: {voto} votos" for turma, voto in resultados if voto > 0])
    if not resultados_texto:
        resultados_texto = "Nenhum voto registrado ainda."
    messagebox.showinfo("Resultados da Votação", resultados_texto)


def gerar_pdf():
    codigo = simpledialog.askstring(
        "Confirmação", "Digite o código para gerar o PDF:")
    if codigo != "666":
        messagebox.showwarning(
            "Acesso negado", "Código incorreto. Operação cancelada.")
        return

    votos = carregar_votos()
    resultados = sorted(
        ((turma, votos[turma]) for turma in SALAS_MODALIDADES), key=lambda x: x[1], reverse=True)

    c = canvas.Canvas(PDF_RESULTADO)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 800, "Resultados da Votação - Feira Esportiva")
    c.setFont("Helvetica", 12)

    y = 770
    for turma, voto in resultados:
        if voto > 0:
            c.drawString(50, y, f"{turma}: {voto} votos")
            y -= 20

    c.save()
    messagebox.showinfo(
        "PDF Gerado", f"Resultado salvo como '{PDF_RESULTADO}'")


def abrir_pdf():
    if not os.path.exists(PDF_RESULTADO):
        messagebox.showwarning("Erro", "O PDF ainda não foi gerado.")
        return
    webbrowser.open(PDF_RESULTADO)


def zerar_votacao():
    codigo = simpledialog.askstring(
        "Confirmação", "Digite o código para apagar todos os votos:")
    if codigo != "666":
        messagebox.showwarning(
            "Acesso negado", "Código incorreto. Operação cancelada.")
        return

    votos_resetados = {turma: 0 for turma in SALAS_MODALIDADES}
    salvar_votos(votos_resetados)
    votantes_atuais.clear()

    messagebox.showinfo("Sucesso", "Todos os votos foram zerados com sucesso.")


def encerrar_votacao():
    resposta = messagebox.askyesno(
        "Encerrar Votação", "Tem certeza de que deseja encerrar a votação?")
    if resposta:
        janela.quit()


# Interface Gráfica
inicializar_votos()
janela = tk.Tk()
janela.title("Votação - Feira Esportiva")
janela.geometry("600x400")
janela.configure(bg="white")

# Topo
frame_topo = tk.Frame(janela, bg="white")
frame_topo.pack(pady=10)

titulo = tk.Label(frame_topo, text="FEIRA ESPORTIVA",
                  font=("Helvetica", 26, "bold"), bg="white")
titulo.pack()

# Corpo
frame_corpo = tk.Frame(janela, bg="white")
frame_corpo.pack(pady=10)

tk.Label(frame_corpo, text="Nome completo:",
         bg="white").grid(row=0, column=0, sticky='w')
entrada_nome = tk.Entry(frame_corpo, width=50)
entrada_nome.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame_corpo, text="Turma/Modalidade:",
         bg="white").grid(row=1, column=0, sticky='w')
combo = ttk.Combobox(frame_corpo, values=SALAS_MODALIDADES,
                     state="readonly", width=47)
combo.grid(row=1, column=1, padx=10, pady=5)

botao_votar = tk.Button(frame_corpo, text="Votar",
                        command=votar, width=20, bg="#4CAF50", fg="white")
botao_votar.grid(row=2, column=0, columnspan=2, pady=10)

# Inferior
frame_inferior = tk.Frame(janela, bg="white")
frame_inferior.pack(pady=10)

tk.Button(frame_inferior, text="Ver Resultados",
          command=ver_resultados, width=20).grid(row=0, column=0, padx=5)
tk.Button(frame_inferior, text="Gerar PDF", command=gerar_pdf,
          width=20).grid(row=0, column=1, padx=5)
tk.Button(frame_inferior, text="Abrir PDF", command=abrir_pdf,
          width=20).grid(row=0, column=2, padx=5)
tk.Button(frame_inferior, text="Zerar Votação", command=zerar_votacao,
          width=20).grid(row=1, column=0, columnspan=1, pady=10)
tk.Button(frame_inferior, text="Encerrar Votação",
          command=encerrar_votacao, width=20).grid(row=1, column=2, pady=10)

janela.mainloop()
