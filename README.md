# Urban Scooter: automatización de pruebas

Plantilla del proyecto final de automatización del bootcamp de QA de TripleTen.

En este proyecto vas a automatizar una prueba de regresión del flujo de creación de pedidos de Urban Scooter. La prueba completa los formularios de datos del cliente y del alquiler con datos válidos, envía el pedido y verifica que se haya creado correctamente.

## Estructura del proyecto

El proyecto sigue el patrón **Page Object Model (POM)**:

```
QA-Latam_Final_Automation/
├── pages/
│   ├── base_page.py       # Métodos reutilizables y esperas explícitas
│   ├── home_page.py       # Página de inicio
│   ├── customer_page.py   # Formulario de datos del cliente
│   └── rental_page.py     # Formulario de datos del alquiler
├── data.py                # URL de la aplicación y datos de prueba
└── main.py                # Prueba automatizada
```

- `pages/`: clases de página, localizadores y métodos para interactuar con la aplicación.
- `data.py`: URL de la aplicación y datos de prueba.
- `main.py`: prueba automatizada.

## Requisitos

- Python 3
- PyCharm (u otro IDE)
- Google Chrome
- Selenium y pytest

## Configuración

1. Clona este repositorio y ábrelo en PyCharm.
2. Crea un entorno virtual de Python para el proyecto. La carpeta `.venv` se crea automáticamente.
3. Instala las dependencias en el entorno virtual:

   ```bash
   pip install selenium pytest
   ```

4. Inicia el servidor desde la plataforma y copia la URL de Urban Scooter generada para tu sesión.
5. En `data.py`, sustituye el valor de `URBAN_SCOOTER_URL` por esa URL. Añade `?lng=es` al final para cargar la aplicación en español, por ejemplo: `https://tu-servidor.com?lng=es`.
6. Guarda en `data.py` los datos válidos del cliente y del alquiler que vayas a usar en tu prueba.

## Ejecutar la prueba

Desde la raíz del proyecto:

```bash
pytest main.py
```

## Entrega

Haz `commit` y `push` de tus cambios a tu repositorio de GitHub y envía el enlace en la plataforma.
