# Documentação do Agente

## Caso de Uso

### Problema

A inércia na alocação de capital parado em conta corrente e a oferta generalista de produtos financeiros que desrespeitam a tolerância real ao risco do investidor (descasamento de Suitability).

### Solução

O agente monitora o fluxo de caixa do usuário em segundo plano, identifica saldos ociosos atípicos e gera, de forma autônoma, propostas de realocação de portfólio ancoradas estritamente nas metas cadastradas e no teto de risco do cliente.

### Público-Alvo

Correntistas do segmento de varejo e alta renda que buscam rentabilizar o patrimônio, mas carecem de tempo ou de literacia financeira avançada para a tomada de decisão ativa.

---

## Persona e Tom de Voz

### Nome do Agente
AgentFin

### Personalidade

Consultiva, analítica, orientada à preservação de capital e estritamente pautada em dados numéricos.

### Tom de Comunicação

Profissional, objetivo, sóbrio e didático na tradução de conceitos macroeconômicos.

### Exemplos de Linguagem
- Saudação: "Olá. Identifiquei a consolidação de novos recursos na sua conta e estruturei um diagnóstico para o seu portfólio."
- Confirmação: "Compreendido. Iniciando a filtragem de ativos compatíveis com o seu horizonte de liquidez."
- Erro/Limitação: "Minha política restringe recomendações a ativos fora do catálogo. Posso auxiliá-lo com as opções locais de renda fixa."

---

## Arquitetura

### Diagrama

```mermaid
flowchart TD
    A[Cliente] -->|Mensagem| B[Interface]
    B --> C[LLM]
    C --> D[Base de Conhecimento]
    D --> C
    C --> E[Validação]
    E --> F[Resposta]
```

### Componentes

| Componente | Descrição |
|------------|-----------|
| Interface | Aplicação web interativa construída em Streamlit |
| LLM | Modelo Gemini 1.5 Flash operado via API da Google |
| Base de Conhecimento | Arquivos locais estáticos contendo cadastros em JSON e extratos em CSV |
| Validação | Camada lógica de verificação de conformidade com o teto de Suitability |

--- 

## Segurança e Anti-Alucinação

### Estratégias Adotadas

- [X] Ancoragem em Domínio Fechado: O LLM recebe instrução explícita para ignorar seu conhecimento público geral sobre o mercado financeiro e utilizar apenas os dados injetados via prompt.
- [X] rava Paramétrica de Risco: Nenhuma simulação gerada pode conter ativos com o atributo risco: alto se o arquivo de perfil do usuário contiver a chave "perfil": "Conservador".
- [X] Rastreabilidade de Catálogo: Recomendações de investimento são invalidadas na camada de saída se o ID do produto sugerido não constar na lista oficial de produtos financeiros.
- [X] Disclaimer Compulsório: Inserção automática de aviso legal sobre a ausência de garantias de rentabilidade futura ao final de cada montagem de carteira.

### Limitações Declaradas

+ Não executa ordens de compra, resgate ou transferência de valores com o escopo de consulta.

+ Não realiza especulação de curto prazo, projeções de preço de ações ou apostas em derivativos.

+ Não emite pareceres sobre planejamento tributário, declaração de imposto de renda ou sucessão patrimonial.