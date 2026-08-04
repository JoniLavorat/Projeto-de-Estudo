from flask import Flask, request, render_template_string
from faker import Faker
import random

app = Flask(__name__)
faker = Faker("pt_BR")

def validar_cpf(cpf: str) -> bool:
    """Valida se o CPF tem exatamente 11 dígitos numéricos."""
    return cpf.isdigit() and len(cpf) == 11

@app.route('/')
def home():
    html = """
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <title>Validador de CPF</title>
    </head>
    <body style="text-align:center; margin-top:50px;">
        <h1>Validador de CPF</h1>
        <form action="/dados" method="get" target="_blank">
            <label>Digite um CPF:</label>
            <input type="text" name="cpf" placeholder="00000000000">
            <button type="submit">Validar e gerar dados</button>
        </form>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/dados')
def dados_ficticios():
    cpf = request.args.get('cpf', '')

    if validar_cpf(cpf):
        status = "✅ CPF válido"
        pessoa = {
            "nome": faker.name(),
            "idade": random.randint(18, 70),
            "endereco": faker.address().replace("\n", ", "),
            "telefone": faker.phone_number()
        }
    else:
        status = "❌ CPF inválido (precisa ter 11 dígitos numéricos)"
        pessoa = None

    html = f"""
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <title>Resultado CPF</title>
        <style>
            body {{
                font-family: 'Open Sans', sans-serif;
                background-color: #f0f0f0;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }}
            .card {{
                background: #fff;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.2);
                text-align: center;
                width: 450px;
            }}
            h1 {{
                color: #1d185b;
                margin-bottom: 20px;
            }}
            p {{
                font-size: 18px;
                margin: 8px 0;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Resultado da validação</h1>
            <p><strong>Status:</strong> {status}</p>
            <p><strong>CPF inserido:</strong> {cpf if cpf else 'Não informado'}</p>
            {f"""
            <p><strong>Nome:</strong> {pessoa['nome']}</p>
            <p><strong>Idade:</strong> {pessoa['idade']} anos</p>
            <p><strong>Endereço:</strong> {pessoa['endereco']}</p>
            <p><strong>Telefone:</strong> {pessoa['telefone']}</p>
            """ if pessoa else ""}
        </div>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True, port=3000)
