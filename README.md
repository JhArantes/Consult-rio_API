# 🏥 Consultório API – Gerenciamento de Pacientes

Este projeto consiste em uma **API REST desenvolvida com FastAPI** para o gerenciamento de pacientes de um consultório/hospital. A aplicação permite **cadastrar, consultar e centralizar dados de pacientes**, mantendo todas as informações organizadas e persistidas em um único local.

---

## 🎯 Objetivo do Projeto

O principal objetivo desta API é:

* Centralizar os dados dos pacientes em uma única fonte
* Padronizar a estrutura das informações
* Facilitar o cadastro e a consulta de pacientes
* Servir como base para um **ERP médico** ou sistema de gestão hospitalar

Este projeto também tem foco educacional, aplicando conceitos de:

* APIs REST
* Persistência de dados
* Organização de código
* Boas práticas com Git

---

## 🛠️ Tecnologias Utilizadas

* **Python**
* **FastAPI** – criação da API
* **Uvicorn** – servidor ASGI
* **JSON** – armazenamento inicial dos dados
* **Git & GitHub** – versionamento de código

---

## 📁 Estrutura de Dados

Os pacientes são armazenados em um arquivo `pacientes.json`, que funciona como **fonte única de dados** da aplicação.

### Exemplo de estrutura:

```json
{
  "P001": {
    "name": "Ananya Sharma",
    "city": "Guwahati",
    "age": 28,
    "gender": "female",
    "height": 1.65,
    "weight": 90.0,
    "bmi": 33.06,
    "verdict": "Obese"
  }
}
```

Cada paciente possui um **ID único** e campos padronizados, incluindo o cálculo automático do **IMC (BMI)** e seu diagnóstico.

---

## ⚙️ Funcionalidades da API

### 🔹 Página Inicial

```http
GET /
```

Retorna uma mensagem de boas-vindas da API.

---

### 🔹 Sobre a API

```http
GET /about
```

Fornece uma breve descrição do propósito da aplicação.

---

### 🔹 Adicionar Paciente

```http
POST /adicionar_paciente/{paciente_id}
```

Permite cadastrar um novo paciente, calculando automaticamente:

* BMI (Índice de Massa Corporal)
* Classificação de saúde (Underweight, Normal, Overweight ou Obese)

Os dados são salvos diretamente no arquivo JSON, garantindo **persistência e centralização**.

---

### 🔹 Consultar Paciente

```http
GET /pacientes/{paciente_id}
```

Busca e retorna os dados de um paciente específico a partir do seu ID.

---

## 🧠 Lógica de Negócio

* Todos os dados são **lidos e escritos diretamente no JSON**
* Não há múltiplas fontes de dados em memória
* O cálculo de BMI é feito com base em peso e altura
* O diagnóstico é gerado automaticamente a partir do BMI

---

## 🚫 Arquivos Ignorados no Versionamento

Para manter o repositório limpo e profissional, arquivos desnecessários são ignorados via `.gitignore`, como:

```gitignore
__pycache__/
*.pyc
.env
venv/
```

---

## 🚀 Possíveis Evoluções

Este projeto pode ser facilmente expandido para:

* Uso de **Pydantic Models**
* Integração com **PostgreSQL / Supabase**
* Autenticação de usuários
* CRUD completo (Update e Delete)
* Estrutura em camadas (Repository / Service)
* Transformação em um **ERP médico completo**

---

## 👨‍💻 Autor

Projeto desenvolvido por **João Henrique Arantes**, com foco em aprendizado prático, organização de código e construção de soluções escaláveis utilizando Python e FastAPI.
