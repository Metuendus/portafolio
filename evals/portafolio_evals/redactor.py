"""Fase 4: Gemini reescribe los bloques que no pasaron y el código revisa cada variante.

    ../../iterum/infra/gcp.sh uv run redactar --limite 3          # prueba
    ../../iterum/infra/gcp.sh uv run redactar                     # todos los bloques pendientes
    uv run redactar --exportar reportes/fase4/por-juzgar.jsonl    # variantes para el juez en la sesión
    uv run redactar --respuestas reportes/fase4/respuestas.jsonl  # juzga y escribe la comparación
    ../../iterum/infra/gcp.sh uv run redactar --retro reportes/fase4/comparacion.json --variantes reportes/fase4/iter2.jsonl
                                                                  # otra vuelta con lo que dijo el juez

Gemini redacta y Claude juzga: ningún modelo se califica a sí mismo. Las fuentes van en la instrucción
(prefijo idéntico en cada llamada, así Gemini lo cachea) y el bloque va por `como_dato`.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
from dataclasses import replace
from datetime import datetime
from pathlib import Path

import yaml
from fundamentum_adk import agente_unico, como_dato, llamar, modelo_adk
from pydantic import BaseModel, Field

from . import jueces, patrones
from .inventario import Bloque, agrupar, cargar
from .umbral import Umbral

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = Path("/mnt/project-files/portafolio")
APP = "portafolio_redactor"

# Cifras que el sitio publica hoy y que no se sostienen (facts.json, 2026-11-25).
CIFRAS_FALSAS = [r"\b47\b(?!\s*(?:/|de)\s*101)", r"\b149\b", r"\b0 USD", r"\b38 personas", r"\b170\b"]
# Cifras públicas fuera de facts.json: años de la trayectoria, «unas 200 personas», «menos de 4 USD al mes»
# y la versión 1.0.0 de Fundamentum.
PERMITIDAS = {str(a) for a in range(2012, 2027)} | {"200", "4", "1.0.0"}
# Nombres que no pueden aparecer en un texto público (clientes y personas). Se comparan en minúsculas.
PROHIBIDOS = [
    "coppel", "chedraui", "innovasport", "innvictus", "uvm", "amvo", "kcm", "yo mobile", "kipling", "gnc",
    "farmacias del ahorro", "cv directo", "openbank", "appsflyer", "at&t", "oxxo", "steve madden", "hisense",
    "palacio de hierro", "anáhuac", "anahuac", "tec milenio", "tecmilenio", "panamericana", "ado ", "tote",
    "lalo", "axel", "eddie", "eddye", "mario", "christopher", "daniel", "elizabeth", "acosta",
]


class TextoNuevo(BaseModel):
    id: str
    texto: str


class Variante(BaseModel):
    enfoque: str
    fuentes: list[str] = Field(default_factory=list)
    textos: list[TextoNuevo]


class Redaccion(BaseModel):
    variantes: list[Variante]


def _seccion(md: str, quitar: tuple[str, ...]) -> str:
    """El markdown sin las secciones `## N.` cuyo número está en `quitar`."""
    partes = re.split(r"(?m)^(?=## )", md)
    return "".join(p for p in partes if not re.match(rf"## ({'|'.join(quitar)})\.", p))


def fuentes() -> str:
    hechos = json.loads((RAIZ.parent / "content" / "facts.json").read_text())
    hechos["hechos"] = [h for h in hechos["hechos"] if h.get("publicable") not in (False,)]
    editorial = (FUENTES / "notas-de-voz-y-linea-editorial.md").read_text()
    editorial = editorial[editorial.find("## Línea editorial") :]
    notas = "\n\n".join(p.read_text() for p in sorted((FUENTES / "notas").glob("*.md")))
    perfil = _seccion((FUENTES / "perfil-profesional.md").read_text(), ("4", "18", "19"))
    casos = (FUENTES / "casos-epa.md").read_text()
    return "\n\n".join(
        [
            "# Línea editorial\n" + editorial,
            "# Hechos y decisiones (facts.json)\n" + json.dumps(hechos, ensure_ascii=False, indent=1),
            "# Notas de voz\n" + notas,
            "# Documento de casos (19 oct 2026; lo de facts.json y el perfil manda si chocan)\n" + casos,
            "# Perfil profesional (sin secciones privadas)\n" + perfil,
        ]
    )


def instruccion(idioma: str) -> str:
    base = (RAIZ / "prompts" / "redactor.md").read_text().replace("{idioma}", jueces.IDIOMA[idioma])
    return base + "\n\n# Fuentes\n\n" + como_dato(fuentes(), "fuentes")


def _intento(previo: dict) -> list[str]:
    """La mejor variante de la vuelta anterior y por qué no se aprobó."""
    v = next(x for x in previo["variantes"] if x["n"] == previo["recomendada"])
    lineas = ["", "Intento anterior (no se aprobó; corrige lo que señala el juez sin perder lo que ya estaba bien):"]
    lineas += [f"[{t['id']}] {t['texto']}" for t in v["textos"]]
    lineas += [f"Motivo: {m}" for m in v["veredicto"]["motivos"]]
    rec, evi = v.get("reclutador") or {}, v.get("evidencia") or {}
    lineas += [f"- «{f['frase']}»: {f['motivo']}" for f in rec.get("frases_problema", [])]
    for lg in evi.get("logros", []):
        lineas.append(f"- Evidencia {lg['calificacion']}/5 en «{lg['logro']}»: falta {', '.join(lg.get('faltan', [])) or 'nada'}. {lg['nota']}")
    return lineas


def entrada(bloque: Bloque, info: dict, textos_out: dict[str, dict], previo: dict | None = None) -> str:
    lineas = [f"Página: {bloque.pagina}", f"Sección: {bloque.seccion}", ""]
    for t in bloque.textos:
        lineas.append(f"[{t.id}] ({t.tipo}, {len(t.texto.split())} palabras)" + (f" · contexto: {t.contexto}" if t.contexto else ""))
        lineas.append(t.texto)
        pats = textos_out.get(t.id, {}).get("patrones", [])
        if pats:
            lineas.append("Patrones de IA: " + "; ".join(f"{p['regla']} «{p['fragmento']}»" for p in pats))
        lineas.append("")
    rec, evi = info.get("reclutador"), info.get("evidencia")
    if rec:
        lineas.append(f"Reclutador: ai_smell {rec['ai_smell']}/5, especificidad {rec['especificidad']}/5. {rec['veredicto']}")
        lineas += [f"- «{f['frase']}»: {f['motivo']}" for f in rec.get("frases_problema", [])]
    if evi and evi.get("logros"):
        lineas.append("Evidencia:")
        lineas += [f"- «{lg['logro']}» ({lg['calificacion']}/5): {lg['nota']}" for lg in evi["logros"]]
    if previo:
        lineas += _intento(previo)
    return "\n".join(lineas)


def cifras(texto: str) -> set[str]:
    return set(re.findall(r"\d+(?:[.,]\d+)*", texto))


def revisar(bloque: Bloque, variante: Variante, reglas: list[patrones.Regla], permitidas: set[str]) -> dict:
    """Comprobaciones de código: mismos ids, sin nombres prohibidos, sin cifras nuevas, largo y Eval 1."""
    originales = {t.id: t for t in bloque.textos}
    nuevos = {t.id: t.texto for t in variante.textos}
    problemas: list[str] = []
    if set(nuevos) != set(originales):
        # Gemini a veces devuelve el id sin el módulo ni el idioma: se empata por la clave.
        corta = {t.id.split(":")[1]: t.id for t in bloque.textos if t.id.count(":") >= 2}
        nuevos = {corta.get(k, k): v for k, v in nuevos.items()}
        variante.textos = [TextoNuevo(id=k, texto=v) for k, v in nuevos.items()]
    if set(nuevos) != set(originales):
        problemas.append(f"ids distintos: faltan {sorted(set(originales) - set(nuevos))}, sobran {sorted(set(nuevos) - set(originales))}")
    graves = 0
    for tid, texto in nuevos.items():
        if tid not in originales:
            continue
        bajo = texto.lower()
        for n in PROHIBIDOS:
            if re.search(rf"(?<!\w){re.escape(n.strip())}(?!\w)", bajo):
                problemas.append(f"{tid}: nombre prohibido «{n.strip()}»")
        for c in sorted(cifras(texto) - cifras(originales[tid].texto) - permitidas):
            problemas.append(f"{tid}: cifra sin fuente «{c}»")
        for patron in CIFRAS_FALSAS:
            if re.search(patron, texto):
                problemas.append(f"{tid}: cifra descartada ({patron})")
        po, pn = len(originales[tid].texto.split()), len(texto.split())
        if po >= 6 and not 0.6 <= pn / po <= 1.5:
            problemas.append(f"{tid}: largo {pn} palabras contra {po}")
        coinc = patrones.evaluar(replace(originales[tid], texto=texto), reglas)
        graves += sum(c.severidad == "grave" for c in coinc)
    return {"problemas": problemas, "graves": graves}


def pendientes(resultados: dict) -> set[str]:
    """Bloques con algún texto que no pasa o con una cifra descartada."""
    salida = set()
    for t in resultados["textos"]:
        if t["veredicto"]["estado"] != "pasa" or any(re.search(p, t["texto"]) for p in CIFRAS_FALSAS):
            salida.add(t["bloque"])
    return salida


async def redactar_todos(bloques, resultados, modelo, proyecto, concurrencia, retro=None) -> list[dict]:
    reglas = patrones.cargar_reglas(RAIZ / "ai_patterns.yaml")
    hechos = json.loads((RAIZ.parent / "content" / "facts.json").read_text())
    permitidas = set(PERMITIDAS)
    for h in hechos["hechos"]:
        if h.get("publicable") is True:
            permitidas |= cifras(f"{h.get('valor')} {h.get('periodo') or ''}")
    textos_out = {t["id"]: t for t in resultados["textos"]}
    sem = asyncio.Semaphore(concurrencia)
    llm = modelo_adk(modelo, proyecto=proyecto)
    cache_inst: dict[str, str] = {}

    async def uno(b: Bloque) -> dict:
        inst = cache_inst.setdefault(b.idioma, instruccion(b.idioma))
        agente = agente_unico("redactor", llm, esquema=Redaccion, instruccion=inst, temperatura=0.7)
        async with sem:
            try:
                ll = await llamar(agente, [como_dato(entrada(b, resultados["bloques"].get(b.id, {}), textos_out, (retro or {}).get(b.id)), "bloque")], usuario="evals", app=APP)
                red = Redaccion.model_validate(jueces.extraer_json(ll.texto))
                costo = ll.costo_usd()
            except Exception as e:  # una falla no detiene la corrida
                return {"bloque": b.id, "error": f"{type(e).__name__}: {str(e)[:300]}"}
        return {
            "bloque": b.id,
            "pagina": b.pagina,
            "seccion": b.seccion,
            "original": {t.id: t.texto for t in b.textos},
            "costo_usd": costo,
            "variantes": [{**v.model_dump(), **revisar(b, v, reglas, permitidas)} for v in red.variantes],
        }

    return await asyncio.gather(*(uno(b) for b in bloques))


def bloques_variante(registro: dict, base: dict[str, Bloque]) -> list[Bloque]:
    b = base[registro["bloque"]]
    salida = []
    for n, v in enumerate(registro.get("variantes", []), 1):
        nuevos = {t["id"]: t["texto"] for t in v["textos"]}
        textos = [replace(t, texto=nuevos.get(t.id, t.texto)) for t in b.textos]
        salida.append(Bloque(id=f"{b.id}#v{n}", pagina=b.pagina, seccion=b.seccion, idioma=b.idioma, textos=textos))
    return salida


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--resultados", type=Path, default=RAIZ / "reportes" / "2026-11-25-completo" / "resultados.json")
    p.add_argument("--variantes", type=Path, default=RAIZ / "reportes" / "fase4" / "variantes.jsonl")
    p.add_argument("--modelo", default="gemini-3.8-flash")
    p.add_argument("--proyecto", default=None)
    p.add_argument("--filtro")
    p.add_argument("--limite", type=int)
    p.add_argument("--concurrencia", type=int, default=4)
    p.add_argument("--exportar", type=Path)
    p.add_argument("--respuestas", type=Path)
    p.add_argument("--retro", type=Path, help="comparacion.json de la vuelta anterior: rehace los bloques sin aprobar")
    p.add_argument("--excluir", default=r"\.figures:|numbers\.0:", help="bloques que no reescribe Gemini (cambia el valor)")
    a = p.parse_args(argv)

    config = yaml.safe_load((RAIZ / "config.yaml").read_text())
    textos = cargar([(RAIZ / r).resolve() for r in config["inventarios"]], config["alcance"], config["idiomas"])
    base = {b.id: b for b in agrupar(textos)}
    resultados = json.loads(a.resultados.read_text())

    if a.exportar or a.respuestas:
        registros = [json.loads(x) for x in a.variantes.read_text().splitlines() if x.strip()]
        vbloques = [vb for r in registros if "variantes" in r for vb in bloques_variante(r, base)]
        if a.exportar:
            with a.exportar.open("w") as f:
                for vb in vbloques:
                    for juez in jueces.JUECES:
                        f.write(json.dumps({"huella": jueces.huella(juez, jueces.partes_de(vb)), "juez": juez, "bloque": vb.id,
                                            "pagina": vb.pagina, "seccion": vb.seccion, "contenido": vb.contenido}, ensure_ascii=False) + "\n")
            print(f"{len(vbloques) * len(jueces.JUECES)} juicios pendientes en {a.exportar}")
            return
        from . import comparacion

        llamador = jueces.LlamadorArchivo(a.respuestas, "claude-sesion")
        juicios = asyncio.run(jueces.juzgar_todos(vbloques, list(jueces.JUECES), llamador, "claude-sesion", None, 4, 0))
        ruta = comparacion.escribir(registros, juicios, resultados, Umbral.desde(config["umbral"]), a.variantes.parent)
        print(f"Comparación: {ruta}")
        return

    retro = None
    if a.retro:
        previa = json.loads(a.retro.read_text())
        retro = {s["bloque"]: s for s in previa if "variantes" in s and not s.get("aprobada") and not re.search(a.excluir, s["bloque"])}
        ids = set(retro)
    else:
        ids = pendientes(resultados)
    bloques = [base[i] for i in base if i in ids]
    if a.filtro:
        f = re.compile(a.filtro, re.IGNORECASE)
        bloques = [b for b in bloques if f.search(b.id) or f.search(b.pagina)]
    hechos_previos = set()
    if a.variantes.exists():
        hechos_previos = {json.loads(x)["bloque"] for x in a.variantes.read_text().splitlines() if x.strip() and "variantes" in json.loads(x)}
    bloques = [b for b in bloques if b.id not in hechos_previos]
    if a.limite:
        bloques = bloques[: a.limite]
    print(f"Redactando {len(bloques)} bloques con {a.modelo}…", flush=True)
    salida = asyncio.run(redactar_todos(bloques, resultados, a.modelo, a.proyecto or config["jueces"]["proyecto"], a.concurrencia, retro))
    a.variantes.parent.mkdir(parents=True, exist_ok=True)
    with a.variantes.open("a") as f:
        for r in salida:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    errores = sum("error" in r for r in salida)
    costo = sum(r.get("costo_usd", 0) for r in salida)
    limpias = sum(not v["problemas"] and not v["graves"] for r in salida for v in r.get("variantes", []))
    total = sum(len(r.get("variantes", [])) for r in salida)
    print(f"{len(salida)} bloques · {errores} errores · {limpias}/{total} variantes sin problemas de código · {costo:.4f} USD · {datetime.now():%H:%M}")


if __name__ == "__main__":
    main()
