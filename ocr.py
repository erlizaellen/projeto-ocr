import os
import sys
import argparse
from pathlib import Path

import cv2
import pytesseract

# Allow overriding the tesseract executable via environment variable TESSERACT_CMD
# or use the common Windows installation path if present.
tess_cmd = os.environ.get("TESSERACT_CMD")
if not tess_cmd:
    _default_win = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(_default_win):
        tess_cmd = _default_win
if tess_cmd:
    pytesseract.pytesseract.tesseract_cmd = tess_cmd


IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".tiff", ".bmp", ".gif"}





def ocr_image(path, preprocess="thresh", lang=None):
    img = cv2.imread(str(path))
    if img is None:
        raise ValueError(f"Não foi possível abrir a imagem: {path}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if preprocess == "thresh":
        gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
    elif preprocess == "blur":
        gray = cv2.medianBlur(gray, 3)

    config = ""  # additional tesseract config if needed
    if lang:
        text = pytesseract.image_to_string(gray, lang=lang, config=config)
    else:
        text = pytesseract.image_to_string(gray, config=config)
    return text


def process_input(input_path, output_dir=None, preprocess="thresh", lang=None, single_file=False):
    p = Path(input_path)
    results = []
    if p.is_dir():
        for f in sorted(p.iterdir()):
            if f.suffix.lower() in IMAGE_EXTS and f.is_file():
                text = ocr_image(f, preprocess=preprocess, lang=lang)
                results.append((f, text))
                if output_dir:
                    out_path = Path(output_dir) / (f.name + ".txt")
                    out_path.write_text(text, encoding="utf-8")
    elif p.is_file():
        if p.suffix.lower() in IMAGE_EXTS:
            text = ocr_image(p, preprocess=preprocess, lang=lang)
            results.append((p, text))
            if output_dir:
                out_path = Path(output_dir)
                if out_path.is_dir():
                    out_file = out_path / (p.stem + ".txt")
                else:
                    if single_file:
                        out_file = out_path
                    else:
                        out_file = out_path.with_suffix(".txt")
                out_file.write_text(text, encoding="utf-8")
        else:
            raise ValueError("Arquivo não suportado. Use uma imagem ou diretório de imagens.")
    else:
        raise ValueError("Caminho de entrada inválido")
    return results


def main():
    parser = argparse.ArgumentParser(description="OCR simples para documentos (imagens)")
    parser.add_argument("input", help="Arquivo de imagem ou diretório com imagens")
    parser.add_argument("-o", "--output", help="Diretório ou arquivo de saída para texto (opcional)")
    parser.add_argument("-p", "--preprocess", choices=["none", "thresh", "blur"], default="thresh",
                        help="Pré-processamento antes do OCR")
    parser.add_argument("-l", "--lang", default=None, help="Idiomas para tesseract, ex: por+eng")
    parser.add_argument("--single-file", action="store_true",
                        help="Quando a entrada é um arquivo, permite escrever diretamente em um arquivo de saída especificado")

    args = parser.parse_args()

    if args.output:
        outp = Path(args.output)
        if outp.exists() and outp.is_file() and args.single_file is False and Path(args.input).is_file():
            print("Saída existente é um arquivo. Use --single-file para sobrescrever como arquivo único.")
            sys.exit(1)
        if not outp.exists():
            try:
                outp.parent.mkdir(parents=True, exist_ok=True)
            except Exception:
                pass

    try:
        results = process_input(args.input, output_dir=args.output, preprocess=args.preprocess, lang=args.lang,
                                single_file=args.single_file)
        for path, text in results:
            header = f"--- Resultado: {path.name} ---"
            print(header)
            print(text)
            print("\n")
    except Exception as e:
        print("Erro:", e)
        sys.exit(2)


if __name__ == "__main__":
    main()
