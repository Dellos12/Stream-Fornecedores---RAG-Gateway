# %%
from sentence_transformers import SentenceTransformer
import torch

# %%
class FornecedorEncoder:
    def __init__(self, model_name='paraphrase-multilingual-MiniLM-L12-v2'):
        # Detecta GPU para performance industrial, senão usa CPU
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.model = SentenceTransformer(model_name, device=self.device)
        print(f"🚀 IA: Modelo carregado em [{self.device}]")

    def encode_texto(self, texto: str):
        """Transforma texto em Tensor (Vetor de 384 dimensões)"""
        with torch.no_grad():
            embedding = self.model.encode(texto, convert_to_tensor=True)
        return embedding

# Instância global: carrega o modelo na RAM apenas uma vez
encoder = FornecedorEncoder()