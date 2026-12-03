"""Reporte de la Fase 4: original contra variantes, con el veredicto de cada una y una recomendación."""

from __future__ import annotations

import json
from pathlib import Path

from .umbral import Umbral


def _puntaje(v: dict) -> tuple:
    """Orden de preferencia: pasa, sin problemas de código, menos ai_smell, más evidencia."""
    ver = v["veredicto"]
    return (ver["estado"] == "pasa", not v["problemas"], -(ver["ai_smell"] or 5), ver["evidencia"] or 0)


def escribir(registros: list[dict], juicios: dict, resultados: dict, umbral: Umbral, carpeta: Path) -> Path:
    salida = []
    for r in registros:
        if "variantes" not in r:
            salida.append({"bloque": r["bloque"], "error": r.get("error")})
            continue
        info = resultados["bloques"].get(r["bloque"], {})
        orig = {"ai_smell": (info.get("reclutador") or {}).get("ai_smell"), "evidencia": info.get("nota_evidencia")}
        vs = []
        for n, v in enumerate(r["variantes"], 1):
            j = juicios.get(f"{r['bloque']}#v{n}", {})
            rec, evi = j.get("reclutador"), j.get("evidencia")
            ver = umbral.veredicto(v["graves"], rec.juicio if rec else None, evi.juicio if evi else None, True)
            if v["problemas"]:
                ver["motivos"] = ver["motivos"] + v["problemas"]
            vs.append({"n": n, **v, "veredicto": ver, "reclutador": rec.juicio if rec else None,
                       "evidencia": evi.juicio if evi else None})
        mejor = max(vs, key=_puntaje)
        salida.append({**{k: r[k] for k in ("bloque", "pagina", "seccion", "original")}, "original_juicio": orig,
                       "variantes": vs, "recomendada": mejor["n"], "aprobada": bool(_puntaje(mejor)[0] and _puntaje(mejor)[1])})

    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "comparacion.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1))
    ok = [s for s in salida if s.get("aprobada")]
    lineas = [
        "# Fase 4 · Comparación de variantes",
        "",
        f"Bloques: {len(salida)} · con una variante que pasa y sin problemas: {len(ok)} · sin variante aprobada: {len(salida) - len(ok)}",
        "",
        "Cada bloque muestra el original, las variantes de Gemini con su juicio y la recomendada (★).",
        "",
    ]
    for s in sorted(salida, key=lambda s: (bool(s.get("aprobada")), s.get("pagina", ""))):
        if "variantes" not in s:
            lineas += [f"## {s['bloque']}", "", f"Error: {s['error']}", ""]
            continue
        o = s["original_juicio"]
        lineas += [f"## {s['pagina']} · {s['seccion']}", "", f"`{s['bloque']}` · original: ai_smell {o['ai_smell']}, evidencia {o['evidencia']}", ""]
        for tid, t in s["original"].items():
            lineas.append(f"- **Original** `{tid.split(':')[1]}`: {t}")
        for v in s["variantes"]:
            ver = v["veredicto"]
            marca = (" ★" if s["aprobada"] else " ☆ (la mejor, sin aprobar)") if v["n"] == s["recomendada"] else ""
            lineas += ["", f"**Variante {v['n']}{marca}** · {ver['estado']} · ai_smell {ver['ai_smell']} · evidencia {ver['evidencia']} · {v['enfoque']}"]
            if ver["motivos"]:
                lineas.append(f"  Motivos: {'; '.join(ver['motivos'])}")
            for t in v["textos"]:
                lineas.append(f"- `{t['id'].split(':')[1]}`: {t['texto']}")
        lineas.append("")
    ruta = carpeta / "comparacion.md"
    ruta.write_text("\n".join(lineas))
    return ruta
