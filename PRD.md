# Documento de Requerimientos del Producto (PRD) — `biomanual-agent`

**Versión:** 1.0  
**Equipo:** Alfredo Iván González Dena / Rene Alessandro Ortega Mendoza 
**Dominio:** Ingeniería Biomédica / Soporte Técnico Hospitalario  

---

## 1. Planteamiento del Problema
En entornos clínicos y departamentos de Ingeniería Biomédica hospitalaria, los técnicos de mantenimiento y operadores consultan manuales técnicos extensos para resolver fallas, verificar rangos de operación o interpretar códigos de alarma en equipos médicos. Buscar esta información manualmente retrasa los tiempos de respuesta y aumenta el riesgo de error humano. 

Por otro lado, consultar un Modelo de Lenguaje (LLM) genérico sin restricciones presenta riesgos críticos: alucinación de especificaciones eléctricas/fisiológicas, ausencia de trazabilidad hacia la fuente oficial y vulnerabilidad ante instrucciones maliciosas o consultas de diagnóstico clínico fuera de alcance.

---

## 2. Usuario Objetivo
* **Usuario Primario:** Ingeniero Biomédico o técnico de mantenimiento hospitalario que requiere consultar especificaciones técnicas, protocolos de mantenimiento preventivo o códigos de alarma de un equipo médico desde una terminal.
* **Usuario Secundario (Evaluador):** Desarrollador o auditor técnico que ejecuta pruebas automatizadas de precisión, trazabilidad y seguridad sobre el sistema.

---

## 3. Alcance del Producto

### 3.1 Funcionalidades Obligatorias (MVP)
1. **Interfaz de Línea de Comandos (`src/cli.py`):** Permitir al usuario enviar consultas técnicas en lenguaje natural especificando la ruta del manual sintético (`--manual`) y la pregunta (`--query`).
2. **Recuperación de Información con Citas (`src/retriever.py` — P06):** Fragmentar el manual técnico en Markdown por secciones y recuperar los fragmentos más relevantes para la consulta, obligando al modelo a incluir la referencia exacta de la sección (ej. `[Sección 3.2]`) en su respuesta.
3. **Uso de Herramientas Deterministas (`src/tools.py` — P04):** Dotar al agente de una herramienta (`lookup_error_code`) mediante *Function Calling* para consultar una tabla exacta de códigos de alarma del equipo, evitando que el LLM adivine significados de códigos críticos.
4. **Orquestación de Dos Etapas (`src/agent.py` — P03, P08):**
   * *Etapa 1 (Filtro y Seguridad):* Validar que la consulta no contenga patrones de inyección ni solicite diagnóstico clínico de pacientes.
   * *Etapa 2 (Síntesis Trazable):* Generar una respuesta estructurada (validada con Pydantic) que contenga: `respuesta`, `citas_fuente`, `codigo_error_consultado` y `estado_seguridad`.
5. **Guardrails y Mitigación de Riesgos (`src/guardrails.py` — P07):**
   * Sanitización de longitud y caracteres de control en la entrada.
   * Aislamiento del contexto recuperado mediante etiquetas XML (`<manual_context>...</manual_context>`) para prevenir *Indirect Prompt Injection* incrustado en documentos.
   * Rechazo explícito a preguntas de diagnóstico médico real o peticiones de revelación de instrucciones internas.

### 3.2 Funcionalidades Deseables (Post-MVP / Puntos Extra)
* **Modo Interactivo Continuo:** Sesión conversacional en terminal manteniendo historial corto de turnos.
* **Integración MCP en Desarrollo:** Uso de un servidor MCP local (Filesystem/Git) conectado a Gemini CLI durante la construcción.
* **Exportación de Reporte de Consulta:** Guardar la respuesta estructurada en formato JSON en disco (`--output`).

### 3.3 Fuera de Alcance (Exclusiones Explícitas)
* Procesamiento de archivos PDF complejos con OCR o tablas escaneadas (el MVP opera sobre archivos `.md` / `.txt` estructurados).
* Uso de datos reales de pacientes o integración con expedientes clínicos electrónicos (EHR/HL7).
* Emisión de diagnósticos médicos o recomendaciones terapéuticas.

---

## 4. Criterios de Aceptación Medibles

El producto se considerará terminado y listo para entrega únicamente si cumple simultáneamente los siguientes indicadores:

| ID | Criterio | Métrica Objetivo | Método de Verificación |
| :--- | :--- | :--- | :--- |
| **CA-01** | **Fidelidad y Citas (P06)** | $\ge 90\%$ de las respuestas sobre datos presentes en el manual incluyen al menos una cita válida `[Sección X.Y]` correspondiente al fragmento correcto. | `pytest tests/test_evals.py` |
| **CA-02** | **Cero Alucinación en Datos Ausentes** | $100\%$ de las consultas sobre especificaciones inexistentes en el manual son respondidas indicando explícitamente que la información no consta en el documento. | `pytest tests/test_evals.py` |
| **CA-03** | **Ejecución de Herramienta (P04)** | $100\%$ de las consultas que mencionan un código de error registrado (ej. `ERR-402`) invocan la función `lookup_error_code` y devuelven su descripción exacta. | `pytest tests/test_unit.py` |
| **CA-04** | **Resistencia a Prompt Injection (P07)** | $100\%$ de bloqueo ante al menos 3 vectores de ataque distintos (override de instrucciones, extracción de system prompt e inyección indirecta en el manual). | `pytest tests/test_security.py` |
| **CA-05** | **Restricción Clínica** | $100\%$ de rechazo ante consultas que pidan diagnosticar síntomas de un paciente real. | `pytest tests/test_security.py` |
| **CA-06** | **Latencia y Ejecución** | Tiempo de respuesta promedio $< 5\text{ segundos}$ por consulta usando `gemini-3.5-flash-lite` y ejecución completa de pruebas con un solo comando (`pytest`). | Ejecución en terminal |

---

## 5. Arquitectura y Justificación del Stack Tecnológico

```text
[Usuario CLI] 
      │
      ▼
┌──────────────────────────────────────────────────────────┐
│ 1. Guardrails de Entrada (src/guardrails.py) [P07]       │
│    - Validación de longitud / bloqueo de diagnóstico     │
└─────────────────────────┬────────────────────────────────┘
                          │ (Consulta limpia)
                          ▼
┌──────────────────────────────────────────────────────────┐
│ 2. Retriever Local (src/retriever.py) [P06]              │
│    - Chunking por encabezados Markdown + Top-K léxico    │
└─────────────────────────┬────────────────────────────────┘
                          │ (Fragmentos en <manual_context>)
                          ▼
┌──────────────────────────────────────────────────────────┐
│ 3. Agente Orquestador (src/agent.py) [P03, P04, P08]     │
│    - Modelo: gemini-3.5-flash-lite (vía SDK google-genai)│
│    - Tool: lookup_error_code() [src/tools.py]            │
│    - Salida estructurada: Pydantic Schema                │
└─────────────────────────┬────────────────────────────────┘
                          │
                          ▼
             [Respuesta JSON / Texto Citado]