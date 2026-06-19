from flask import Flask, render_template, request
from threading import Thread
import webview
from functions.convert import converter, percorrer

#não sei o que é, mas geral faz pra criar as rotas
app = Flask(__name__)

#aqui são todas as rotas do app, apenas rotas, não é o fluxo.
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/converter', methods=['POST'])
def convert():
    pasta_entrada = request.form['pasta_entrada']
    pasta_saida = request.form['pasta_saida']
    html = percorrer(pasta_entrada, pasta_saida)
    return html

#rodando o flask em uma thread separada para não bloquear a interface gráfica
'''Irmão, essa thread tem que ser DAEMON=TRUE, se n essa parada vai fidcar rodando em segundo plano pra sempre'''
flask_thread = Thread(target=app.run, kwargs={'debug':False}, daemon=True)
flask_thread.start()

#aqui estarta a interface, ela vai rodar na thread principal pq flask é backend né bb
'''O webview é igual o tkinter, funciona em um loop, foda mas complicado demais'''
interface = webview.create_window(title="Conversor DICOM", url="http://127.0.0.1:5000/")
webview.start()