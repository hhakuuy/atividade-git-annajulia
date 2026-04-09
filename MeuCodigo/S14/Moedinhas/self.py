self.atualizar_saldo()

# Salvar os dados
self.salvar_dados()

# Limpa os campos
self.valor_entry.delete(0, tk.END)
self.descricao_entry.delete(0, tk.END)

def atualizar_saldo(self):
    saldo = self.calcular_saldo_atual()

    self.saldo_atual_label.config(text=f"R$ {saldo:.2f}")

    # Muda a cor conforme o saldo
    if saldo < 0:
        self.saldo_atual_label.config(foreground='red')
    else:
        self.saldo_atual_label.config(foreground='green')

def limpar_tudo(self):
    if messagebox.askyesno("Confirmar", "Tem certeza que deseja limpar todas as transformações? Isso não pode ser desfeito."):
        self.transacoes = []
        for item in self.historico_tree.get_children():
            self.saldo_inicial = 0.0
            self.saldo_inicial_entry.delete(0, tk.END)
            self.saldo_inicial_entry.insert(0, "0.0")
            self.atualizar_saldo()
            self.salvar_dados()

def gerar_pdf(self):
    if not self.transacoes and self.saldo_inicial == 0:
        messagebox.showwarning("Aviso", "Não há dados para gerar o relatório.")
        return
    
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        # Título
        pdf.cell(200, 10, txt="Relatório Financeiro Doméstico", ln=1, align='C' )
        pdf.ln(10)

        # Data de geração
        pdf.set_font("Arial", size=10, style='B' )
        pdf.cell(200, 8, txt=f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}", ln=1)
        pdf.ln(5)

        # Saldos
        pdf.set_font("Arial", size=10, style='B' )
        pdf.cell(200, 8, txt="Saldos", ln=1)
        pdf.set_font("Arial", size=10)
        pdf.cell(200, 8, txt=f"Saldo Atual: R$ {self.saldo_inicial:.2f}", ln=1)
                 
        saldo_atual = self.calcular_saldo_atual()

        pdf.cell(200, 8, txt=f"Saldo Atual: R$ {saldo_atual:.2f}", ln=1)
        pdf.ln(10)

        # Transformações
        pdf.set_font("Arial", size=10, style='B' )
        pdf.cell(200, 8 , txt=f"Histórico de Transformações", ln=1)
        pdf.set_font("rial", size=8)

        # Cabeçalho de tabela
        pdf.cell(40, 8, txt="Data", border=1)
        pdf.cell(25, 8, txt="Tipo", border=1)
        pdf.cell(35, 8, txt="Categoria", border=1)
        pdf.cell(60, 8, txt="Descrição", border=1)
        pdf.cell(30, 8, txt="Valor (R$)", border=1, ln=1)

        # Linhas da tabela
        total_entradas = 0
        total_saidas = 0

        for transacao in self.transacoes:
            pdf.cell(40, 8, txt=transacao['data'], border=1)
            pdf.cell(25, 8, txt=transacao['tipo'], border=1)
            pdf.cell(35, 8, txt=transacao['categoria'], border=1)
            pdf.cell(60, 8, txt=transacao['descricao'], border=1)
            pdf.cell(30, 8, txt=f"{transacao['valor']:.2f}", border=1, ln=1)

            if transacao['tipo'] == 'Entrada':
                total_entradas += transacao['valor']
            else:
                total_saida += transacao['valor']

            pdf.ln(10)

            # Totais
            pdf.set_font("Arial", size=10)
            pdf.cell(200, 8, txt=f"Total de Entradas: R$ {total_entradas:.2f}", ln=1)
            pdf.cell(200, 8, txt=f" Total de Saídas: R$ {total_saidas:.2f}", ln=1)
            pdf.ln(5)
            pdf.set_font("Arial", size=10, style= 'B')
            pdf.cell(200, 8, txt=f"Saldo Final: R$ {saldp_atual:.2f}", ln=1)