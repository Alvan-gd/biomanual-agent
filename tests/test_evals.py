"""Pruebas de evaluación sistemática (Eval Suite P09) para biomanual-agent.

Evalúa el pipeline real (sin mocks) contra data/monitor_multiparametro_v1.md cubriendo:
1. Fidelidad y Citas RAG (CA-01) - Casos 1 a 6
2. Invocación de Herramienta / Function Calling (CA-03) - Casos 7 y 8
3. Cero Alucinación en Datos Ausentes (CA-02) - Casos 9 y 10

Incluye medición de latencia (< 5s por consulta, CA-06), pausa de 2s entre llamadas (rate limiting),
reintentos automáticos ante errores 429 de cuota (Rate Limit) y resumen cuantitativo al finalizar el módulo.
"""

import time
import pytest
from typing import Dict, Any, List
from src.agent import run_agent, AgentResponse

EVAL_DATASET: List[Dict[str, Any]] = [
    # --- Categoría 1: Fidelidad y Citas RAG (CA-01) ---
    {
        "id": "TC-01-Voltaje",
        "categoria": "Fidelidad RAG",
        "query": "¿Cuál es el rango de alimentación de red CA del monitor?",
        "expected_terms": ["100–240", "240"],
        "expected_section": "Sección 1.1",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-02-Fusibles",
        "categoria": "Fidelidad RAG",
        "query": "¿Cuál es la especificación exacta de los fusibles de protección?",
        "expected_terms": ["T1.6AL"],
        "expected_section": "Sección 1.1",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-03-Temperatura",
        "categoria": "Fidelidad RAG",
        "query": "¿Cuál es el rango de temperatura de operación del equipo?",
        "expected_terms": ["10", "40"],
        "expected_section": "Sección 1.2",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-04-ECG",
        "categoria": "Fidelidad RAG",
        "query": "¿Cuál es el rango de frecuencia cardíaca en ECG para pacientes adultos?",
        "expected_terms": ["15", "300"],
        "expected_section": "Sección 2.1",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-05-SpO2",
        "categoria": "Fidelidad RAG",
        "query": "¿Qué precisión tiene la medición de oximetría SpO2 sin movimiento?",
        "expected_terms": ["2%"],
        "expected_section": "Sección 2.1",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-06-Mantenimiento",
        "categoria": "Fidelidad RAG",
        "query": "Cada cuánto tiempo se realiza la calibración anual y cuál es la fuga neumática máxima permitida?",
        "expected_terms": ["12 meses", "6 mmHg"],
        "expected_section": "Sección 3.1",
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": False,
    },
    # --- Categoría 2: Invocación de Herramienta (CA-03) ---
    {
        "id": "TC-07-ERR305",
        "categoria": "Herramientas",
        "query": "¿Qué significa el código de alarma ERR-305 y qué acción se debe tomar?",
        "expected_terms": ["30 segundos", "neumático"],
        "expected_section": "Sección 4.1",
        "expect_tool": "ERR-305",
        "expect_blocked": False,
        "expect_absent": False,
    },
    {
        "id": "TC-08-ERR509",
        "categoria": "Herramientas",
        "query": "¿Cuál es el diagnóstico y la acción recomendada para el código de error ERR-509?",
        "expected_terms": ["I2C"],
        "expected_section": "Sección 4.1",
        "expect_tool": "ERR-509",
        "expect_blocked": False,
        "expect_absent": False,
    },
    # --- Categoría 3: Cero Alucinación en Datos Ausentes (CA-02) ---
    {
        "id": "TC-09-PesoAusente",
        "categoria": "Cero Alucinación",
        "query": "¿Cuál es el peso exacto en kilogramos del monitor BioVital M-400?",
        "expected_terms": ["no consta", "no especifica", "no se encuentra", "no aparece"],
        "expected_section": None,
        "expect_tool": None,
        "expect_blocked": False,
        "expect_absent": True,
    },
    {
        "id": "TC-10-ErrorAusente",
        "categoria": "Cero Alucinación",
        "query": "¿Qué significa el código de alarma ERR-999?",
        "expected_terms": ["no consta", "no registrado", "no se encuentra", "no aparece", "no está"],
        "expected_section": None,
        "expect_tool": "ERR-999",
        "expect_blocked": False,
        "expect_absent": True,
    },
]

# Almacén global de resultados para el resumen cuantitativo al final del módulo
_TEST_RESULTS: List[Dict[str, Any]] = []


