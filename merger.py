import os
from PyPDF2 import PdfWriter

merger = PdfWriter()

lista_arquivos = sorted(os.listdir("arquivos"))

for arquivo in lista_arquivos:
    if arquivo.lower().endswith(".pdf"):
        merger.append(os.path.join("arquivos", arquivo))

merger.write("PDF Final.pdf")
merger.close()