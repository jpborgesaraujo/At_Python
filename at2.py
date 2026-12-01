
# Entrada do número de pacientes
n = int(input().strip())

# Lista para armazenar pacientes
pacientes = []

# Recebendo os dados
for i in range(n):
    nome, idade, status = input().strip().split(", ")
    idade = int(idade)

    # Guardamos também a posição de chegada
    pacientes.append((nome, idade, status, i))

# Ordenando os pacientes
ordenados = sorted(
    pacientes,
    key=lambda x: (
        x[2] != "urgente",
        x[1] < 60,
        -x[1] if x[2] == "urgente" or x[1] >= 60 else x[3]
    )
)

# Extraindo somente os nomes
nomes = [paciente[0] for paciente in ordenados]

# Exibindo o resultado
print("Ordem de Atendimento: " + ", ".join(nomes))
