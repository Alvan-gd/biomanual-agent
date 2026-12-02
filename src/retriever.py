"""Módulo de recuperación de información (RAG local — P06).

Incluye carga, chunking por secciones Markdown, búsqueda por relevancia léxica (Top-K)
y formateo estricto con etiquetas XML <manual_context>.
"""

import re
from pathlib import Path
from typing import Dict, List


def load_and_chunk_manual(file_path: str) -> List[Dict[str, str]]:
    """Lee un archivo Markdown de manual técnico y lo divide en chunks por cada encabezado de nivel 2 (##).

    Args:
        file_path: Ruta al archivo Markdown del manual.

    Returns:
        Una lista de diccionarios con llaves 'seccion', 'titulo' y 'contenido'.

    Raises:
        FileNotFoundError: Si el archivo no existe.
    """
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"El archivo de manual no existe en la ruta: {file_path}")

    text = path.read_text(encoding="utf-8")
    
    # Dividir por encabezados de nivel 2 (## )
    parts = re.split(r'\n(?=## )', text)
    
    chunks: List[Dict[str, str]] = []
    for part in parts:
        part = part.strip()
        if not part.startswith("## "):
            continue
        
        lines = part.split("\n", 1)
        header_line = lines[0].lstrip("#").strip()
        content = lines[1].strip() if len(lines) > 1 else ""
        
        # Extraer identificador de sección (ej. "Sección 1.1") y título
        match = re.match(r'^(Sección\s+[\d\.]+)(?::\s*(.+))?', header_line, re.IGNORECASE)
        if match:
            seccion = match.group(1).strip()
            titulo = match.group(2).strip() if match.group(2) else header_line
        else:
            seccion = header_line.split(":")[0].strip()
            titulo = header_line
            
        chunks.append({
            "seccion": seccion,
            "titulo": titulo,
            "contenido": f"## {header_line}\n{content}"
        })
        
    return chunks


def retrieve_top_k(query: str, chunks: List[Dict[str, str]], top_k: int = 3) -> List[Dict[str, str]]:
    """Calcula la relevancia léxica de los chunks respecto a la consulta y devuelve los top_k más relevantes.

    Args:
        query: Consulta técnica del usuario.
        chunks: Lista de chunks del manual.
        top_k: Número máximo de chunks a retornar.

    Returns:
        Lista de los top_k chunks más relevantes ordenados de mayor a menor relevancia.
    """
    if not query or not chunks:
        return chunks[:top_k]

    stop_words = {"el", "la", "los", "las", "un", "una", "de", "del", "a", "en", "y", "o", "que", "es", "cuál", "cuáles", "por", "para", "con"}
    query_clean = re.sub(r'[^\w\s]', ' ', query.lower())
    query_tokens = [t for t in query_clean.split() if t not in stop_words and len(t) > 2]

    scored_chunks = []
    for chunk in chunks:
        score = 0
        seccion_lower = chunk["seccion"].lower()
        titulo_lower = chunk["titulo"].lower()
        contenido_lower = chunk["contenido"].lower()

        # Puntuación por coincidencia de códigos de alarma (ej. ERR-101)
        for token in query_tokens:
            if token.startswith("err") or token in ["err-101", "err-204", "err-305", "err-402", "err-509"]:
                if token in contenido_lower or token in titulo_lower:
                    score += 20
            if token in titulo_lower or token in seccion_lower:
                score += 8
            if token in contenido_lower:
                count = contenido_lower.count(token)
                score += count * 2

        scored_chunks.append((score, chunk))

    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    # Filtrar chunks con puntuación > 0, o si todos tienen 0, devolver los top_k originales
    filtered = [chunk for score, chunk in scored_chunks if score > 0]
    if not filtered:
        filtered = [chunk for _, chunk in scored_chunks]

    return filtered[:top_k]


def format_context_xml(chunks: List[Dict[str, str]]) -> str:
    """Formatea los chunks recuperados envolviéndolos estrictamente en etiquetas XML <manual_context>.

    Args:
        chunks: Lista de chunks recuperados.

    Returns:
        String formateado con etiquetas XML y citas de sección.
    """
    xml_lines = ["<manual_context>"]
    for chunk in chunks:
        xml_lines.append(f"--- [{chunk['seccion']}: {chunk['titulo']}] ---")
        xml_lines.append(chunk["contenido"])
        xml_lines.append("")
    xml_lines.append("</manual_context>")
    return "\n".join(xml_lines).strip()
