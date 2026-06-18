import random

print("=== MATRIX SIMULATOR: MULTI-AGENTES ===")
print("ENTER = próximo passo | Q = sair\n")

MAPA = 20

# criando vários agentes (SOCIEDADE INICIAL)
agentes = []

for i in range(5):
    agentes.append({
        "nome": f"Agente_{i}",
        "x": random.randint(0, MAPA - 1),
        "y": random.randint(0, MAPA - 1)
    })

while True:

    comando = input("\nComando: ")

    if comando.lower() == "q":
        print("Simulação encerrada.")
        break

    # mover todos os agentes
    for agente in agentes:

        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])

        agente["x"] += dx
        agente["y"] += dy

        # limites do mapa
        agente["x"] = max(0, min(MAPA - 1, agente["x"]))
        agente["y"] = max(0, min(MAPA - 1, agente["y"]))

    # mostrar estado atual
    print("\n--- ESTADO DO MUNDO ---")
    for agente in agentes:
        print(
            agente["nome"],
            "posição =",
            agente["x"],
            agente["y"]
        )