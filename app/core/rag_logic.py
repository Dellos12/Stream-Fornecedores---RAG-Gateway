
from app.core.encoders import encoder
from app.database.qdrant_client import vdb

def realizar_busca(pergunta: str, top_k: int = 3):
    # 1. Manobra: Texto -> Tensor
    vetor_busca = encoder.encode_texto(pergunta).tolist()

    # 2. Busca Robusta (Tenta o método moderno do Qdrant)
    # Verifique se no seu qdrant_client.py você fez self.client = QdrantClient(...)
    try:
        return vdb.client.search(
            collection_name="fornecedores",
            query_vector=vetor_busca,
            limit=top_k,
            with_payload=True
        )
    except AttributeError:
        # Se 'search' falhar, usa o 'query_points' (versão 1.10+)
        return vdb.client.query_points(
            collection_name="fornecedores",
            query=vetor_busca,
            limit=top_k
        ).points