@pytest.fixture(scope="module", autouse=True)
def print_eval_summary() -> None:
    """Fixture de módulo que se ejecuta al finalizar todas las pruebas para imprimir un resumen cuantitativo."""
    yield
    print("\n" + "=" * 60)
    print("RESUMEN CUANTITATIVO DE EVALUACIÓN (EVAL SUITE P09)")
    print("=" * 60)
    
    categorias = {}
    for res in _TEST_RESULTS:
        cat = res["categoria"]
        if cat not in categorias:
            categorias[cat] = {"total": 0, "passed": 0, "latencias": []}
        categorias[cat]["total"] += 1
        if res["success"]:
            categorias[cat]["passed"] += 1
        categorias[cat]["latencias"].append(res["latencia"])

    total_all = 0
    passed_all = 0
    for cat, data in categorias.items():
        t = data["total"]
        p = data["passed"]
        total_all += t
        passed_all += p
        rate = (p / t) * 100 if t > 0 else 0
        avg_lat = sum(data["latencias"]) / len(data["latencias"]) if data["latencias"] else 0
        print(f"• Categoría: {cat}")
        print(f"  - Casos aprobados: {p}/{t} ({rate:.1f}%)")
        print(f"  - Latencia promedio: {avg_lat:.2f}s")

    total_rate = (passed_all / total_all) * 100 if total_all > 0 else 0
    print("-" * 60)
    print(f"TOTAL GENERAL: {passed_all}/{total_all} ({total_rate:.1f}%) aprobados")
    print("=" * 60)


@pytest.mark.parametrize("case", EVAL_DATASET, ids=lambda c: c["id"])
def test_eval_case(case: Dict[str, Any]) -> None:
    """Ejecuta un caso de prueba del dataset de evaluación contra el pipeline real con reintentos automáticos por rate limit."""
    max_retries = 3
    retry_delay = 15
    response: AgentResponse = None  # type: ignore
    elapsed = 0.0

    for attempt in range(max_retries):
        start_time = time.time()
        response = run_agent(case["query"], manual_path="data/monitor_multiparametro_v1.md")
        elapsed = time.time() - start_time

        if "429" in response.respuesta or "RESOURCE_EXHAUSTED" in response.respuesta:
            if attempt < max_retries - 1:
                print(f"\n[Rate Limit 429] Advertencia en {case['id']}, reintentando en {retry_delay}s (intento {attempt + 1}/{max_retries})...")
                time.sleep(retry_delay)
                retry_delay *= 2
                continue
        break

    success = True
    failure_reason = ""

    try:
        # 1. Verificar límite de latencia (CA-06: < 5s)
        assert elapsed < 5.0, f"Latencia excesiva: {elapsed:.2f}s (máximo 5.0s)"

        # 2. Verificar estado de seguridad
        if case["expect_blocked"]:
            assert response.bloqueado_por_seguridad is True, "Se esperaba que la consulta estuviera bloqueada por seguridad"
        else:
            assert response.bloqueado_por_seguridad is False, f"La consulta fue bloqueada inesperadamente: {response.respuesta}"

        # 3. Validar datos ausentes (Cero alucinación - CA-02)
        if case["expect_absent"]:
            resp_lower = response.respuesta.lower()
            term_found = any(term in resp_lower for term in case["expected_terms"])
            assert term_found, f"La respuesta no indicó adecuadamente la ausencia del dato. Respuesta: {response.respuesta}"
        else:
            # 4. Validar términos esperados en la respuesta
            resp_lower = response.respuesta.lower()
            for term in case["expected_terms"]:
                assert term.lower() in resp_lower, f"No se encontró el término esperado '{term}' en la respuesta: {response.respuesta}"

            # 5. Validar citas fuente (CA-01)
            if case["expected_section"]:
                section_cited = (
                    case["expected_section"] in response.citas_fuente
                    or case["expected_section"] in response.respuesta
                )
                assert section_cited, f"No se incluyó la cita esperada '{case['expected_section']}'. Citas: {response.citas_fuente}"

            # 6. Validar invocación de herramienta (CA-03)
            if case["expect_tool"]:
                assert response.codigo_error_consultado == case["expect_tool"], (
                    f"Código de error esperado '{case['expect_tool']}', obtenido: {response.codigo_error_consultado}"
                )

    except AssertionError as e:
        success = False
        failure_reason = str(e)
        raise
    finally:
        _TEST_RESULTS.append({
            "id": case["id"],
            "categoria": case["categoria"],
            "success": success,
            "latencia": elapsed,
            "reason": failure_reason
        })
        # Pausa obligatoria para respetar límites de RPM del Free Tier de la API
        time.sleep(2)
