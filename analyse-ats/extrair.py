from pypdf import PdfReader

def extrair_texto(pdf_path):
    reader = PdfReader(pdf_path)
    texto = ""
    for pagina in reader.pages:
        texto += pagina.extract_text()
        
    return texto