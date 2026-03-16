import json
from config import client, MODEL, VECTOR_STORE_ID
from prompts import SYSTEM_PROMPT
from schemas import STRATEGY_SCHEMA


def _build_tools(usar_conhecimento: bool = True) -> list | None:
    tools = []
    if usar_conhecimento and VECTOR_STORE_ID:
        tools.append({
            "type": "file_search",
            "vector_store_ids": [VECTOR_STORE_ID],
            "max_num_results": 5,
        })
    return tools or None


def gerar_estrategia_texto(briefing: str, usar_conhecimento: bool = True) -> str:
    response = client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Analise o briefing abaixo como um operador de crescimento de elite.

Briefing:
{briefing}

Exigências extras:
- pense como media buyer, copywriter, estrategista comercial, SDR e closer ao mesmo tempo
- desenhe um plano que maximize leads qualificados, agendamento, comparecimento e vendas
- entregue exemplos reais de anúncios, criativos, mensagens, objeções e testes
- considere que o cliente quer uma máquina de leads com linguagem próxima e confortável
"""
            },
        ],
        tools=_build_tools(usar_conhecimento),
    )
    return response.output_text


def gerar_estrategia_json(briefing: str, usar_conhecimento: bool = True) -> dict:
    response = client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Retorne em JSON estruturado seguindo exatamente o schema.

Briefing:
{briefing}
"""
            },
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": STRATEGY_SCHEMA["name"],
                "schema": STRATEGY_SCHEMA["schema"],
                "strict": True,
            }
        },
        tools=_build_tools(usar_conhecimento),
    )
    return json.loads(response.output_text)