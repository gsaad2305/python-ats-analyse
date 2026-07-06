from extrair import extrair_texto
from analyse import analisar_curriculo

pdf = "curriculo.pdf"
texto = extrair_texto(pdf)
resultado = analisar_curriculo(texto)
print(resultado)