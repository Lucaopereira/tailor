# 🔍 Sistema de Recrutamento - Google X-Ray Search

Sistema minimalista para busca de candidatos no LinkedIn usando Google X-Ray search com interface gráfica e geração inteligente de queries.

## 📋 Funcionalidades

- ✅ Interface gráfica intuitiva (Tkinter)
- ✅ Geração automática de queries Google X-Ray
- ✅ **Dupla integração de IA**: Claude AI + Gemini (com fallback automático)
- ✅ Abertura automática do navegador com resultados
- ✅ Arquitetura modular e extensível

## 🏗️ Estrutura do Projeto

```
Aninha/
├── ia/
│   └── query_builder.py       # Geração de queries (manual + IA)
├── obtencao/
│   └── obtencao.py             # Abertura do navegador
├── tratamento/
│   └── tratamento.py           # Processamento (futuro)
├── interface/
│   └── interface.py            # Interface gráfica
├── pipeline.py                 # Orquestrador principal
├── requirements.txt            # Dependências
├── .env.example                # Template de configuração
└── README.md                   # Este arquivo
```

## 🚀 Instalação

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configure as APIs de IA (Opcional)

O sistema suporta **dois provedores de IA** para otimizar queries:

#### 🎯 Ordem de Prioridade:
1. **Claude AI** (Anthropic) - Primeira opção
2. **Gemini** (Google) - Fallback se Claude não disponível
3. **Manual** - Geração baseada em templates (sem API)

#### Configuração:

1. Copie o arquivo de exemplo:
   ```bash
   copy .env.example .env
   ```

2. **Opção A: Claude** (Recomendado - mais preciso)
   - Obtenha em: [console.anthropic.com](https://console.anthropic.com/)
   - Modelo: Claude 3.5 Haiku (econômico)
   - Edite `.env`:
     ```
     ANTHROPIC_API_KEY=sk-ant-api03-...
     ```

3. **Opção B: Gemini** (Alternativa - gratuito até certo limite)
   - Obtenha em: [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
   - Modelo: Gemini 2.0 Flash (rápido e gratuito)
   - Edite `.env`:
     ```
     GOOGLE_API_KEY=...
     ```

4. **Opção C: Ambos** (Melhor redundância)
   - Configure as duas chaves no `.env`
   - Sistema usará Claude primeiro, Gemini como backup

> **⚠️ Nota**: O sistema funciona perfeitamente SEM nenhuma API, usando geração manual de queries.

## 💻 Como Usar

### Executar o Sistema

```bash
python pipeline.py
```

### Passo a Passo

1. **Preencha os Campos**:
   - **Cargo**: Ex: "Gerente de Manutenção"
   - **Empresas**: Separe por vírgula. Ex: "Kinross, CMOC, Equinox Gold"
   - **Atividades/Skills**: Ex: "Equipamentos Móveis, Frota, Mineração"
   - **Localidade**: Ex: "Brasil"

2. **Escolha o Modo**:
   - ☑️ **Com IA**: Marque checkbox para usar Claude (otimização inteligente)
   - ☐ **Manual**: Deixe desmarcado para geração baseada em template

3. **Clique em "Buscar Candidatos"**:
   - O sistema gera a query otimizada
   - Mostra preview da query
   - Abre o navegador com resultados do Google

## 📝 Exemplo de Uso

**Entrada**:
- Cargo: `Gerente de Manutenção`
- Empresas: `Kinross, CMOC, Equinox Gold`
- Atividades: `Equipamentos Móveis, Frota, Linha Amarela`
- Localidade: `Brasil`

**Query Gerada**:
```
site:br.linkedin.com/in/ "Gerente de Manutenção" ("Equipamentos Móveis" OR "Frota" OR "Linha Amarela") (Kinross OR CMOC OR "Equinox Gold")
```

**Resultado**: Navegador abre com perfis do LinkedIn que correspondem aos critérios.

## 🧩 Módulos

### 🤖 IA (`ia/query_builder.py`)
- Gera queries otimizadas usando Claude API
- Fallback para geração manual se API não disponível
- Suporta operadores booleanos (OR, AND, NOT)

### 📥 Obtenção (`obtencao/obtencao.py`)
- Abre navegador com busca do Google
- Estrutura preparada para scraping futuro

### 🔧 Tratamento (`tratamento/tratamento.py`)
- Preparado para processamento de resultados
- Validação de dados
- Exportação (CSV, JSON, Excel) - futuro

### 🖥️ Interface (`interface/interface.py`)
- Interface gráfica Tkinter
- Preview da query em tempo real
- Validação de campos

### 🔄 Pipeline (`pipeline.py`)
- Orquestra todo o fluxo
- Conecta todos os módulos
- Tratamento de erros centralizado

## 🔧 Testes Individuais

Cada módulo pode ser testado separadamente:

```bash
# Testar geração de queries
python ia/query_builder.py

# Testar abertura do navegador
python obtencao/obtencao.py

# Testar tratamento de dados
python tratamento/tratamento.py

# Testar interface isoladamente
python interface/interface.py
```

## 🎯 Próximas Funcionalidades

- [ ] Scraping automático dos resultados
- [ ] Exportação para CSV/Excel
- [ ] Filtros avançados
- [ ] Histórico de buscas
- [ ] Integração com ATS

## 🐛 Solução de Problemas

### Erro ao importar módulos
```bash
# Certifique-se de estar no diretório correto
cd "c:\Users\Lucas\Desktop\IBMEC - CDIA\MODELOS IA\Aninha"
```

### APIs de IA não funcionam
- Verifique se o arquivo `.env` tem as API keys corretas
- Teste com Gemini se Claude não funcionar (gratuito)
- Desmarque a checkbox "Usar IA" para usar modo manual

### Navegador não abre
- Verifique sua conexão com internet
- Teste abrindo o Google manualmente

## 📄 Licença

Projeto interno - IBMEC CDIA

## 👨‍💻 Autor

Sistema desenvolvido para otimizar processos de recrutamento e sourcing.
