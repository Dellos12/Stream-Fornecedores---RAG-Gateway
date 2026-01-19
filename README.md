# Stream Fornecedores - RAG Gateway 🚀

Sistema industrial de **RAG (Retrieval-Augmented Generation)** para gestão de fornecedores e clientes, utilizando arquitetura de **Tensores (Two-Encoder)** e processamento assíncrono.

## 🛠️ Arquitetura Técnica
A "Triangulação" do projeto consiste em:
- **FastAPI**: Gateway de entrada via HTTP/2.
- **RabbitMQ**: Mensageria para escalonamento industrial de tarefas.
- **Sentence-Transformers (IA)**: Modelo `paraphrase-multilingual-MiniLM-L12-v2` para geração de embeddings (384 dimensões).
- **Qdrant**: Banco de dados vetorial para busca por **Similaridade de Cosseno**.
- **Poetry**: Gestão determinística de dependências e isolamento de ambiente.

## 🚀 Como Executar
1. **Infraestrutura**: `docker compose up -d`
2. **Ambiente**: `poetry install` e `ativar` (alias para ativação do shell)
3. **Worker (IA)**: `python -m app.worker.consumer`
4. **API**: `uvicorn app.main:app --reload`

## 📊 Conceitos de Estatística Aplicada
O projeto utiliza a métrica de **Similaridade de Cosseno** para calcular a proximidade entre o tensor da dúvida do usuário e o tensor do cadastro do fornecedor no espaço n-dimensional.

