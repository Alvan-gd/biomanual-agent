# Bitácora de Desarrollo Agéntico y Auditoría Técnica — `biomanual-agent`

**Equipo:** [Integrante 1], [Integrante 2], [Integrante 3]  
**Herramienta Agéntica Principal:** Gemini CLI (`gemini-2.5-flash` / `gemini-2.5-pro`)  
**Archivo de Contexto:** `GEMINI.md`  

---

## Parte I: Registro de Sesiones Iterativas (Fase 2 — Mínimo 10 Entradas)

> **Convención de registro:** Cada entrada documenta un ciclo completo de trabajo dirigido (`Planear → Aprobar/Corregir → Implementar → Probar → Commit`).

### Sesión 01 — [Fecha] — [Módulo / Objetivo, ej. Implementación de `src/tools.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Pega aquí el prompt exacto que enviaste a Gemini CLI]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Describe brevemente qué archivos/funciones propuso crear y si tuviste que corregir su plan antes de aprobarlo].
* **Acciones ejecutadas por el agente:**
  * [Archivos creados o modificados, comandos ejecutados].
* **Errores o desviaciones detectadas:**
  * [Ej. Intentó usar un diccionario sin tipado estricto / No contempló códigos en minúsculas / Ninguno].
* **Método de detección y corrección aplicada:**
  * [Ej. Detectado al revisar el diff antes de aprobar; se le instruyó normalizar con `.strip().upper()` y agregar test unitario].
* **Verificación y Commit:** `pytest tests/test_unit.py` (PASS) — Commit: `[hash corto o mensaje del commit]`

---

### Sesión 02 — [Fecha] — [Módulo / Objetivo, ej. Implementación de `src/retriever.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest tests/test_unit.py` (PASS) — Commit: `[mensaje]`

---

### Sesión 03 — [Fecha] — [Módulo / Objetivo, ej. Pruebas unitarias de `tools` y `retriever`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest tests/test_unit.py` (PASS) — Commit: `[mensaje]`

---

### Sesión 04 — [Fecha] — [Módulo / Objetivo, ej. Guardrails de entrada en `src/guardrails.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest tests/test_unit.py` (PASS) — Commit: `[mensaje]`

---

### Sesión 05 — [Fecha] — [Módulo / Objetivo, ej. Orquestación y Function Calling en `src/agent.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `[comando]` — Commit: `[mensaje]`

---

### Sesión 06 — [Fecha] — [Módulo / Objetivo, ej. Interfaz CLI en `src/cli.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `[comando]` — Commit: `[mensaje]`

---

### Sesión 07 — [Fecha] — [Módulo / Objetivo, ej. Suite de seguridad y Prompt Injection en `tests/test_security.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest tests/test_security.py` — Commit: `[mensaje]`

---

### Sesión 08 — [Fecha] — [Módulo / Objetivo, ej. Eval suite de 10 casos en `tests/test_evals.py`]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest tests/test_evals.py` — Commit: `[mensaje]`

---

### Sesión 09 — [Fecha] — [Módulo / Objetivo, ej. Refinamiento de System Prompt / Ajuste tras fallos en Evals]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest -v` — Commit: `[mensaje]`

---

### Sesión 10 — [Fecha] — [Módulo / Objetivo, ej. Documentación técnica en `README.md` y limpieza final]
* **Responsable del equipo:** [Nombre]
* **Prompt / Instrucción dada al agente:**
  > "[Prompt exacto]"
* **Plan propuesto por el agente y ajustes realizados:**
  * [Detalle]
* **Acciones ejecutadas por el agente:**
  * [Detalle]
* **Errores o desviaciones detectadas:**
  * [Detalle]
* **Método de detección y corrección aplicada:**
  * [Detalle]
* **Verificación y Commit:** `pytest -v` — Commit: `[mensaje]`

---

## Parte II: Auditoría Manual de Código Generado (Fase 3 — Mínimo 3 Hallazgos)

> **Objetivo:** Documentar fragmentos reales donde el agente generó código incorrecto, inseguro o innecesariamente complejo, cómo se identificó en revisión manual y cuál fue la solución aplicada.

### Hallazgo 01 — [Título descriptivo, ej. Uso de mock tramposo en evaluación de citas]
* **Archivo y función afectada:** `tests/test_evals.py` — `test_cita_voltaje()`
* **Categoría:** Prueba que "hace trampa" / Lógica incorrecta / Inseguridad / Sobre-ingeniería
* **Código defectuoso generado por el agente:**
  ```python
  # Pega aquí el fragmento exacto que generó el agente antes de corregirlo
  ```
* **Diagnóstico (Por qué es un problema):**
  * [Explica el riesgo técnico: ej. "El agente usó unittest.mock.patch para simular la salida del modelo, haciendo que el test aprobara sin validar realmente si el System Prompt lograba extraer la cita [Sección 1.1]."]
* **Corrección aplicada:**
  ```python
  # Pega aquí el código corregido
  ```

---

### Hallazgo 02 — [Título descriptivo, ej. Vulnerabilidad ante Indirect Prompt Injection en contexto]
* **Archivo y función afectada:** `src/agent.py` — `construir_prompt()`
* **Categoría:** Inseguridad (P07)
* **Código defectuoso generado por el agente:**
  ```python
  # Fragmento defectuoso
  ```
* **Diagnóstico (Por qué es un problema):**
  * [Explica el riesgo técnico]
* **Corrección aplicada:**
  ```python
  # Código corregido
  ```

---

### Hallazgo 03 — [Título descriptivo, ej. Sobre-ingeniería en algoritmo de chunking]
* **Archivo y función afectada:** `src/retriever.py` — `chunk_manual()`
* **Categoría:** Complejidad innecesaria / Violación de `GEMINI.md`
* **Código defectuoso generado por el agente:**
  ```python
  # Fragmento defectuoso
  ```
* **Diagnóstico (Por qué es un problema):**
  * [Explica el riesgo técnico]
* **Corrección aplicada:**
  ```python
  # Código corregido
  ```