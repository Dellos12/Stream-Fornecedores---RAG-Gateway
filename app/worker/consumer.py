# %%
import pika
import json
from app.core.encoders import encoder
from app.database.qdrant_client import vdb
from qdrant_client.http import models

# %%
def processar_mensagem(ch, method, properties, body):
    """Callback que processar cda mensagem que cai na fila"""
    try:
        dados = json.loads(body)
        texto = dados.get("descricao")
        id_item = dados.get("id")
        colecao = dados.get("tipo","fornecedores")

        print(f"Processando {colecao} ID: {id_item}...")
        # 1. Manobra Estatística: Texto -> Tensor (Embedding)
        vetor = encoder.encode_texto(texto).tolist()

        # 2. Ingestão no Banco de Vetores (Qdrant)
        vdb.client.upsert(
            collection_name=colecao,
            points=[
                models.PointStruct(
                    id=id_item,
                    vector=vetor,
                    payload=dados

                )
            ]
        )
        print(f"{colecao.capitalize()} indexado com sucesso!")

        # Confirma que a mensagem foi processada(ack)
    
    except Exception as e:
        print(f"Erro ao processar:{e}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

def iniciar_worker():
    # Conexão com o RabbitMQ
    credentials = pika.PlainCredentials('user', 'password')
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost', credentials=credentials)
    )
    channel = connection.channel()

    channel.queue_declare(queue='fila_transf_digital', durable=True)

    # Configura para processar uma mensagem por vez
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='fila_transf_digital', on_message_callback=processar_mensagem)

    print("Worker de IA agurdando mensagens. Para sair, pressione CTRL+C")
    channel.start_consuming()

if __name__ == "__main__":
    vdb.criar_colecao("fornecedores")
    vdb.criar_colecao("clients")
    iniciar_worker()

# %%
