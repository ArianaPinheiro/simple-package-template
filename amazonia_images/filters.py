from PIL import Image, ImageOps

def to_grayscale(image_path, output_path):
    """
    Converte uma imagem para escala de cinza.
    """
    img = Image.open(image_path)             # abre a imagem
    gray = ImageOps.grayscale(img)           # aplica filtro grayscale
    gray.save(output_path)                   # salva no caminho de saída

def invert_colors(image_path, output_path):
    """
    Inverte as cores de uma imagem.
    """
    img = Image.open(image_path)             # abre a imagem
    inverted = ImageOps.invert(img.convert("RGB"))  # converte para RGB e inverte cores
    inverted.save(output_path)               # salva no caminho de saída
