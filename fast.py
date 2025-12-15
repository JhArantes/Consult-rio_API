from fastapi import FastAPI, Path
import json

app = FastAPI()

Novos_pacientes = []


# Dados functions
def carregar_dados():
    with open("pacientes.json", "r") as file:
        return json.load(file)


def salvar_dados(dados):
    with open("pacientes.json", "w") as file:
        json.dump(dados, file, indent=2)

# Calculando BMI
def calcular_bmi(peso, altura):
    bmi = round(peso / (altura ** 2), 2)

    if bmi < 18.5:
        verdict = "Underweight"
    elif bmi < 25:
        verdict = "Normal"
    elif bmi < 30:
        verdict = "Overweight"
    else:
        verdict = "Obese"

    return bmi, verdict


# APP ROUTES
@app.get("/")
def home():
    return {"message": "Bem vindo à API de Gerenciamento de Pacientes!"}


@app.get("/about")
def about():
    return {"message": "API para gerenciar dados de pacientes em um hospital."}

# Adicionando pacientes
@app.post("/adicionar_paciente/{paciente_id}")
def adicionar_paciente(
    paciente_id: str,
    name: str,
    city: str,
    age: int,
    gender: str,
    height: float,
    weight: float
):
    dados = carregar_dados()

    if paciente_id in dados:
        return {"error": "Paciente já existe"}

    bmi, verdict = calcular_bmi(weight, height)

    dados[paciente_id] = {
        "name": name,
        "city": city,
        "age": age,
        "gender": gender,
        "height": height,
        "weight": weight,
        "bmi": bmi,
        "verdict": verdict
    }

    salvar_dados(dados)

    return {
        "message": "Paciente adicionado com sucesso",
        "paciente": dados[paciente_id]
    }


# Retornando dados do paciente
@app.get("/pacientes/{paciente_id}")
def ver_paciente(paciente_id: str):
    dados = carregar_dados()

    if paciente_id not in dados:
        return {"error": "Paciente não encontrado"}

    return dados[paciente_id]


