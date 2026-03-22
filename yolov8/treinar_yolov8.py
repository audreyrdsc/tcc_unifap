from ultralytics import YOLO

# =========================
# CARREGAR MODELO
# =========================
model = YOLO("yolov8/yolov8n.pt")  # modelo leve (nano)

# =========================
# TREINAMENTO
# =========================
model.train(
    data="dataset_original_detect/data.yaml",  # caminho correto
    epochs=50,                      # número de épocas
    imgsz=640,                      # tamanho da imagem
    batch=8,                        # tamanho do lote
    #device=0,                      # use 0 para GPU ou "cpu"
    device="cpu",                   # força uso da CPU
    workers=2,                      # evita travamentos no Windows
    project="runs/train",    # pasta de resultados
    name="exp_detect",              # nome da pasta de resultados
    exist_ok=True                   # não dá erro se pasta já existir
)

# =========================
# EXPORTAR MODELO
# =========================
model.export(
    format="onnx",
    opset=12           # compatibilidade ONNX
)