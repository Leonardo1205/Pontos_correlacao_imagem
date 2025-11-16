## 🧩 Detector de Correspondência entre Imagens 

Essa é uma aplicação simples em Python que compara duas imagens e verifica se elas são (provavelmente) do mesmo local com base em pontos de interesse.  
O algoritmo usa ORB (Oriented FAST and Rotated BRIEF) para detectar e descrever características, faz a correspondência entre as imagens e exibe/salva o resultado com as linhas ligando os pontos encontrados.

## ✨ Funcionalidades

- Leitura de duas imagens em formato comum (JPG/PNG).
- Conversão automática das imagens para escala de cinza para processamento.
- Detecção de pontos de interesse com **ORB** (até 2000 features).
- Cálculo de descritores e correspondência usando **Brute-Force Matcher (BFMatcher)**.
- Ordenação das correspondências pela distância (qualidade do match).
- Exibição dos **80 melhores matches** entre as duas imagens.
- Salvamento da imagem resultante com as linhas de correspondência.
- Contagem de “bons matches” (distância < 50) e mensagem final indicando:
  - ✅ Se as imagens provavelmente são do mesmo local; ou  
  - ⚠️ Se parecem ser de locais diferentes.

 ## 🛠 Tecnologias Utilizadas

- **Python 3.12.10**
- **OpenCV (cv2)** – detecção de pontos, descritores e correspondência.
- **NumPy** – manipulação de matrizes/imagens.
- **Matplotlib** – exibição gráfica da imagem com os matches.

## 📦 Instalação

```bash
# 1) Clone o repositório
git clone https://github.com/<seu-usuario>/<seu-repo>.git
cd <seu-repo>

# 2) Instale as dependências
pip install opencv-python matplotlib numpy

# 3) Edite/atualize os caminhos das imagens
img1_color = cv2.imread(r"C:\\caminho\\para\\imagem1.jpg")
img2_color = cv2.imread(r"C:\\caminho\\para\\imagem2.jpg")

# 4) Rode o projeto
python correlacao.py
