AJUSTAR OS TEXTOS E MODELO
# ANÁLISE EXPERIMENTAL DE ALGORITMOS DE ORDENAÇÃO

## 1. Identificação

**Instituição:** Universidade Federal do Amapá (UNIFAP)  
**Curso:** Ciência da Computação  
**Disciplina:** Trabalho de Conclusão de Curso - TCC  
**Docente:** Prof. Msc. Thiago Pinheiro do Nascimento  

**Discentes:**
- Audrey Regison dos Santos Cardoso <mailto:audreyrdsc@gmail.com>  
- Francisco Ferreira Brito Neto <mailto:neto.fra18@gmail.com>
- Luã Euriqui Santos Guerra  <mailto:luaesg@gmail.com>

---

## 2. Resumo

Este trabalho apresenta... 

---

## 3. Objetivos

### 3.1 Objetivo Geral

Avaliar experimentalmente ...

### 3.2 Objetivos Específicos

- Implementar algoritmos de ...
- Comparar ....
- Avaliar desempenho ...:
  - A...
  - O...
- Comparar algoritmos baseados em ...
- Analisar ...

---

## 4. Fundamentação Teórica

Os algoritmos analisados possuem ...

---

## 5. Metodologia

Os experimentos foram conduzidos da seguinte forma:

1. Obtenção do dataset em Geração ...<https://www.kaggle.com/datasets/jonatanfragoso/bracol-for-yolov8-detection/data>
2. Execução ...
3. Armazenamento dos resultados em ...
4. Visualização gráfica utilizando Streamlit...
5. Comparação com curvas ...

Os testes foram realizados considerando diferentes tipos de algoritmos para o mesmo dataset...

---

## 6. Estrutura do Projeto
runs/
 └── train/
      └── exp_detect/        ← (ou exp, exp2, etc.)
           ├── weights/
           │    ├── best.pt      ✅ MELHOR MODELO
           │    └── last.pt      (última época)
           │
           ├── results.png       📊 gráfico de treino
           ├── confusion_matrix.png
           ├── PR_curve.png
           ├── F1_curve.png
           │
           ├── results.csv       📈 métricas por época
           └── args.yaml         ⚙️ config usada
---

## 7. Tecnologias Utilizadas
- Linguagem Python
- Matplotlib
- Streamlit
- Pandas
- NumPy
- SciPy
- Plotly
- Git e GitHub

---

## 8. Ambiente de Execução

### 8.1 Criação do ambiente virtual
Python 3.12.1
```bash
python -m venv .venv             # Criação do ambiente virtual
.\.venv\Scripts\Activate.ps1     # Ativação do ambiente virtual Windows
pip install -r requirements.txt  # Instalação das bibliotecas
streamlit run app.py             # Comando para execução da aplicação
http://localhost:8501            # Exibição local
```

### 8.2 Modelo YOLOv8
1. VERIFICAR SE O TREINO TERMINOU
Results saved to runs/train/exp_detect
2. VALIDAR O MODELO (ESSENCIAL)
runs/detect/predict/   #saída gerada
3. ANALISAR MÉTRICAS
runs/train/exp_detect/results.csv
4. USAR GRÁFICOS NO TCC
results.png
confusion_matrix.png
PR_curve.png
5. EXPORTAR MODELO (já está no código)
model.export(format="onnx")
best.onnx
6. CRIAR APLICAÇÃO (STREAMLIT)
7. TESTAR COM IMAGENS REAIS
Use imagens:
    fora do dataset
    reais (campo)
8. INTERPRETAÇÃO (ESSENCIAL NO TCC)
    O modelo acerta bem todas as classes?
    Qual classe ele erra mais?
    Há overfitting?
    use confusion_matrix.png

1. Modelo base (yolov8n.pt)
        ↓
2. Treinamento (seu dataset)
        ↓
3. Modelo final → best.pt
        ↓
4. Testes (imagens)
        ↓
5. Métricas (mAP, gráficos)
        ↓
6. Aplicação (Streamlit)
        ↓
7. Escrita do TCC




```bash
python yolov8/treinar_yolov8.py  # Executa treino do modelo
```

```bash
python yolov8/validar_yolov8.py # Valida dataset_original_detect/test/images
                                #Gera a pasta runs/detect/predict com os resultados
```

### 9 Repositório do Projeto
```bash
https://github.com/audreyrdsc/tcc_unifap.git
```
### 10 Execução direta na Web (Streamlit)
```bash
https://xxx.streamlit.app/
```

