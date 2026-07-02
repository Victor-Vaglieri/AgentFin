# Código da Aplicação

Esta pasta contém o protótipo funcional do agente financeiro **AgentFin**, construído sob uma arquitetura de geração aumentada por recuperação (RAG) em domínio fechado e com travas estritas de conformidade com o Suitability do investidor.

## Estrutura Sugerida

```
src/
├── app.py              # Interface web interativa baseada em Streamlit
├── agente.py           # Lógica do agente, montagem de contexto, parseamento de mock e LLM
├── config.py           # Apontamento de variáveis de ambiente e caminhos absolutos
└── requirements.txt    # Manifesto de dependências do Python
```

## Dependências

O sistema requer o Python 3.10 ou superior. A inferência do modelo utiliza a biblioteca nativa google-generativeai.

## Instruções de Inicialização

1. Instale as bibliotecas necessárias:
    A partir da raiz do repositório ou de dentro da pasta src/, execute:

    ```bash
    pip install -r requirements.txt
    ```

2. Autenticação:
    Você pode fornecer a chave da API do Google Gemini de duas maneiras:

    + Declarando a variável GEMINI_API_KEY em um arquivo .env localizado na raiz do repositório.

    + Colando a chave diretamente no campo de texto da barra lateral da aplicação web.

3. Inicie o servidor:

```bash
streamlit run app.py
```