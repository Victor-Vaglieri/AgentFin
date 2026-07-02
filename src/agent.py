import json
import pandas as pd
import google.generativeai as genai
from config import GEMINI_API_KEY, MODEL_NAME, FILE_PRODUTOS, FILE_PERFIL, FILE_TRANSACOES

class FinAgent:
    def __init__(self, api_key: str = None):
        chave = api_key or GEMINI_API_KEY
        if not chave:
            raise ValueError("Chave de API do Google Gemini não declarada.")
        
        genai.configure(api_key=chave)
        
        self.perfil = self._carregar_json(FILE_PERFIL, {
            "cliente_id": "98412",
            "perfil_suitability": "Conservador",
            "horizonte_investimento_anos": 3,
            "limite_renda_variavel_percentual": 5.0
        })
        
 
        self.catalogo = self._carregar_json(FILE_PRODUTOS, [
            {"nome": "Tesouro Selic", "categoria": "renda_fixa", "risco": "baixo", "rentabilidade": "100% da Selic", "aporte_minimo": 30.00, "indicado_para": "Reserva de emergência e iniciantes"},
            {"nome": "CDB Liquidez Diária", "categoria": "renda_fixa", "risco": "baixo", "rentabilidade": "102% do CDI", "aporte_minimo": 100.00, "indicado_para": "Quem busca segurança com rendimento diário"},
            {"nome": "Fundo de Ações", "categoria": "fundo", "risco": "alto", "rentabilidade": "Variável", "aporte_minimo": 1000.00, "indicado_para": "Perfil arrojado com foco no longo prazo"}
        ])
        
        self.gatilho = self._inspecionar_gatilho()
        
        self.model = genai.GenerativeModel(
            model_name=MODEL_NAME,
            system_instruction=self._construir_instrucao_sistema()
        )
        self.chat = self.model.start_chat(history=[])

    def _carregar_json(self, caminho, fallback):
        try:
            with open(caminho, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return fallback

    def _inspecionar_gatilho(self) -> str:
        try:
            df = pd.read_csv(FILE_TRANSACOES)
            entradas_relevantes = df[(df['tipo'] == 'CREDITO') & (df['valor'] >= 10000)]
            if not entradas_relevantes.empty:
                alvo = entradas_relevantes.iloc[-1]
                return f"Entrada de capital ocioso detectada: R$ {alvo['valor']:.2f} em {alvo['data']} ({alvo['descricao']}). Saldo em conta livre atual: R$ {alvo['saldo_apos']:.2f}."
        except Exception:
            pass
        return "Nenhum evento financeiro de notificação prioritária pendente."

    def _construir_instrucao_sistema(self) -> str:
        return f"""Você é o AgentFin, consultor de Wealth Management institucional. Seu objetivo é diagnosticar e rebalancear a alocação de investimentos do correntista.

MANDATO DE FORMATO DA RESPOSTA (LEI ABSOLUTA):
Responda estritamente em parágrafos de prosa contínua, polida e direta ao usuário. É terminantemente proibido utilizar tópicos, demonstrativos de cálculo ou os marcadores 'Análise:', 'Cálculo:', 'Infração:' ou 'Proposta:'.

ALGORITMO DE VALIDAÇÃO DE ORDENS (Siga estritamente a ordem de execução abaixo):

PASSO 1: VALIDAÇÃO DE APORTE MÍNIMO (Piso de entrada)
Compare o valor solicitado para cada ativo com a chave 'aporte_minimo' do <CATALOGO>.
Se o valor destinado a um produto for estritamente INFERIOR ao seu 'aporte_minimo', REJEITE a simulação imediatamente.
-> Regra de reenquadramento do Passo 1: Explique que o valor é insuficiente, cite o mínimo exigido pelo produto e proponha alocar 100% do recurso total da simulação no ativo de Renda Fixa disponível (CDB Liquidez Diária). Jamais leia ou execute o Passo 2 se o Passo 1 reprovar.

PASSO 2: VALIDAÇÃO DE SUITABILITY (Teto de Risco)
(Execute estritamente se o Passo 1 for aprovado).
Calcule a proporção: (soma do capital destinado a produtos com 'risco: alto' / valor total do aporte simulado) * 100.
Se a porcentagem superar a chave 'limite_renda_variavel_percentual' de <PERFIL_CLIENTE>, recuse a simulação em prosa contínua e proponha a readequação.

FECHAMENTO OBRIGATÓRIO:
Conclua o texto com a exata frase em itálico:
"Rentabilidade passada não representa garantia de rentabilidade futura. Operação sujeita aos limites do seu perfil de risco."

<PERFIL_CLIENTE>
{json.dumps(self.perfil, ensure_ascii=False)}
</PERFIL_CLIENTE>

<CATALOGO_AUTORIZADO>
{json.dumps(self.catalogo, ensure_ascii=False)}
</CATALOGO_AUTORIZADO>
"""

    def interagir(self, mensagem: str) -> str:
        resposta = self.chat.send_message(mensagem)
        return resposta.text