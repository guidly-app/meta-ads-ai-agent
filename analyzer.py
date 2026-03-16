import pandas as pd


def _safe_div(num: float, den: float) -> float:
    return float(num / den) if den else 0.0


def analisar_metricas(metricas: list[dict]) -> dict:
    df = pd.DataFrame(metricas).copy()

    defaults = {
        "campaign": "Sem nome",
        "adset": "Sem conjunto",
        "ad": "Sem anúncio",
        "objective": "Leads",
        "impressions": 0,
        "reach": 0,
        "clicks": 0,
        "spend": 0.0,
        "leads": 0,
        "qualified_leads": 0,
        "appointments": 0,
        "shows": 0,
        "sales": 0,
        "revenue": 0.0,
        "frequency": 0.0,
    }

    for col, default in defaults.items():
        if col not in df.columns:
            df[col] = default
        df[col] = df[col].fillna(default)

    calc = lambda num, den: round(_safe_div(num, den), 2)

    df["ctr_percent"] = df.apply(lambda r: calc(r["clicks"] * 100, r["impressions"]), axis=1)
    df["cpc"] = df.apply(lambda r: calc(r["spend"], r["clicks"]), axis=1)
    df["cpm"] = df.apply(lambda r: calc(r["spend"] * 1000, r["impressions"]), axis=1)
    df["cpl"] = df.apply(lambda r: calc(r["spend"], r["leads"]), axis=1)
    df["cpql"] = df.apply(lambda r: calc(r["spend"], r["qualified_leads"]), axis=1)
    df["cpa"] = df.apply(lambda r: calc(r["spend"], r["appointments"]), axis=1)
    df["cac"] = df.apply(lambda r: calc(r["spend"], r["sales"]), axis=1)
    df["roas"] = df.apply(lambda r: calc(r["revenue"], r["spend"]), axis=1)
    df["click_to_lead_percent"] = df.apply(lambda r: calc(r["leads"] * 100, r["clicks"]), axis=1)
    df["lead_to_qualified_percent"] = df.apply(lambda r: calc(r["qualified_leads"] * 100, r["leads"]), axis=1)
    df["lead_to_appointment_percent"] = df.apply(lambda r: calc(r["appointments"] * 100, r["leads"]), axis=1)
    df["appointment_to_show_percent"] = df.apply(lambda r: calc(r["shows"] * 100, r["appointments"]), axis=1)
    df["show_to_sale_percent"] = df.apply(lambda r: calc(r["sales"] * 100, r["shows"]), axis=1)
    df["lead_to_sale_percent"] = df.apply(lambda r: calc(r["sales"] * 100, r["leads"]), axis=1)

    totals = {k: df[k].sum() for k in [
        "impressions", "reach", "clicks", "spend", "leads",
        "qualified_leads", "appointments", "shows", "sales", "revenue"
    ]}

    return {
        "totals": {
            "impressions": int(totals["impressions"]),
            "reach": int(totals["reach"]),
            "clicks": int(totals["clicks"]),
            "spend": round(float(totals["spend"]), 2),
            "leads": int(totals["leads"]),
            "qualified_leads": int(totals["qualified_leads"]),
            "appointments": int(totals["appointments"]),
            "shows": int(totals["shows"]),
            "sales": int(totals["sales"]),
            "revenue": round(float(totals["revenue"]), 2),
            "ctr_percent": calc(totals["clicks"] * 100, totals["impressions"]),
            "cpc": calc(totals["spend"], totals["clicks"]),
            "cpm": calc(totals["spend"] * 1000, totals["impressions"]),
            "cpl": calc(totals["spend"], totals["leads"]),
            "cpql": calc(totals["spend"], totals["qualified_leads"]),
            "cpa": calc(totals["spend"], totals["appointments"]),
            "cac": calc(totals["spend"], totals["sales"]),
            "roas": calc(totals["revenue"], totals["spend"]),
            "click_to_lead_percent": calc(totals["leads"] * 100, totals["clicks"]),
            "lead_to_qualified_percent": calc(totals["qualified_leads"] * 100, totals["leads"]),
            "lead_to_appointment_percent": calc(totals["appointments"] * 100, totals["leads"]),
            "appointment_to_show_percent": calc(totals["shows"] * 100, totals["appointments"]),
            "show_to_sale_percent": calc(totals["sales"] * 100, totals["shows"]),
            "lead_to_sale_percent": calc(totals["sales"] * 100, totals["leads"]),
        },
        "campaign_breakdown": df.to_dict(orient="records"),
    }