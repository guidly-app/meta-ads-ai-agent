#!/usr/bin/env python3
"""Verificação rápida do projeto"""

import sys
import traceback

print("=" * 60)
print("VERIFICAÇÃO DO PROJETO META ADS AI AGENT")
print("=" * 60)

# 1. Verificar Python
print(f"\n✓ Python: {sys.version.split()[0]}")

# 2. Verificar imports de dependências
errors = []
dependencies = [
    "openai",
    "pandas", 
    "pydantic",
    "fastapi",
    "uvicorn",
    "docx",
    "reportlab",
    "openpyxl",
    "dotenv"
]

print("\n[DEPENDÊNCIAS]")
for dep in dependencies:
    try:
        __import__(dep.replace("_", "-") if "-" in dep else dep)
        print(f"  ✓ {dep}")
    except ImportError as e:
        print(f"  ✗ {dep}: {str(e)}")
        errors.append(f"Dependência faltando: {dep}")

# 3. Verificar importação dos modules locais
print("\n[MODULES LOCAIS]")
try:
    import config
    print("  ✓ config.py")
except Exception as e:
    print(f"  ✗ config.py: {e}")
    errors.append(f"Erro em config.py: {e}")

try:
    from strategist import gerar_estrategia_texto
    print("  ✓ strategist.py")
except Exception as e:
    print(f"  ✗ strategist.py: {e}")
    errors.append(f"Erro em strategist.py: {e}")

try:
    from analyzer import analisar_metricas
    print("  ✓ analyzer.py")
except Exception as e:
    print(f"  ✗ analyzer.py: {e}")
    errors.append(f"Erro em analyzer.py: {e}")

try:
    from optimizer import otimizar_campanhas
    print("  ✓ optimizer.py")
except Exception as e:
    print(f"  ✗ optimizer.py: {e}")
    errors.append(f"Erro em optimizer.py: {e}")

try:
    from sales import gerar_scripts_comerciais
    print("  ✓ sales.py")
except Exception as e:
    print(f"  ✗ sales.py: {e}")
    errors.append(f"Erro em sales.py: {e}")

try:
    from exporter import export_docx, export_pdf, export_metrics_xlsx
    print("  ✓ exporter.py")
except Exception as e:
    print(f"  ✗ exporter.py: {e}")
    errors.append(f"Erro em exporter.py: {e}")

try:
    from trainer import criar_vector_store, treinar_pasta, upload_file_to_vector_store
    print("  ✓ trainer.py")
except Exception as e:
    print(f"  ✗ trainer.py: {e}")
    errors.append(f"Erro em trainer.py: {e}")

# 4. Verificar API Key
print("\n[CONFIGURAÇÃO]")
try:
    from config import OPENAI_API_KEY, MODEL, client
    if OPENAI_API_KEY:
        masked = OPENAI_API_KEY[:10] + "..." + OPENAI_API_KEY[-10:]
        print(f"  ✓ OPENAI_API_KEY: {masked}")
    print(f"  ✓ MODEL: {MODEL}")
    print(f"  ✓ OpenAI client criado com sucesso")
except Exception as e:
    print(f"  ✗ Erro na configuração: {e}")
    errors.append(f"Erro na configuração: {e}")

# 5. Verificar métodos do OpenAI
print("\n[MÉTODOS OPENAI]")
try:
    from openai import OpenAI
    c = OpenAI()
    methods = [x for x in dir(c) if not x.startswith('_')]
    print(f"  Métodos disponíveis: {', '.join(methods)}")
    if 'responses' in methods:
        print("  ✓ client.responses disponível")
    if 'messages' in methods:
        print("  ✓ client.messages disponível")
except Exception as e:
    print(f"  ✗ Erro: {e}")
    errors.append(f"Erro ao verificar métodos OpenAI: {e}")

# 6. Resumo
print("\n" + "=" * 60)
if errors:
    print(f"⚠️  ENCONTRADOS {len(errors)} ERRO(S):\n")
    for i, err in enumerate(errors, 1):
        print(f"  {i}. {err}")
else:
    print("✓ Tudo funcionando corretamente!")
print("=" * 60)
