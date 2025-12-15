from flask import Flask, render_template, request

app = Flask(__name__)

# Rota de Cadastro/Login: Aceita GET (mostrar form) e POST (enviar dados)
@app.route('/cadastro')
def cadastro():
   
    return render_template('templaites.html') 

@app.route('/pagina_um')
def pagina_um():
    return render_template('index.html')

@app.route('/pagina_dois')
def pagina_dois():
    return render_template('arquivo2.html')

@app.route('/pagina_tres')
def pagina_tres():
    return render_template('arquivo3.html')

# Inicia o servidor Flask na porta 5000 (padrão)
if __name__ == '__main__':
    app.run(debug=True, port=5000)