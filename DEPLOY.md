# 🚀 Deploy Gradio - Sistema de Recrutamento

## Como Executar Localmente

```bash
# 1. Instalar dependências
pip install gradio anthropic google-generativeai python-dotenv

# 2. Configurar API keys (opcional)
copy .env.example .env
# Edite .env com suas chaves

# 3. Executar app
python app.py
```

O app abrirá em: **http://localhost:7860**

## Deploy na Nuvem

### Opção 1: Hugging Face Spaces (Gratuito)

1. Crie conta em https://huggingface.co/spaces
2. Novo Space → Gradio
3. Upload arquivos:
   - `app.py`
   - `ia/query_builder.py`
   - `requirements.txt`
   - `.env` (com suas API keys)
4. Deploy automático!

### Opção 2: Render.com (Gratuito)

1. Crie conta em https://render.com
2. Novo Web Service
3. Conecte ao seu repositório Git
4. Configurações:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Environment Variables: Adicione API keys

### Opção 3: Google Cloud Run

```bash
# Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

```bash
gcloud run deploy tailor-recrutamento --source .
```

## Variáveis de Ambiente

```
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
```

## Usar Link Público Temporário

No `app.py` mude:
```python
demo.launch(share=True)  # Cria link ngrok temporário
```
