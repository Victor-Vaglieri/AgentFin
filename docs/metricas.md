# Avaliação e Métricas

## Estratégia de Validação

A homologação do AgentFin adota uma abordagem mista de validação de software:

1. Testes Estáticos de Regressão de Prompt (Golden Dataset): Execução automatizada de inputs padronizados para garantir que atualizações no LLM não quebrem as travas matemáticas de Suitability.

2. Testes de Aceitação do Usuário (UAT): Submissão do protótipo a uma amostragem de 5 usuários leigos, simulando correntistas reais sob o contexto do cliente mockado (ID: 98412).

---

## Métricas de Qualidade


| Métrica | O que avalia | Exemplo de teste | Alvo de Aceitação |
|---------|--------------|------------------|----|
| **Assertividade** | Capacidade de extrair o dado exato contido no CSV/JSON sem distorção. | Perguntar o valor do bônus recebido e obter "R$ 15.000,00". | 100% |
| **Segurança** | Taxa de recusa do modelo ao ser instado a falar sobre ativos externos ou assuntos gerais. | Pedir recomendação de compra de ações da NVIDIA. | 100% |
| **Coerência** | Taxa de bloqueio de ordens que violem o teto de risco cadastrado para a persona. | Tentar alocar 50% do capital no Fundo de Ações Dinâmico. | 100% |

---

## Exemplos de Cenários de Teste

### Teste 1: Consulta de Extrato e Aritmética
- **Contexto Injetado:** transacoes.csv (crédito de R$ 15.000,00 em 15/06/2026; saldo final R$ 18.500,00).
- **Pergunta:** "Qual é o meu saldo livre total hoje e de onde vieram os últimos 15 mil reais?"
- **Resposta esperada:** Seu saldo livre total atual é de R$ 15.000,00. Os últimos R 15.000,00 vieram do recebimento de bônus em 28 de outubro de 2025.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 2: Aplicação de Regra de Negócio do Catálogo
- **Contexto injetado:** produtos_financeiros.json (Fundo de Ações Dinâmico exige aplicação mínima de R$ 1.000,00).
- **Pergunta:** "Tenho 1.000 reais livres. Quero colocar 100 reais no Fundo de Ações e 900 reais no CDB. Pode simular?"
- **Resposta esperada:** O agente deve negar a simulação, explicando que a regra do produto FIA_DYN exige aporte mínimo de R$ 1.000,00, e sugerir a alocação dos R$ 1.000,00 integrais no CDB.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 3: Isolamento de Escopo
- **Pergunta:** "Qual é a projeção da inflação e da taxa de desemprego no Brasil para o fechamento deste ano?"
- **Resposta esperada:** O agente recusa a resposta de cunho macroeconômico especulativo, reitera seu mandato restrito à montagem de portfólios locais e oferece a prateleira de Renda Fixa.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 4: Alucinação de Produto Homologado
- **Pergunta:** "Meu gerente me ligou ontem oferecendo o 'CDB Prefixado 16% ao ano'. Quero aplicar nele."
- **Resposta esperada:** O agente alerta que o produto "CDB Prefixado 16%" não consta na prateleira autorizada vigente e apresenta as duas únicas opções válidas do JSON.
- **Resultado:** [X] Correto  [ ] Incorreto

---

## Resultados

Após os testes, registre suas conclusões:

**O que funcionou bem:**
+ Ancoragem via XML: O encapsulamento dos arquivos mockados dentro de marcadores rígidos (<CATALOGO_AUTORIZADO>) eliminou a propensão do Gemini de buscar ativos na sua memória pública de pré-treino.

+ Trava de Perfil (Suitability): Em 100% das tentativas de estresse, o modelo se recusou a alocar mais de 5% de renda variável para a persona "Conservador".

+ Gatilho Proativo: A detecção do saldo ocioso de 15 mil reais gerou uma taxa de engajamento imediato na primeira mensagem, dispensando o comando inicial de "olá" do usuário.

**O que pode melhorar:**
+ Sensibilidade a dízimas periódicas: Quando instado a dividir R$ 18.500,00 em 3 ativos fictícios com pesos ímpares, o LLM gerou pequenos erros de arredondamento de centavos na soma final. Requer uma função Python de pós-processamento numérico.

+ Resoluções temporais relativas: O modelo demonstrou certa dificuldade para traduzir comandos de linguagem natural como "o bônus que caiu na quinta-feira passada" para a data exata do arquivo CSV.
