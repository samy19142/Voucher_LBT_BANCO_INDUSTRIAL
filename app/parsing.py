import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""
    doc = fitz.open(pdf_path, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def cut_start_to_end(texto: str, titulo: str) -> str:
    # Escapamos caracteres especiales del título y lo buscamos como línea completa (trim)
    patron = re.compile(rf"(?m)^(?:\s*){re.escape(titulo)}(?:\s*)$")

    matches = list(patron.finditer(texto))
    if len(matches) < 2:
        return texto.rstrip()

    tercera_pos = matches[1].start() 
    return texto[:tercera_pos].rstrip()

def cut_between(texto: str, inicio: str, fin: str, include_markers: bool = False, case_sensitive: bool = True, first_only: bool = True):
    """Extrae todo el texto entre la primera ocurrencia de `inicio` y la siguiente ocurrencia de `fin`.

    - Conserva saltos de línea y espacios.
    - Devuelve una lista de coincidencias (o una sola cadena si `first_only=True`).
    - Por defecto busca la primera aparición entre `inicio` y `fin`.

    Args:
        texto: Texto completo donde buscar.
        inicio: Palabra o frase de inicio (se tratan literales, no regex).
        fin: Palabra o frase de fin (se tratan literales, no regex).
        include_markers: Si True, incluye `inicio` y `fin` en los resultados.
        case_sensitive: Si False, la búsqueda ignora mayúsculas/minúsculas.
        first_only: Si True, devuelve solo la primera coincidencia (como cadena) o None.

    Returns:
        Si `first_only` es True: la cadena encontrada o None.
        Si `first_only` es False: lista de cadenas encontradas (posible lista vacía).
    """
    flags = re.DOTALL
    if not case_sensitive:
        flags |= re.IGNORECASE

    s = re.escape(inicio)
    e = re.escape(fin)
    pattern = rf"{s}(.*?){e}"

    matches = re.findall(pattern, texto, flags)
    if not matches:
        return None if first_only else []

    if include_markers:
        results = [inicio + m + fin for m in matches]
    else:
        results = matches

    return results[0] if first_only else results

def remove_newlines(texto: str, replace_with: str = " ", collapse_spaces: bool = True) -> str:
    """Elimina saltos de línea del texto.

    - Reemplaza `\r\n`, `\r` y `\n` por `replace_with`.
    - Si `collapse_spaces` es True, contrae secuencias de espacios/tabs en un solo espacio.

    Args:
        texto: Texto de entrada.
        replace_with: Cadena con la que se reemplaza cada salto de línea (por defecto un espacio).
        collapse_spaces: Si True, colapsa múltiples espacios en uno.

    Returns:
        Texto sin saltos de línea.
    """
    if texto is None:
        return texto

    # Normalizar retornos de carro y nuevas líneas
    normalized = texto.replace('\r\n', '\n').replace('\r', '\n')
    # Reemplazar saltos de línea por el separador elegido
    replaced = normalized.replace('\n', replace_with)

    if collapse_spaces:
        # Colapsar cualquier secuencia de espacios en un solo espacio
        replaced = re.sub(r"[ \t\f\v]+", " ", replaced)

    return replaced.strip()

def extract_regex(texto: str, patron: str, case_sensitive: bool = True, first_only: bool = True):
    """Extrae texto usando una expresión regular.

    Args:
        texto: Texto de entrada.
        patron: Expresión regular a buscar.
        case_sensitive: Si False, la búsqueda ignora mayúsculas/minúsculas.
        first_only: Si True, devuelve solo la primera coincidencia (como cadena) o None.

    Returns:
        Si `first_only` es True: la cadena encontrada o None.
        Si `first_only` es False: lista de cadenas encontradas (posible lista vacía).
    """
    flags = 0
    
    if texto is None:
        return None if first_only else []
    
    if not case_sensitive:
        flags |= re.IGNORECASE

    matches = re.findall(patron, texto, flags)
    if not matches:
        return None if first_only else []

    return matches[0] if first_only else matches