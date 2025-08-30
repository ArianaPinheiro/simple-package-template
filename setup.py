from setuptools import setup, find_packages

setup(
    name="amazonia_images",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pillow"
    ],
    description="Pacote simples para aplicar transformações em imagens (escala de cinza, inverter cores etc).",
    author="Ariana",
    license="MIT",
)


