# tokenizador_bpe_seguro.py
import re
import json
from collections import defaultdict

class TokenizadorBPESeguro:
    def __init__(self, vocab_size=1000):
        self.vocab_size = vocab_size
        self.token_to_id = {}
        self.id_to_token = {}
        self.bpe_merges = []

    def get_vocabulario(self):
        """Devuelve el vocabulario en forma de diccionario token->id"""
        return self.token_to_id
        
    def guardar_vocabulario(self, ruta_archivo):
        """Guarda el vocabulario y merges en un archivo JSON"""
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            json.dump({
                "token_to_id": self.token_to_id,
                "id_to_token": self.id_to_token,
                "bpe_merges": self.bpe_merges
            }, f, ensure_ascii=False, indent=4)

    def cargar_vocabulario(self, ruta_archivo):
        """Carga el vocabulario y merges desde un archivo JSON"""
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
            self.token_to_id = datos.get("token_to_id", {})
            self.id_to_token = datos.get("id_to_token", {})
            self.bpe_merges = datos.get("bpe_merges", [])

    def build_vocab(self, texto):
        """
        Construye el vocabulario BPE a partir de un texto.
        """
        vocab = defaultdict(int)
        for palabra in texto.strip().split():
            palabra = " ".join(list(palabra)) + " </w>"
            vocab[palabra] += 1

        merges = []
        while len(self.token_to_id) < self.vocab_size and vocab:
            pares = defaultdict(int)
            for palabra, freq in vocab.items():
                simbolos = palabra.split()
                for i in range(len(simbolos) - 1):
                    pares[(simbolos[i], simbolos[i + 1])] += freq

            if not pares:
                break

            par_mas_frecuente = max(pares, key=pares.get)
            merges.append(par_mas_frecuente)

            nuevo_vocab = {}
            patron = re.escape(" ".join(par_mas_frecuente))
            reemplazo = "".join(par_mas_frecuente)
            for palabra in vocab:
                nueva_palabra = re.sub(patron, reemplazo, palabra)
                nuevo_vocab[nueva_palabra] = vocab[palabra]
            vocab = nuevo_vocab

        tokens = set()
        for palabra in vocab:
            for simbolo in palabra.split():
                tokens.add(simbolo)

        # Aseguramos token <unk>
        tokens.add("<unk>")

        self.token_to_id = {token: idx for idx, token in enumerate(sorted(tokens))}
        self.id_to_token = {idx: token for token, idx in self.token_to_id.items()}
        self.bpe_merges = merges


    def tokenizar(self, texto):
        """
        Divide el texto en tokens BPE usando el vocabulario aprendido.
        """
        tokens = []
        for palabra in texto.strip().split():
            simbolos = list(palabra) + ["</w>"]
            pares = [(simbolos[i], simbolos[i + 1]) for i in range(len(simbolos) - 1)]
            while True:
                pares_validos = [par for par in pares if par in self.bpe_merges]
                if not pares_validos:
                    break
                par_mas_frecuente = min(pares_validos, key=lambda p: self.bpe_merges.index(p))
                i = 0
                nuevo_simbolos = []
                while i < len(simbolos):
                    if i < len(simbolos) - 1 and (simbolos[i], simbolos[i + 1]) == par_mas_frecuente:
                        nuevo_simbolos.append(simbolos[i] + simbolos[i + 1])
                        i += 2
                    else:
                        nuevo_simbolos.append(simbolos[i])
                        i += 1
                simbolos = nuevo_simbolos
                pares = [(simbolos[i], simbolos[i + 1]) for i in range(len(simbolos) - 1)]
            tokens.extend(simbolos)
        return tokens


    def codificar(self, texto):
        """
        Convierte texto en lista de IDs.
        """
        tokens = []
        for palabra in texto.strip().split():
            simbolos = list(palabra) + ["</w>"]
            pares = [(simbolos[i], simbolos[i + 1]) for i in range(len(simbolos) - 1)]
            while True:
                pares_validos = [par for par in pares if par in self.bpe_merges]
                if not pares_validos:
                    break
                par_mas_frecuente = min(pares_validos, key=lambda p: self.bpe_merges.index(p))
                i = 0
                nuevo_simbolos = []
                while i < len(simbolos):
                    if i < len(simbolos) - 1 and (simbolos[i], simbolos[i + 1]) == par_mas_frecuente:
                        nuevo_simbolos.append(simbolos[i] + simbolos[i + 1])
                        i += 2
                    else:
                        nuevo_simbolos.append(simbolos[i])
                        i += 1
                simbolos = nuevo_simbolos
                pares = [(simbolos[i], simbolos[i + 1]) for i in range(len(simbolos) - 1)]
            for simbolo in simbolos:
                tokens.append(self.token_to_id.get(simbolo, self.token_to_id["<unk>"]))
        return tokens

    def decodificar(self, ids):
        """
        Convierte IDs a texto.
        """
        palabras = []
        for id_token in ids:
            token = self.id_to_token.get(id_token, "<unk>")
            if token.endswith("</w>"):
                palabras.append(token[:-4])
            else:
                palabras.append(token)
        return "".join(palabras).replace("</w>", " ")
