"""Pruebas unitarias deterministas para src/tools.py y componentes del agente."""

import pytest
from src.tools import lookup_error_code, ERROR_CODES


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
