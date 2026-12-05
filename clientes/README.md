# clientes/

Una subcarpeta **aislada** por cliente (`clientes/<nombre-cliente>/`, minúsculas, sin tildes, con guiones).
Nunca se cruza información, bases de datos ni plantillas entre clientes (ver `CLAUDE.md` §2).

Estructura obligatoria:

```
clientes/<nombre-cliente>/
├── ficha_cliente.md
├── insumos/
├── trabajo/
├── plantillas/
└── entregables/
```

Para crear un cliente nuevo:

```bash
c=nombre-cliente; mkdir -p clientes/$c/{insumos,trabajo,plantillas,entregables} && cp plantillas/ficha_cliente.md clientes/$c/ficha_cliente.md
```
