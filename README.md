# AgentFin

Protótipo de agente financeiro autônomo baseado em arquitetura de Geração Aumentada por Recuperação (RAG) em domínio fechado, com controles estritos de conformidade de Suitability.

## Visão Geral

- **Problema:** Capital ocioso em conta corrente e ofertas de produtos financeiros não aderentes à tolerância de risco do investidor.
- **Solução:** O agente monitora o fluxo de caixa, identifica saldos ociosos e gera propostas de realocação de portfólio restritas ao teto de risco e às metas cadastradas.
- **Público-Alvo:** Correntistas do segmento varejo e alta renda.

## Persona e Comunicação

- **Personalidade:** Consultiva, analítica, focada na preservação de capital e orientada a dados.
- **Tom de Voz:** Profissional, objetivo, sóbrio e didático.

## Arquitetura

```mermaid
flowchart TD
    A[Cliente] -->|Mensagem| B[Interface]
    B --> C[LLM Gemini]
    C <--> D[Base de Conhecimento]
    C --> E[Validação]
    E --> F[Resposta]
```

- **Interface:** Aplicação web interativa (Streamlit).
- **LLM:** Modelo Gemini 1.5 Flash (Google API).
- **Base de Conhecimento:** Arquivos locais estáticos (cadastros em JSON e extratos em CSV).
- **Validação:** Camada lógica de verificação de conformidade com as restrições de Suitability.

## Segurança e Limitações

Estratégias de controle implementadas:
- **Ancoragem em Domínio Fechado:** O LLM é instruído a utilizar exclusivamente os dados injetados via prompt, ignorando o conhecimento público geral.
- **Trava de Risco:** Simulações não incluem ativos de risco superior ao perfil do usuário.
- **Validação de Catálogo:** Recomendações são descartadas caso o ID do produto não conste na lista oficial.
- **Disclaimer:** Inserção automática de aviso legal sobre garantias de rentabilidade nas montagens de carteira.

**Limitações do Escopo:**
- Atua unicamente no escopo de consulta.
- Não executa ordens (compra, resgate ou transferência).
- Não realiza especulação de curto prazo ou avaliação de derivativos.
- Não emite pareceres tributários ou de sucessão patrimonial.

## Estrutura do Repositório

```text
.
├── docs/               # Documentação complementar (arquitetura, métricas, prompts)
├── src/                # Código da aplicação
│   ├── app.py          # Interface Streamlit
│   ├── agente.py       # Lógica do agente, contexto e chamadas ao LLM
│   ├── config.py       # Variáveis de ambiente e configuração de caminhos
│   └── requirements.txt# Dependências do Python
└── data/               # Bases de conhecimento (arquivos JSON e CSV)
```

## Instruções de Inicialização

**1. Requisitos**
- Python 3.10 ou superior.
- Chave de API habilitada para acesso aos modelos Google (`google-generativeai`).

**2. Instalação das Dependências**
Na raiz do repositório, execute:
```bash
pip install -r src/requirements.txt
```

**3. Configuração de Autenticação**
Forneça a chave da API do Google Gemini através de uma destas opções:
- Arquivo `.env` na raiz do projeto contendo a variável `GEMINI_API_KEY`.
- Inserção direta no campo de configuração da interface web.

**4. Execução**
Inicie a aplicação utilizando o Streamlit:
```bash
cd src
streamlit run app.py
```