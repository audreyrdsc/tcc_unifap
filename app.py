from ultralytics import YOLO
import streamlit as st
from PIL import Image

# carrega o modelo treinado - caminho para o modelo exportado
model = YOLO("runs/detect/runs/train/exp_detect/weights/best.pt")

# salva as imagens com detecções na pasta "runs/detect/predict"
st.title("Detecção de Doenças em Plantas")

# carrega a imagem enviada pelo usuário
file = st.file_uploader("Envie uma imagem")

if file:
    img = Image.open(file)      # abre a imagem usando PIL
    results = model(img)        # realiza a detecção usando o modelo carregado
    st.image(results[0].plot()) # exibe a imagem com as detecções usando Streamlit