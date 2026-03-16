from config import client, MODEL
from prompts import METRICS_ANALYSIS_PROMPT


def otimizar_campanhas(analise_metricas: dict, contexto_negocio: str = "") -> str:
    response = client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": METRICS_ANALYSIS_PROMPT},
            {
                "role": "user",
                "content": f"""
Contexto do negócio:
{contexto_negocio or 'Não informado'}

Dados:
{analise_metricas}
"""
            },
        ],
    )
    return response.output_text