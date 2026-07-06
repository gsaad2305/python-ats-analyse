from openai import OpenAI
from dotenv  import load_dotenv

import os
load_dotenv()
 
client = OpenAI(api_key=os.getenv("SUA_API_GROQ"),
base_url="https://api.groq.com/openai/v1",)

def analisar_curriculo(texto):
    prompt = f"""
 Você é um recrutador experiente e especialista em sistemas ATS (Applicant Tracking System).
Analise o currículo abaixo considerando:
- Organização e clareza das informações;
- Compatibilidade com sistemas ATS;
- Palavras-chave presentes e ausentes;
- Experiências profissionais;
- Hard Skills e Soft Skills;
- Formação acadêmica, certificações e projetos;
- Resultados e conquistas apresentados;
- Potencial de aprovação em processos seletivos.

Atribua uma nota ATS de 0 a 100 usando os seguintes pesos:
- Estrutura e legibilidade: 20%
- Experiência profissional: 25%
- Competências técnicas: 20%
- Formação e certificações: 10%
- Palavras-chave: 15%
- Clareza e impacto das informações: 10%

Retorne a resposta exatamente neste formato:

# NOTA ATS
Nota: X/100

# RESUMO GERAL
Resumo do currículo em até 5 linhas.
# PONTOS FORTES
* Item 1
* Item 2
* Item 3

# PONTOS FRACOS
* Item 1
* Item 2
* Item 3

# PALAVRAS-CHAVE IDENTIFICADAS
* Palavra 1
* Palavra 2
* Palavra 3

# PALAVRAS-CHAVE RECOMENDADAS
Liste apenas palavras-chave que podem aumentar a visibilidade do currículo em sistemas ATS.

# PROBLEMAS DE FORMATAÇÃO ATS

Aponte elementos que possam dificultar a leitura automática do currículo.

# SUGESTÕES DE MELHORIA
Forneça sugestões práticas e específicas para aumentar a pontuação ATS.

# PRIORIZAÇÃO DAS MELHORIAS
- Alta prioridade
- Média prioridade
- Baixa prioridade

# VEREDITO FINAL
Informe:
- O que está bom;
- O que precisa melhorar;
- A chance estimada de aprovação em uma triagem ATS.

Currículo:
{texto}


    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]   
    )

    return response.choices[0].message.content