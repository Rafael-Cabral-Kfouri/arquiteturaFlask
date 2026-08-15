# 🍞 PyDaria - Arquitetura Definitiva para Projetos Flask
![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)
![License](https://img.shields.io/badge/License-MIT-red)


Este repositório contém meu código de estudos baseado na aula **"A arquitetura definitiva para seus projetos Flask"** apresentada por Bruno Rocha (CodeShow) na conferência Pyjamas.live.

O projeto demonstra como estruturar uma aplicação Flask profissional utilizando o padrão *Application Factory*, organizando extensões, blueprints e configurações dinâmicas para criar um sistema modular e escalável.

## 📺 Referências Originais
- **Vídeo da Aula:** [YouTube - CodeShow](https://youtu.-qWySnuoaTM)
- **Tutorial em Texto:** [CodeShow Blog](https://codeshow.com.br/arquitetura-web-python-flask/)
- **Slides da Apresentação:** [Google Drive](https://docs.google.com/presentation/d/e/2PACX-1vTZfj2xF3-Nf4NZO8V4HNr2rQNt0ci2kP19OT3Uhrzljl7MZj5Txl_AVlNt4upnCl3aYEJDAfiELpd7/pub?start=false&loop=false&delayms=15000)

## 🧠 Conceitos e Padrões Praticados
- **Application Factory:** Centralização da inicialização do app, evitando problemas de importação circular.
- **Modularização de Extensões:** Isolamento de bibliotecas de terceiros (SQLAlchemy, Admin) no submódulo `ext`.
- **Blueprints:** Divisão clara das regras de negócio entre a API (`restapi`) e a interface gráfica (`webui`).
- **Dynaconf:** Carregamento dinâmico de configurações e extensões via arquivo `settings.toml`, deixando o código principal limpo.

## 🚀 Como Executar o Projeto Localmente

### 1. Ambiente Virtual e Dependências
Ative sua virtualenv e instale os pacotes necessários:
```bash
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -r requirements_dev.txt
pip install -r requirements_test.txt
```

### 2. Configurar Variáveis de Ambiente (PowerShell)
```powershell
\$env:FLASK_APP = "pydaria.app:create_app"
\$env:FLASK_ENV = "development"
```

### 3. Inicializar o Banco de Dados (Apenas na primeira execução)
```powershell
flask create-db
flask populate-db
flask add-user -u admin -p 1234
```

### 4. Executar a Aplicação
```powershell
flask run
```

Acesse o sistema em:
- **Web:** `http://localhost:5000`
- **Admin:** `http://localhost:5000/admin/` (Login: `admin` | Senha: `1234`)

## 🧪 Rodando os Testes
Para garantir que a estrutura está funcionando corretamente, execute:
```bash
pytest pydaria/tests
```
