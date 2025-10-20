from flask import Flask, request, render_template, redirect, url_for
app = Flask(__name__)

valores_armazenados = []

# Rota ÚNICA que gerencia GET e POST
@app.route('/', methods=['GET', 'POST'])
def index():
    # 1. Lógica para Requisição GET
    # Quando o usuário acessa a página pela primeira vez.
    if request.method == 'GET':
        # Renderiza o template, passando a lista de valores já armazenados.
        return render_template('index.html', valores=valores_armazenados
                               ,titulo='Jesus the only WAY')

    # 2. Lógica para Requisição POST
    # Quando o usuário clica no botão "Salvar".
    elif request.method == 'POST':
        nome_recebido = request.form['nome_jogo']
        nota_recebida = request.form['nota']

        if nome_recebido and nota_recebida:
            novo = {
                'nome': nome_recebido,
                'nota': nota_recebida
            }
            valores_armazenados.append(novo)
            print(f'Valor salvo {novo}')

        return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)


    