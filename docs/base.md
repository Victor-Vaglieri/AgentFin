# Base de Conhecimento

## Dados Utilizados

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `historico_atendimento.csv` | CSV | Contextualizar interações anteriores |
| `perfil_investidor.json` | JSON | Personalizar recomendações |
| `produtos_financeiros.json` | JSON | Sugerir produtos adequados ao perfil |
| `transacoes.csv` | CSV | Analisar padrão de gastos do cliente |

---

## Adaptações nos Dados

Os dados mockados originais foram expandidos com atributos estruturais para viabilizar as regras de segurança e filtragem da aplicação:

+ produtos_financeiros.json: Adição dos campos risco (Baixo, Médio, Alto), carencia_dias e aplicacao_minima. Isso permite que a camada Python do sistema realize uma pré-filtragem matemática antes de expor os dados ao LLM.

+ transacoes.csv: Inclusão das colunas tipo (CREDITO/DEBITO) e saldo_apos para simplificar a identificação de acúmulo de capital parado sem exigir que o modelo execute operações aritméticas propensas a erros.

---

## Estratégia de Integração

### Como os dados são carregados?

Os arquivos estáticos são processados para a memória através das bibliotecas pandas e json durante a inicialização da aplicação web. Para diminuir a latência e evitar a sobrecarga de leitura no disco, a carga de dados é persistida em cache de sessão.

### Como os dados são usados no prompt?

Adota-se uma estratégia de injeção segregada:

1. Instrução de Sistema: O conteúdo de produtos_financeiros.json e os dados fixos de perfil_investidor.json são convertidos em blocos de texto e injetados na configuração do modelo, estabelecendo os limites operacionais estritos daquela sessão.

2. Injeção Dinâmica sob Demanda: O arquivo transacoes.csv é varrido por funções em Python. Quando um padrão de ociosidade é detectado como um crédito de valor elevado sem movimentação subsequente, apenas o extrato desse evento específico é concatenado no topo do prompt da primeira mensagem.

---

## Exemplo de Contexto Montado


```
<DIRETRIZES_DE_SESSAO>
Catálogo Homologado para Recomendação:
- [ID: CDB_100] CDB Liquidez Diária | Classe: Renda Fixa | Risco: Baixo | Retorno: 100% CDI | Carência: 0 dias | Mínimo: R$ 100,00
- [ID: FIA_DYN] Fundo de Ações Dinâmico | Classe: Renda Variável | Risco: Alto | Retorno: IBOV + 2% | Carência: 30 dias | Mínimo: R$ 1.000,00

Restrições do Cliente (ID: 98412):
- Perfil de Risco: Conservador
- Horizonte Objetivo: 3 anos
- Exposição Máxima em Renda Variável: 5.0% do capital total

Gatilho Operacional da Sessão:
- Identificado o crédito atípico de R$ 15.000,00 na conta corrente há 5 dias sem direcionamento para a prateleira de investimentos.
</DIRETRIZES_DE_SESSAO>
```