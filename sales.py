from config import client, MODEL
from prompts import SALES_SCRIPT_PROMPT


def gerar_scripts_comerciais(contexto: str) -> str:
    response = client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": SALES_SCRIPT_PROMPT},
            {
                "role": "user",
                "content": f"""
Crie scripts comerciais completos para WhatsApp com base neste contexto:

{contexto}

Inclua mensagens para:
- primeiro contato
- lead novo
- lead frio
- lead que sumiu
- follow-up 1
- follow-up 2
- reagendamento
- no-show
- objeção de preço
- objeção de medo
- objeção de confiança
- objeção de tempo
- comparação com concorrência
- parcelamento
- convite para avaliação
- fechamento suave
"""
            },
        ],
    )
    return response.output_text