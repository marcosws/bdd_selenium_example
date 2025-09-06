# BDD Selenium Example

Este é um projeto de exemplo que demonstra a automação de testes web usando Selenium WebDriver com Python e Behave para BDD (Behavior Driven Development).

## Pré-requisitos

- Python 3.7+
- Google Chrome instalado
- pip (gerenciador de pacotes Python)

## Instalação

1. Clone este repositório
2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Estrutura do Projeto

```
bdd_selenium_example/
├── features/
│   ├── steps/
│   │   └── pesquisa_steps.py
│   ├── environment.py
│   └── pesquisa.feature
└── requirements.txt
```

## Executando os Testes

Para executar os testes, use o comando:

```bash
behave
```

## Funcionalidades

O projeto contém um exemplo de teste que:
1. Abre o Google
2. Realiza uma pesquisa
3. Verifica se há resultados

## Notas

- O arquivo `environment.py` configura o WebDriver do Chrome
- As features estão escritas em português
- O projeto inclui tratamento básico para o aviso de cookies do Google
