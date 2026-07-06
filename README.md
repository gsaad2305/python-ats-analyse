# Projeto Ats Python
Um projeto simples desenvolvido em Python para analisar currículos em PDF utilizando Inteligência Artificial, simulando o comportamento de sistemas ATS (Applicant Tracking System) utilizados por recrutadores para filtrar candidatos.

## Objetivos
O sistema lê o conteúdo de um currículo em PDF, extrai o texto automaticamente e envia as informações para uma IA, que realiza uma análise baseada em critérios de ATS, identificando pontos fortes, melhorias e possíveis problemas que podem impactar a aprovação do currículo em processos seletivos.

## Funcionalidades
- Leitura de arquivos PDF
- Extração automática de texto do currículo
- Integração com API da OpenAI
- Geração de feedback sobre o currículo 
- Identificação de melhorias para aumentar as chances de aprovação

## Tecnologias
- Python
- pypdf
- python-dotenv
- OpenAI
- API da OpenAI 

## Instalação
1. Clone o repositorio:
```
git clone https://github.com/gsaad2305/python-analyse-ats.git
```
2. Crie um ambiente virtual:
```
python -m venv .venv
``` 
3. Instale as depedências:
```
pip install python-dotenv openai pypdf
```
4. Execute o arquivo:
```
python main.py
``` 

## Aprendizados
Este projeto foi criado para praticar:
- Manipulação de arquivos PDF
- Integração com APIs
- Engenharia de Prompt
- Automação de processos de recrutamento