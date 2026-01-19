# %%
from fastapi import FastAPI, HTTPException
import pika
import json
from app.core.rag_logic import realizar_busca

app = FastAPI(title="Stream Fornecedores - RAG Gateway")
# %%
# Configuração de conexão com o RabbitMQ (Triangulação Central)
def enviar_para_fila(conteudo: dict):
    try:
        credentials = pika.PlainCredentials('user', 'password')
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost', credentials=credentials)
        )
        channel = connection.channel()
        
        # Garante que a fila existe antes de enviar
        channel.queue_declare(queue='fila_transf_digital', durable=True)
        
        channel.basic_publish(
            exchange='',
            routing_key='fila_transf_digital',
            body=json.dumps(conteudo),
            properties=pika.BasicProperties(delivery_mode=2) # Mensagem persistente
        )
        connection.close()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no RabbitMQ: {e}")




@app.post("/ingestao")
async def ingestao_dados(id: int, nome: str, descricao: str, tipo: str = "fornecedores"):
    """
    Recebe os dados e triangula para o Worker via RabbitMQ
    """
    payload = {
        "id": id,
        "nome": nome,
        "descricao": descricao,
        "tipo": tipo
    }
    enviar_para_fila(payload)
    return {"status": "Enviado", "destino": "Processamento de Tensores", "item": nome}


@app.get("/busca")
async def buscar(pergunta: str):
    """
    Rota de Busca Semântica: 
    Converte a pergunta em Tensor e busca no Qdrant.
    """
    try:
        # Chama a lógica de busca que usa Similaridade de Cosseno
        resultados = realizar_busca(pergunta)
        
        # Formata a saída para facilitar a leitura na API
        formatado = [
            {
                "id": r.id,
                "score": r.score, # A 'distância estatística' (similaridade)
                "dados": r.payload
            } for r in resultados
        ]
        return {"resultados": formatado}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))