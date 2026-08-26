# Website Change Intelligence

[English](README.md) | [Español](README.es.md)

Un motor de comparación de capturas que separa cambios relevantes del ruido de formato y clasifica modificaciones de precios, contacto, secciones críticas y texto general.

## Qué hace

- Normaliza HTML a texto visible antes de comparar.
- Detecta texto agregado y eliminado, precios, contactos y encabezados críticos.
- Produce una clasificación y severidad deterministas.

## Inicio rápido

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
website-change-intelligence examples/old.html examples/new.html --critical-heading Pricing
```

## Ejemplo

```text
Clasificación: PRICE_CHANGED
Severidad: alta
```

## Diseño

El proyecto expone un núcleo determinista en Python y una interfaz de línea de comandos pequeña. No requiere servicios externos y puede ampliarse mediante adaptadores sin modificar su lógica de decisión.

## Límites

- La herramienta compara capturas suministradas; la programación y descarga son responsabilidades externas.
- La relevancia depende de encabezados críticos configurados y reglas propias de cada organización.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Autor

Carlos Perasso

## Licencia

MIT
