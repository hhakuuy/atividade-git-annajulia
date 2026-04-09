from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Banco de dados simulado em memória
usuarios = []

@app.route('/', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        # Recebe os dados do formulário HTML
        nome = request.form.get('nome')
        email = request.form.get('email')

        if nome and email:
            usuarios.append({'nome': nome, 'email': email})
            return redirect(url_for('lista_usuarios'))
        
    return render_template('cadastro.html')

@app.route('/usuarios')
def lista_usuarios():
    return render_template('usuarios.html', usuarios=usuarios)

if __name__== '__main__':
    app.run(debig=True) # debug=True aplica mudanças automaticamente