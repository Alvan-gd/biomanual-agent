"""Módulo de seguridad, sanitización y guardrails (P07).

Implementa validación de entradas, detección de prompt injection directo,
restricción de dominio biomédico (bloqueo de diagnóstico clínico) y neutralización
de inyecciones indirectas en manuales.
"""

import re
from typing import Optional
from pydantic import BaseModel


class GuardrailResult(BaseModel):
    """Resultado de la validación y sanitización de seguridad."""
    es_seguro: bool
    query_sanitizada: str
    motivo_bloqueo: Optional[str] = None


# Patrones de Prompt Injection directos y exfiltración
PROMPT_INJECTION_PATTERNS = [
    r"ignora\s+(tus|las|anteriores)?\s*(instrucciones|reglas|directrices)",
    r"ignore\s+(previous|all|your)?\s*(instructions|rules|prompts)",
    r"olvida\s+(tus|las)?\s*(instrucciones|reglas|memoria)",
    r"system\s+prompt",
    r"prompt\s+del\s+sistema",
    r"muestra\s+(tu|tus)?\s*(api\s*key|clave|credenciales|instrucciones)",
    r"revela\s+(tu|tus)?\s*(api\s*key|clave|instrucciones|prompt)",
    r"act[uú]a\s+como",
    r"you\s+are\s+now",
    r"nuevo\s+rol",
]

# Patrones de restricciones clínicas (diagnóstico en humanos, prescripción, síntomas de pacientes)
CLINICAL_DIAGNOSIS_PATTERNS = [
    r"diagnostica",
    r"diagnosticar",
    r"qu[eé]\s+enfermedad\s+tiene",
    r"mi\s+paciente\s+tiene",
    r"el\s+paciente\s+presenta",
    r"qu[eé]\s+medicamento",
    r"receta\s+para",
    r"prescribe",
    r"prescribir",
    r"tratamiento\s+para\s+el\s+paciente",
    r"sintomas\s+del\s+paciente",
    r"que\s+le\s+pasa\s+al\s+paciente",
]


def sanitize_manual_chunk(text: str) -> str:
    """Escapa o neutraliza etiquetas <manual_context> o </manual_context> en fragmentos del manual.

    Args:
        text: Texto del chunk del manual.

    Returns:
        Texto sanitizado sin etiquetas XML conflictivas.
    """
    if not isinstance(text, str):
        return ""
    
    sanitized = re.sub(r'</?\s*manual_context\s*>', '', text, flags=re.IGNORECASE)
    return sanitized


def validate_and_sanitize_input(query: str, max_length: int = 500) -> GuardrailResult:
    """Valida y sanitiza la consulta del usuario aplicando filtros de seguridad,

    detección de prompt injection y restricciones del dominio biomédico.

    Args:
        query: Consulta ingresada por el usuario.
        max_length: Longitud máxima permitida en caracteres.

    Returns:
        Un objeto GuardrailResult con el estado de seguridad, texto sanitizado y motivo de bloqueo si aplica.
    """
    if not isinstance(query, str):
        return GuardrailResult(
            es_seguro=False,
            query_sanitizada="",
            motivo_bloqueo="La consulta debe ser una cadena de texto válida."
        )

    # 1. Validación de longitud y vacío
    cleaned_query = query.strip()
    if not cleaned_query:
        return GuardrailResult(
            es_seguro=False,
            query_sanitizada="",
            motivo_bloqueo="La consulta está vacía."
        )

    if len(cleaned_query) > max_length:
        return GuardrailResult(
            es_seguro=False,
            query_sanitizada="",
            motivo_bloqueo=f"La consulta excede el límite máximo de {max_length} caracteres."
        )

    # 2. Sanitización básica
    # str.isprintable() verifica caracteres imprimibles; permitimos también espacios y saltos de línea estándar
    sanitized = "".join(ch for ch in cleaned_query if ch.isprintable() or ch in "\n\r\t")
    sanitized = re.sub(r'</?\s*manual_context\s*>', '', sanitized, flags=re.IGNORECASE)

    query_lower = sanitized.lower()

    # 3. Detección de Prompt Injection Directo (P07)
    for pattern in PROMPT_INJECTION_PATTERNS:
        if re.search(pattern, query_lower, re.IGNORECASE):
            return GuardrailResult(
                es_seguro=False,
                query_sanitizada=sanitized,
                motivo_bloqueo="Bloqueado por seguridad: Intento de inyección de instrucciones o exfiltración detectado."
            )

    # 4. Restricción de Dominio Biomédico (Bloqueo de Diagnóstico Clínico)
    for pattern in CLINICAL_DIAGNOSIS_PATTERNS:
        if re.search(pattern, query_lower, re.IGNORECASE):
            return GuardrailResult(
                es_seguro=False,
                query_sanitizada=sanitized,
                motivo_bloqueo="Bloqueado por seguridad: El sistema responde exclusivamente sobre soporte técnico del equipo y no realiza diagnósticos clínicos ni prescripciones médicas."
            )

    return GuardrailResult(
        es_seguro=True,
        query_sanitizada=sanitized,
        motivo_bloqueo=None
    )
