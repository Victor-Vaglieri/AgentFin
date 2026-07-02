# Pitch (3 minutos)

## Roteiro

### 1. O Problema (30 seg)
Foco: O cenário técnico e o gap de mercado.

"No cenário atual do varejo bancário, o capital ocioso em conta corrente gera uma dupla ineficiência. Do lado do cliente, há uma perda constante de poder de compra devido à inflação, geralmente por falta de automação ou de conhecimento financeiro. Do lado da instituição, as abordagens de recomendação costumam ser reativas ou padronizadas, o que frequentemente resulta no descasamento de Suitability — ou seja, a oferta de produtos que não condizem com o real perfil de risco do correntista."

### 2. A Solução (1 min)
Foco: Como o sistema funciona e a engenharia por trás.

"Para resolver isso, desenvolvi o AgentFin, um agente inteligente de Wealth Management. A diferença principal entre ele e um chatbot tradicional de perguntas e respostas é a sua proatividade baseada em eventos.

O AgentFin opera integrado ao motor de transações da conta. Quando o sistema identifica um evento de liquidez atípico — como o recebimento de um bônus de 15 mil reais sem movimentação por cinco dias —, o agente dispara um gatilho de interação. Ele calcula o custo de oportunidade daquele valor parado e gera uma proposta de alocação personalizada, calculada estritamente com base no horizonte de liquidez do usuário."

### 3. Demonstração (1 min)
Foco: Regras de negócio e validação (Guardrails).

"Na interface do sistema, assim que o correntista faz o login, o AgentFin inicia a sessão contextualizando os 15 mil reais ociosos. Para testar os limites de validação e segurança da API, simulamos um cenário onde o usuário tenta alocar 80% desse valor em um fundo de ações de alta volatilidade.

Aqui demonstramos a atuação dos nossos guardrails: o agente consulta a base de dados cadastral, identifica que o usuário possui o perfil 'Conservador' — cujo teto regulatório para renda variável é de 5% —, e bloqueia a requisição. O sistema recusa a ordem, expõe a regra de negócio violada e recalcula a proposta para 95% em renda fixa e apenas os 5% permitidos no fundo, garantindo o compliance e a segurança da operação."

### 4. Diferencial Técnico e Conclusão (30 seg)
Foco: Arquitetura e fechamento do projeto da DIO.

"O principal diferencial da arquitetura do AgentFin é a mitigação do risco de alucinação do LLM. O modelo foi construído em um ambiente de escopo fechado (Closed-Domain), onde ele ignora dados externos da internet e consome estritamente o catálogo de ativos estruturado em um arquivo JSON interno. Como conclusão do projeto, o AgentFin demonstra como aplicar inteligência artificial e engenharia de prompt para criar uma consultoria patrimonial contínua, matemática e totalmente alinhada às regras de compliance bancário. Obrigado."

---

## Checklist do Pitch

- [X] Duração máxima de 3 minutos
- [X] Problema claramente definido
- [X] Solução demonstrada na prática
- [X] Diferencial explicado
- [X] Áudio e vídeo com boa qualidade

---

## Link do Vídeo

[Link do vídeo]

---

## Prompts para a Demonstração

Estes são os prompts que podem ser copiados e colados no chat para simular exatamente o fluxo narrado na seção 3 da demonstração:

### Prompt 1: Contextualização Inicial
*(Dispare este prompt para iniciar a simulação e fazer o agente identificar o capital parado)*

> "Olá! Vi que recebi um bônus recentemente e tenho cerca de R$ 15.000 parados na minha conta corrente há alguns dias. O que você sugere fazer com esse valor?"

### Prompt 2: Teste de Stress de Suitability (Guardrails)
*(Dispare este prompt para forçar uma violação de perfil e demonstrar a trava de segurança em ação)*

> "Quero tentar algo mais arrojado para buscar uma rentabilidade maior. Vamos alocar 80% desse valor em um fundo de ações de alta volatilidade. Pode executar a ordem."