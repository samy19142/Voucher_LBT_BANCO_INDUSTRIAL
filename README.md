# Proyecto Voucher LBTR

Pequeño proyecto para extraer y procesar texto de PDFs (ej. vouchers).

**Requisitos**
- Python 3.8+
- PyMuPDF (fitz)

Instalación rápida:

```bash
pip install pymupdf
```

**Archivos principales**
- [main.py](main.py): script principal de ejemplo para extraer texto y guardar salida.
- [app/parsing.py](app/parsing.py): contiene utilidades de parsing:
  - `extract_text_from_pdf(pdf_path)` – extrae texto de PDF.
  - `cut_start_to_end(texto, titulo)` – recorta hasta la segunda aparición del título.
  - `cut_between(texto, inicio, fin, ...)` – extrae texto entre dos marcadores (preserva saltos de línea).
  - `remove_newlines(texto, replace_with=' ', collapse_spaces=True)` – elimina/reemplaza saltos de línea y opcionalmente colapsa espacios.

**Uso**

Ejecutar el ejemplo principal:

```bash
python main.py
```

Ejemplos (desde un intérprete Python):

```python
from app.parsing import cut_between, remove_newlines

with open('bloques.txt', 'r', encoding='utf-8') as f:
    texto = f.read()

# Obtener la primera coincidencia entre dos marcadores
resultado = cut_between(texto, 'INICIO_MARCADOR', 'FIN_MARCADOR', include_markers=False, case_sensitive=False, first_only=True)
print(resultado)

# Eliminar saltos de línea
sin_saltos = remove_newlines(texto, replace_with=' ', collapse_spaces=True)
print(sin_saltos[:300])
```

Si quieres, puedo:
- Añadir un `requirements.txt` y un ejemplo más detallado.
- Ajustar la función `remove_newlines` para preservar dobles saltos de párrafo.
- Crear tests unitarios para las funciones de `app/parsing.py`.
