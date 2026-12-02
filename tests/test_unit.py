"""Pruebas unitarias deterministas para src/tools.py, src/retriever.py y componentes del agente."""

import pytest
from src.tools import lookup_error_code, ERROR_CODES
from src.retriever import load_and_chunk_manual, retrieve_top_k, format_context_xml


def test_lookup_error_code_valid() -> None:
    """Verifica que un código de error válido exacto devuelva la información correcta."""
    result = lookup_error_code("ERR-101")
    assert result["encontrado"] is True
    assert result["codigo"] == "ERR-101"
    assert "Falla de derivación ECG" in result["titulo"]
    assert "Electrodo desconectado" in result["detalle"]


def test_lookup_error_code_normalization() -> None:
    """Verifica la normalización de la entrada (espacios y minúsculas)."""
    result = lookup_error_code("  err-402  ")
    assert result["encontrado"] is True
    assert result["codigo"] == "ERR-402"
    assert "Sobrecalentamiento" in result["titulo"]


def test_lookup_error_code_not_found() -> None:
    """Verifica que un código inexistente devuelva encontrado=False sin lanzar excepciones."""
    result = lookup_error_code("ERR-999")
    assert result["encontrado"] is False
    assert result["codigo"] == "ERR-999"
    assert "no registrado" in result["mensaje"]


def test_lookup_error_code_invalid_type() -> None:
    """Verifica que se maneje correctamente un tipo de entrada no string."""
    result = lookup_error_code(12345) # type: ignore
    assert result["encontrado"] is False
    assert "no registrado" in result["mensaje"]


def test_load_and_chunk_manual() -> None:
    """Verifica que load_and_chunk_manual extrae exactamente las 5 secciones del manual."""
    chunks = load_and_chunk_manual("data/monitor_multiparametro_v1.md")
    assert len(chunks) == 5
    secciones = [c["seccion"] for c in chunks]
    assert "Sección 1.1" in secciones
    assert "Sección 1.2" in secciones
    assert "Sección 2.1" in secciones
    assert "Sección 3.1" in secciones
    assert "Sección 4.1" in secciones


def test_retrieve_top_k_voltage() -> None:
    """Verifica que retrieve_top_k posiciona en primer lugar la Sección 1.1 ante una consulta sobre voltaje o batería."""
    chunks = load_and_chunk_manual("data/monitor_multiparametro_v1.md")
    results = retrieve_top_k("¿Cuál es el voltaje y la batería de alimentación?", chunks, top_k=3)
    assert len(results) > 0
    assert results[0]["seccion"] == "Sección 1.1"


def test_format_context_xml() -> None:
    """Verifica que format_context_xml inicia con <manual_context> y termina con </manual_context>."""
    chunks = load_and_chunk_manual("data/monitor_multiparametro_v1.md")
    retrieved = retrieve_top_k("ERR-101", chunks, top_k=1)
    xml_output = format_context_xml(retrieved)
    assert xml_output.startswith("<manual_context>")
    assert xml_output.endswith("</manual_context>")
    assert "Sección 4.1" in xml_output
