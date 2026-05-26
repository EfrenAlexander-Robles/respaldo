import torch
import torch.nn as nn
import math

class PositionalEncoding(nn.Module):
    def __init__(self, embedding_dim, max_len=512):
        super().__init__()
        pe = torch.zeros(max_len, embedding_dim)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, embedding_dim, 2).float() * (-math.log(10000.0) / embedding_dim))
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        pe = pe.unsqueeze(0)  # [1, max_len, embedding_dim]
        self.register_buffer('pe', pe)

    def forward(self, x):
        x = x + self.pe[:, :x.size(1)]
        return x

class SelfAttention(nn.Module):
    def __init__(self, embedding_dim, n_heads):
        super().__init__()
        assert embedding_dim % n_heads == 0, "embedding_dim debe ser divisible entre n_heads"
        self.n_heads = n_heads
        self.head_dim = embedding_dim // n_heads

        self.query = nn.Linear(embedding_dim, embedding_dim)
        self.key = nn.Linear(embedding_dim, embedding_dim)
        self.value = nn.Linear(embedding_dim, embedding_dim)
        self.out = nn.Linear(embedding_dim, embedding_dim)

    def forward(self, x):
        batch_size, seq_length, embed_dim = x.size()

        Q = self.query(x)
        K = self.key(x)
        V = self.value(x)

        # Dividir en múltiples cabezas
        Q = Q.view(batch_size, seq_length, self.n_heads, self.head_dim).transpose(1, 2)
        K = K.view(batch_size, seq_length, self.n_heads, self.head_dim).transpose(1, 2)
        V = V.view(batch_size, seq_length, self.n_heads, self.head_dim).transpose(1, 2)

        scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(self.head_dim)
        attention = torch.softmax(scores, dim=-1)

        out = torch.matmul(attention, V)
        out = out.transpose(1, 2).contiguous().view(batch_size, seq_length, embed_dim)
        return self.out(out)

class TransformerBlock(nn.Module):
    def __init__(self, embedding_dim, n_heads, hidden_dim, dropout):
        super().__init__()
        self.attention = SelfAttention(embedding_dim, n_heads)
        self.norm1 = nn.LayerNorm(embedding_dim)
        self.norm2 = nn.LayerNorm(embedding_dim)

        self.ff = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, embedding_dim)
        )

        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        attn_out = self.attention(x)
        x = self.norm1(x + self.dropout(attn_out))
        ff_out = self.ff(x)
        x = self.norm2(x + self.dropout(ff_out))
        return x

class Transformer(nn.Module):
    def __init__(self, vocab_size, embedding_dim=128, n_heads=4, num_layers=2, hidden_dim=512, dropout=0.1, max_len=512):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.pos_encoding = PositionalEncoding(embedding_dim, max_len)
        self.layers = nn.ModuleList([
            TransformerBlock(embedding_dim, n_heads, hidden_dim, dropout)
            for _ in range(num_layers)
        ])
        self.fc_out = nn.Linear(embedding_dim, vocab_size)

    def forward(self, x):
        x = self.embedding(x)
        x = self.pos_encoding(x)
        for layer in self.layers:
            x = layer(x)
        return self.fc_out(x)
