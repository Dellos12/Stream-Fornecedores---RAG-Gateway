# %%
from qdrant_client import QdrantClient
from qdrant_client.http import models

# %%
class VectorDB:
    def __init__(self, host="localhost", port=6333):
        # Conexão com o container Qdrant do seu Docker YAML
        self.client = QdrantClient(host=host, port=port)
    
    def criar_colecao(self, nome_colecao: str, size: int = 384):
        """Cria as gavetas (coleções) com métrica de Cosseno"""
        try:
            self.client.recreate_collection(
                collection_name=nome_colecao,
                vectors_config=models.VectorParams(
                    size=size, 
                    distance=models.Distance.COSINE
                )
            )
            print(f"📦 Coleção '{nome_colecao}' inicializada no Qdrant.")
        except Exception as e:
            print(f"⚠️ Erro ao criar coleção: {e}")

# ESSA LINHA É A QUE ESTÁ FALTANDO:
vdb = VectorDB()


# %%
