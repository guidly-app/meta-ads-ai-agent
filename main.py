from strategist import gerar_estrategia_json
from analyzer import analisar_metricas
from optimizer import otimizar_campanhas
from sales import gerar_scripts_comerciais
from exporter import export_docx, export_pdf, export_metrics_xlsx

briefing = """
Cliente: clínica de estética facial
Cidade: São Paulo
Serviço principal: harmonização facial
Ticket médio: R$ 2.500
Objetivo: gerar leads qualificados pelo WhatsApp
Verba inicial: R$ 150 por dia
Público: mulheres de 25 a 45 anos
Diferencial: equipe especializada, avaliação personalizada, parcelamento e atendimento humanizado
"""

metricas_exemplo = [
    {
        "campaign": "Campanha Harmonização 1",
        "adset": "Mulheres 25-34",
        "ad": "Video antes e depois",
        "objective": "Leads",
        "impressions": 10000,
        "reach": 6400,
        "clicks": 180,
        "spend": 240.0,
        "leads": 8,
        "qualified_leads": 5,
        "appointments": 3,
        "shows": 2,
        "sales": 1,
        "revenue": 2500.0,
        "frequency": 1.56
    }
]

estrategia = gerar_estrategia_json(briefing)
analise = analisar_metricas(metricas_exemplo)
otimizacao = otimizar_campanhas(analise, briefing)
scripts = gerar_scripts_comerciais(briefing)

print("=== ESTRATÉGIA JSON ===")
print(estrategia)

print("\n=== ANÁLISE DE MÉTRICAS ===")
print(analise)

print("\n=== OTIMIZAÇÃO ===")
print(otimizacao)

print("\n=== SCRIPTS COMERCIAIS ===")
print(scripts)

print("\n=== EXPORTS ===")
print(export_docx("Estratégia Meta Ads", estrategia, "estrategia_meta_ads.docx"))
print(export_pdf("Otimização Meta Ads", otimizacao, "otimizacao_meta_ads.pdf"))
print(export_metrics_xlsx(analise, "metricas_meta_ads.xlsx"))