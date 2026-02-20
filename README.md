# Projeto OCR simples

Este projeto fornece um script Python simples para extrair texto de imagens de documentos usando OpenCV e Tesseract (pytesseract).

Pré-requisitos
- Instale o Tesseract OCR no sistema:
  - Windows: baixe e instale de https://github.com/tesseract-ocr/tesseract/releases (adicionar Tesseract ao PATH é recomendado)
  - Linux/Mac: instale via gerenciador de pacotes (ex: `apt install tesseract-ocr`)
- Instale dependências Python:

```bash
py -m pip install -r requirements.txt
```

Uso

Processar uma imagem e imprimir no terminal:

```bash
py ocr.py caminho/para/imagem.jpg
```

Processar um diretório de imagens e salvar arquivos de texto em `out/`:

```bash
py ocr.py imagens/ -o out/
```

Escrever saída em um único arquivo (quando a entrada for um arquivo):

```bash
py ocr.py documento.jpg -o saida.txt --single-file
```

Opções úteis
- `-p/--preprocess`: `none`, `thresh` (padrão), `blur` — pré-processamento da imagem antes do OCR
- `-l/--lang`: informar idiomas do tesseract, ex: `por+eng`

Notas
- Para processar PDFs, converta as páginas em imagens (por ex. com `pdf2image`/Poppler) e então use este script.
- A qualidade do OCR depende muito da qualidade da imagem; experimente pré-processamentos diferentes.

Frontend web

1. Instale dependências (inclui `Flask`):

```bash
C:/Users/Erliza/Desktop/projetoocr/.venv/Scripts/python.exe -m pip install -r requirements.txt
```

2. Inicie o servidor Flask:

```bash
C:/Users/Erliza/Desktop/projetoocr/.venv/Scripts/python.exe app.py
```

3. Abra no navegador: http://127.0.0.1:5000/ para enviar uma imagem e ver o texto extraído.

