from ultralytics import YOLO

# carrega o modelo treinado - caminho para o modelo exportado
model = YOLO("runs/detect/runs/train/exp_detect/weights/best.pt") 

# salva as imagens com detecções na pasta "runs/detect/predict"
results = model("dataset_original_detect/test/images", save=True)