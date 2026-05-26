import torch
import torch.nn.functional as F
from transformer import Transformer
from tokenizador_bpe_seguro import TokenizadorBPESeguro

def sample_logits(logits, temperature=1.0, top_k=None):
    logits = logits / temperature
    if top_k is not None:
        top_values, _ = torch.topk(logits, top_k)
        min_top_value = top_values[:, -1].unsqueeze(-1)
        logits = torch.where(
            logits < min_top_value, 
            torch.tensor(float('-inf')).to(logits.device), 
            logits
        )
    probs = F.softmax(logits, dim=-1)
    return torch.multinomial(probs, num_samples=1)

def generar_texto(modelo, tokenizador, prompt, longitud=40, temperature=1.0, top_k=10):
    modelo.eval()
    tokens = tokenizador.tokenizar(prompt)
    print("Tokens del prompt:", tokens)
    ids = torch.tensor(tokenizador.codificar(prompt)).unsqueeze(0)  # batch 1
    resultado = []

    with torch.no_grad():
        for _ in range(longitud):
            logits = modelo(ids)[:, -1, :]
            next_id = sample_logits(logits, temperature, top_k)
            ids = torch.cat([ids, next_id], dim=1)
            print("IDs generados:", ids)
            resultado.append(next_id.item())
    
    print("IDs generados:", resultado)
    texto_generado = tokenizador.decodificar(resultado)
    print("Texto generado:", texto_generado)
    return texto_generado.replace("<unk>", "")


if __name__ == "__main__":
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    tokenizador = TokenizadorBPESeguro()
    tokenizador.cargar_vocabulario("vocab.json")
    vocab_size = len(tokenizador.get_vocabulario())
    print(f"Vocabulario cargado con {vocab_size} tokens")

    modelo = Transformer(vocab_size).to(device)
    modelo.load_state_dict(torch.load("modelo_entrenado.pth", map_location=device))

    prompt = "activa el brazo y luego"
    texto = generar_texto(modelo, tokenizador, prompt, longitud=20, temperature=0.9, top_k=10)
    print("Texto generado:", texto)
