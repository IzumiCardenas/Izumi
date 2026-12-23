#!/usr/bin/env python3
"""Protocolo de estado vivo de la Oficina de Izumi Cárdenas.

Actualiza docs/estado_oficina.json con el estado de un agente y, opcionalmente,
registra una entrega en el historial reciente.

Ejemplo:
  python3 scripts/actualizar_estado.py --agente especialista-planillas \
      --estado trabajando --tarea "Tareo de noviembre" --cliente textiles-del-sur
"""
import argparse
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

RUTA = Path(__file__).resolve().parent.parent / "docs" / "estado_oficina.json"
ESTADOS = ("trabajando", "reunion", "descansando", "cafeteria")
NOMBRES = {
    "maki-directora": "Maki",
    "especialista-planillas": "Kira",
    "especialista-talento": "Teru",
    "especialista-legal-comercial": "Hisaki",
    "especialista-marketing": "Neko",
    "especialista-diseno": "Shiro",
    "analista-datos": "Kuro",
    "coordinador-idiomas": "Itachi",
    "especialista-audio": "Oto",
    "especialista-clima": "Sora",
}
MAX_HISTORIAL = 30


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--agente", required=True, choices=sorted(NOMBRES))
    p.add_argument("--estado", required=True, choices=ESTADOS)
    p.add_argument("--tarea", default="", help="Descripción genérica de la tarea (es público)")
    p.add_argument("--cliente", default="", help="Carpeta del cliente, p. ej. textiles-del-sur")
    p.add_argument("--entrega", default="", help="Si se indica, se registra en el historial")
    p.add_argument("--no-cliente-activo", action="store_true",
                   help="No cambiar el cliente activo de la oficina")
    a = p.parse_args()

    datos = json.loads(RUTA.read_text(encoding="utf-8")) if RUTA.exists() else {}
    datos.setdefault("oficina", "Oficina de Izumi Cárdenas")
    agentes = datos.setdefault("agentes", [])
    historial = datos.setdefault("historial", [])
    ahora = datetime.now(ZoneInfo("America/Lima")).isoformat(timespec="seconds")

    registro = next((x for x in agentes if x.get("id") == a.agente), None)
    if registro is None:
        registro = {"id": a.agente, "nombre": NOMBRES[a.agente]}
        agentes.append(registro)
    registro.update(estado=a.estado, tarea=a.tarea or "Sin tarea asignada",
                    cliente=a.cliente or registro.get("cliente", ""), desde=ahora)

    if a.cliente and not a.no_cliente_activo and a.estado in ("trabajando", "reunion"):
        datos["cliente_activo"] = a.cliente
    if a.entrega:
        historial.insert(0, {"fecha": ahora, "agente": a.agente,
                             "cliente": a.cliente or registro.get("cliente", ""),
                             "entrega": a.entrega})
        del historial[MAX_HISTORIAL:]
    datos["actualizado"] = ahora

    RUTA.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[estado] {NOMBRES[a.agente]} -> {a.estado} | {registro['tarea']} | {registro['cliente']}")


if __name__ == "__main__":
    main()
