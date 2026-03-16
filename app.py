from pathlib import Path
import shutil

from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel

from strategist import gerar_estrategia_texto, gerar_estrategia_json
from analyzer import analisar_metricas
from optimizer import otimizar_campanhas
from sales import gerar_scripts_comerciais
from exporter import export_docx, export_pdf, export_metrics_xlsx
from trainer import criar_vector_store, treinar_pasta, upload_file_to_vector_store
from config import VECTOR_STORE_ID

app = FastAPI(title="Meta Ads AI Agent API", version="4.0.0")

KNOWLEDGE_DIR = Path("knowledge")
KNOWLEDGE_DIR.mkdir(exist_ok=True)


class StrategyRequest(BaseModel):
    briefing: str
    structured: bool = False
    export_docx: bool = False
    export_pdf: bool = False
    usar_conhecimento: bool = True


class MetricsRequest(BaseModel):
    briefing: str = ""
    metricas: list[dict]
    export_xlsx: bool = False
    export_pdf: bool = False


class SalesRequest(BaseModel):
    contexto: str
    export_docx: bool = False


@app.get("/health")
def health():
    return {"status": "ok", "version": "4.0.0"}


@app.post("/strategy")
def strategy(req: StrategyRequest):
    estrategia = (
        gerar_estrategia_json(req.briefing, req.usar_conhecimento)
        if req.structured
        else gerar_estrategia_texto(req.briefing, req.usar_conhecimento)
    )

    exports = {}

    if req.export_docx:
        exports["docx"] = export_docx(
            "Estratégia Meta Ads",
            estrategia,
            "estrategia_meta_ads.docx"
        )

    if req.export_pdf:
        exports["pdf"] = export_pdf(
            "Estratégia Meta Ads",
            estrategia,
            "estrategia_meta_ads.pdf"
        )

    return {
        "status": "success",
        "estrategia": estrategia,
        "exports": exports,
    }


@app.post("/metrics/analyze")
def metrics_analyze(req: MetricsRequest):
    analise = analisar_metricas(req.metricas)
    otimizacao = otimizar_campanhas(analise, req.briefing)

    exports = {}

    if req.export_xlsx:
        exports["xlsx"] = export_metrics_xlsx(
            analise,
            "metricas_meta_ads.xlsx"
        )

    if req.export_pdf:
        exports["pdf"] = export_pdf(
            "Otimização Meta Ads",
            otimizacao,
            "otimizacao_meta_ads.pdf"
        )

    return {
        "status": "success",
        "analise": analise,
        "otimizacao": otimizacao,
        "exports": exports,
    }


@app.post("/sales/scripts")
def sales_scripts(req: SalesRequest):
    scripts = gerar_scripts_comerciais(req.contexto)
    exports = {}

    if req.export_docx:
        exports["docx"] = export_docx(
            "Scripts Comerciais",
            scripts,
            "scripts_comerciais.docx"
        )

    return {
        "status": "success",
        "scripts": scripts,
        "exports": exports,
    }


@app.post("/training/vector-store/create")
def training_vector_store_create(name: str = "meta-ads-ai-agent-v4"):
    vector_store_id = criar_vector_store(name)
    return {"status": "success", "vector_store_id": vector_store_id}


@app.post("/training/file/upload")
def training_file_upload(
    vector_store_id: str = Form(...),
    file: UploadFile = File(...)
):
    destination = KNOWLEDGE_DIR / file.filename

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = upload_file_to_vector_store(vector_store_id, str(destination))
    return {"status": "success", "result": result}


@app.post("/training/folder/sync")
def training_folder_sync(vector_store_id: str = ""):
    vsid = vector_store_id or VECTOR_STORE_ID

    if not vsid:
        return {
            "status": "error",
            "message": "VECTOR_STORE_ID não informado"
        }

    results = treinar_pasta(vsid, "knowledge")
    return {"status": "success", "uploaded": results}