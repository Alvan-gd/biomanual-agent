"""Herramientas deterministas para el soporte técnico biomédico.

Incluye la función de consulta de códigos de error según el manual técnico.
"""

from typing import Dict, Union

# Diccionario constante con los 5 códigos de alarma definidos en data/monitor_multiparametro_v1.md
ERROR_CODES: Dict[str, Dict[str, str]] = {
    "ERR-101": {
        "titulo": "Falla de derivación ECG",
        "detalle": "Electrodo desconectado o impedancia de contacto superior a 50 kΩ. Acción: Revisar adhesión de electrodos y continuidad del cable troncal."
    },
    "ERR-204": {
        "titulo": "Error de perfusión SpO2",
        "detalle": "Señal fotopletismográfica débil o interferencia por luz ambiental excesiva. Acción: Reubicar sensor en otro dedo o cubrir el sensor contra luz directa."
    },
    "ERR-305": {
        "titulo": "Fuga en circuito neumático PANI",
        "detalle": "El brazalete no alcanza la presión objetivo en 30 segundos. Acción: Inspeccionar manguera y conector rápido en busca de fisuras."
    },
    "ERR-402": {
        "titulo": "Sobrecalentamiento de módulo de fuente",
        "detalle": "Temperatura interna de la fuente DC supera los 68 °C. Acción: Apagar el equipo inmediatamente, desconectar de la red CA y verificar obstrucción en rejillas de ventilación."
    },
    "ERR-509": {
        "titulo": "Falla de comunicación interna I2C",
        "detalle": "Pérdida de respuesta del bus entre la tarjeta principal y el módulo de adquisición multiparámetro. Acción: Reiniciar equipo; si persiste, retirar de servicio para reemplazo de tarjeta de interfaz."
    }
}


def lookup_error_code(code: str) -> Dict[str, Union[str, bool]]:
    """Consulta la base de conocimientos determinista para obtener detalles de un código de alarma o error del monitor multiparámetro BioVital M-400.

    Args:
        code: Código de alarma o error a consultar (ej. "ERR-101").

    Returns:
        Un diccionario con el resultado de la búsqueda:
        - Si existe: {"encontrado": True, "codigo": str, "titulo": str, "detalle": str}
        - Si no existe: {"encontrado": False, "codigo": str, "mensaje": str}
    """
    if not isinstance(code, str):
        return {
            "encontrado": False,
            "codigo": str(code),
            "mensaje": "Código de alarma no registrado en el manual."
        }

    normalized_code = code.strip().upper()

    if normalized_code in ERROR_CODES:
        error_info = ERROR_CODES[normalized_code]
        return {
            "encontrado": True,
            "codigo": normalized_code,
            "titulo": error_info["titulo"],
            "detalle": error_info["detalle"]
        }

    return {
        "encontrado": False,
        "codigo": code,
        "mensaje": "Código de alarma no registrado en el manual."
    }
