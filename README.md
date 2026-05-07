# 🌦️ Weather App

Aplicação CLI desenvolvida em Python para consulta de temperatura em tempo real utilizando a API Open-Meteo.

O sistema recebe o nome de uma cidade, converte a localização em coordenadas geográficas através da API de Geocoding e consulta os dados meteorológicos atuais de forma simples e organizada.

---

# 🎯 Objetivo do Projeto

Este projeto foi criado com foco em prática de:

- consumo de APIs REST
- modularização em Python
- tratamento de erros
- testes automatizados
- organização de projetos
- boas práticas de desenvolvimento

---

# 🚀 Quick Start

```bash
git clone <url-do-repositorio>

cd weather_app

python -m venv venv
```

Ative o ambiente virtual:

### Windows (PowerShell)

```bash
.\venv\Scripts\Activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
python -m app.main
```

---

# 📋 Requisitos

- Python 3.10+
- conexão com internet
- pip instalado

---

# 📌 Visão Geral

A aplicação funciona em duas etapas:

1. Consulta a API de Geocoding do Open-Meteo para obter latitude e longitude da cidade.
2. Consulta a API meteorológica utilizando as coordenadas encontradas.

O projeto foi estruturado de forma modular para facilitar:
- manutenção
- escalabilidade
- testes
- reutilização de código

---

# 🔄 Fluxo da Aplicação

```text
Usuário informa cidade
        ↓
Geocoding API
(cidade → coordenadas)
        ↓
Weather API
(coordenadas → clima)
        ↓
Temperatura exibida ao usuário
```

---

# 📂 Estrutura do Projeto

```text
weather_app/
│
├── app/
│   ├── cli/
│   │   └── input_handler.py
│   │
│   ├── services/
│   │   └── weather_api.py
│   │
│   ├── utils/
│   │   └── formatter.py
│   │
│   ├── __init__.py
│   ├── config.py
│   └── main.py
│
├── tests/
│   └── test_weather_api.py
│
├── requirements.txt
└── README.md
```

---

# 🧩 Organização dos Módulos

| Diretório | Responsabilidade |
|---|---|
| `cli/` | Entrada e interação com o usuário |
| `services/` | Comunicação com APIs externas |
| `utils/` | Funções auxiliares e formatação |
| `tests/` | Testes automatizados |
| `main.py` | Ponto de entrada da aplicação |

---

# ▶️ Como Executar

Na raiz do projeto, execute:

```bash
python -m app.main
```

---

# 💻 Exemplo de Uso

```bash
$ python -m app.main

Digite o nome da cidade: São Paulo

🌡️ Temperatura atual em São Paulo: 22.4°C
```

---

# ✅ Funcionalidades

- Consulta de temperatura atual
- Busca automática de coordenadas geográficas
- Integração com Open-Meteo API
- Estrutura modular
- Tratamento de erros
- Testes automatizados
- Separação de responsabilidades

---

# ⚠️ Tratamento de Erros

A aplicação trata cenários como:

- cidade não encontrada
- falha de conexão
- resposta inválida da API
- erro HTTP
- entrada vazia

Exemplo:

```text
❌ Cidade não encontrada.
```

---

# 🔌 APIs Utilizadas

## Open-Meteo Forecast API

Responsável pelos dados meteorológicos atuais.

Documentação:
https://open-meteo.com/

---

## Open-Meteo Geocoding API

Responsável pela conversão de cidade em coordenadas geográficas.

Documentação:
https://open-meteo.com/en/docs/geocoding-api

---

# 🧪 Testes

Os testes automatizados utilizam:

- pytest
- unittest.mock

Os mocks simulam respostas da API sem realizar chamadas reais, garantindo:

- execução rápida
- independência de internet
- previsibilidade
- isolamento de comportamento

---

# ▶️ Executando os Testes

Instale o pytest:

```bash
pip install pytest
```

Execute os testes:

```bash
pytest
```

---

# ✅ Casos Testados

- cidade válida
- cidade inexistente
- erro da API
- retorno correto de temperatura
- falha na requisição HTTP

---

# 📖 Aprendizados

Durante o desenvolvimento deste projeto foram praticados:

- requisições HTTP com `requests`
- testes automatizados com `pytest`
- uso de mocks com `unittest.mock`
- modularização em Python
- tratamento de exceções
- organização de projetos Python

---

# 🚀 Melhorias Futuras

## Próximos passos

- [ ] previsão para próximos dias
- [ ] umidade do ar
- [ ] velocidade do vento
- [ ] interface gráfica
- [ ] integração com Streamlit
- [ ] cache de consultas
- [ ] suporte a múltiplos idiomas
- [ ] Dockerização
- [ ] CI/CD com GitHub Actions
- [ ] deploy em nuvem

---

# 📚 Tecnologias Utilizadas

- Python
- Requests
- Pytest
- Open-Meteo API

---

# 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e prática de desenvolvimento Python.