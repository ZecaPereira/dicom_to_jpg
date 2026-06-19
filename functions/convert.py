import os
import pydicom
import numpy as np
from PIL import Image
from flask import render_template

def converter(nome_entrada, nome_saida):
    try:
        # Ler arquivo DICOM
        ds = pydicom.dcmread(nome_entrada)

        # Extrair pixels
        imagem = ds.pixel_array.astype(float)

        # Normalizar para 0-255
        imagem = (np.maximum(imagem, 0) / imagem.max()) * 255.0
        imagem = np.uint8(imagem)

        # Criar imagem sem alterar dimensões
        img = Image.fromarray(imagem)

        # Salvar JPG
        img.save(nome_saida, "JPEG", quality=100)

    except Exception as e:
        pass

#percorre a pasta e converte os arquivos dicom, salvando na pasta de saída
def percorrer(pasta_entrada, pasta_saida):
    os.makedirs(pasta_saida, exist_ok=True) #Cria a saida se nao houver
    for arquivo in os.listdir(pasta_entrada):
        if arquivo.lower().endswith('.dcm'):
            nome_entrada = os.path.join(pasta_entrada, arquivo) #dir do arquivo dicom
            nome_saida = os.path.splitext(arquivo)[0] + '.jpg' #dir do arquivo jpg
            caminho_saida = os.path.join(pasta_saida, nome_saida)
            converter(nome_entrada, caminho_saida)
        else:
            continue
    return render_template('sucesso.html', h2=f"Arquivos convertidos: {len(os.listdir(pasta_saida))}")

""" pasta_entrada = input("Digite o caminho da pasta de entrada: ")
pasta_saida = input("Digite o caminho da pasta de saída: ") """

