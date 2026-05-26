import torch
import torch.nn as nn
import torch.optim as optim
from transformer import Transformer
from tokenizador_bpe_seguro import TokenizadorBPESeguro

def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Usando dispositivo: {device}")

    # Cargar tokenizador
    tokenizador = TokenizadorBPESeguro()
    tokenizador.cargar_vocabulario("vocab.json")
    vocab_size = len(tokenizador.get_vocabulario())
    print(f"Vocabulario cargado con {vocab_size} tokens")

    # Cargar datos
    with open("datos.txt", "r", encoding="utf-8") as f:
        lineas = [line.strip() for line in f if line.strip()]

    # Preparar datos
    secuencias = []
    for linea in lineas:
        ids = tokenizador.codificar(linea)
        if len(ids) < 2:
            continue
        entrada = torch.tensor(ids[:-1], dtype=torch.long).unsqueeze(0)
        objetivo = torch.tensor(ids[1:], dtype=torch.long).unsqueeze(0)
        secuencias.append((entrada.to(device), objetivo.to(device)))

    # Modelo
    modelo = Transformer(vocab_size).to(device)
    criterio = nn.CrossEntropyLoss()
    optimizador = optim.Adam(modelo.parameters(), lr=1e-3)

    # Entrenamiento
    epocas = 100  # puedes aumentar si los datos son pocos
    for epoca in range(epocas):
        modelo.train()
        perdida_total = 0.0
        for entrada, objetivo in secuencias:
            salida = modelo(entrada)
            salida = salida.view(-1, vocab_size)
            objetivo = objetivo.view(-1)

            perdida = criterio(salida, objetivo)
            optimizador.zero_grad()
            perdida.backward()
            optimizador.step()
            perdida_total += perdida.item()
        print(f"Época {epoca+1}/{epocas} - Pérdida: {perdida_total:.4f}")

    # Guardar modelo
    torch.save(modelo.state_dict(), "modelo_entrenado.pth")
    print("Modelo guardado como modelo_entrenado.pth")

if __name__ == "__main__":
    main()
