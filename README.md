# TP Integrador - Arquitectura de la Computación

## Descripción

Este proyecto corresponde al Trabajo Práctico Integrador de la materia Arquitectura de la Computación.

El sistema procesa información de compras de un supermercado, permitiendo ordenar registros por sucursal y generar estadísticas sobre los productos adquiridos.

## Tecnologías utilizadas

* Python 3.10
* Git
* GitHub
* GitHub Actions
* Pytest

## Estructura del proyecto

```text
.
├── scripts_unidos.py
├── requirements.txt
├── tests/
│   └── test_scripts_unidos.py
└── .github/
    └── workflows/
        └── ci.yml
```

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/celestedallago/tp-integrador.git
cd tp-integrador
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python scripts_unidos.py
```

## Ejecución de pruebas

```bash
python -m pytest
```

## Integración Continua

Se implementó una pipeline de GitHub Actions que:

* Instala las dependencias del proyecto.
* Ejecuta automáticamente los tests unitarios.
* Valida los cambios realizados mediante Pull Requests.

## Flujo de trabajo

Para el desarrollo se utilizó:

* Rama principal protegida (`main`).
* Ramas secundarias para cada modificación.
* Pull Requests para integrar cambios.
* Validaciones automáticas mediante GitHub Actions.

## Autor

Celeste Dal Lago
