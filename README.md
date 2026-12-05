# Oficina Virtual de Izumi Cárdenas 🐾

![Vista previa de la oficina](oficina-vista-previa.png)

Firma independiente de consultoría y gestión: **Recursos Humanos, Marketing, Diseño, Analítica de Datos y Legal/Comercial**.

- **Reglamento interno:** [`CLAUDE.md`](CLAUDE.md) (aislamiento de clientes y protocolo de estado vivo).
- **Equipo de 7 agentes:** [`.claude/agents/`](.claude/agents/) — Maki (Directora) + 6 especialistas.
- **Oficina pixel-art en vivo:** [`docs/index.html`](docs/index.html), que lee [`docs/estado_oficina.json`](docs/estado_oficina.json).
- **Actualizar estado:** `python3 scripts/actualizar_estado.py --agente <id> --estado <trabajando|reunion|descansando|cafeteria> --tarea "..." --cliente "..." [--entrega "..."]`

## Publicar en GitHub Pages
*Settings → Pages → Build and deployment → Deploy from a branch →* rama `main`, carpeta `/docs`.
La oficina quedará en `https://<usuario>.github.io/<repositorio>/`.

## Probar en local
```bash
cd docs && python3 -m http.server 8000
```
Abrir `http://localhost:8000` y pulsar **▶ Modo Demo** para ver a los gatitos moverse.
