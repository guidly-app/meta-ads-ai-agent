from pathlib import Path
from config import client


def criar_vector_store(nome: str = "meta-ads-ai-agent-v4") -> str:
    vs = client.vector_stores.create(name=nome)
    return vs.id


def upload_file_to_vector_store(vector_store_id: str, file_path: str) -> dict:
    with open(file_path, "rb") as f:
        uploaded = client.vector_stores.files.upload_and_poll(
            vector_store_id=vector_store_id,
            file=f,
        )
    return {"file": file_path, "status": getattr(uploaded, "status", "uploaded")}


def treinar_pasta(vector_store_id: str, folder: str = "knowledge") -> list[dict]:
    results = []
    for path in Path(folder).glob("*"):
        if path.is_file():
            results.append(upload_file_to_vector_store(vector_store_id, str(path)))
    return results