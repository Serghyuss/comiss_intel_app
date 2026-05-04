import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

class AIAnalyst:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def analyze_performance(self, metrics, top_vendedor):
        prompt = f"""
        Como um especialista em controladoria, analise estes dados de vendas:
        - Faturamento Total: R$ {metrics['total_vendas']:.2f}
        - Comissões Totais: R$ {metrics['total_comissao']:.2f}
        - Melhor Vendedor: {top_vendedor}
        
        Forneça um insight rápido (3 frases) sobre a saúde financeira e uma sugestão de melhoria.
        """
        
        try:
            message = self.client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            return "IA temporariamente indisponível para análise."