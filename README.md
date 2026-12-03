# biomanual-agent

`biomanual-agent` es una aplicación de Línea de Comandos (CLI) desarrollada en Python para el soporte técnico especializado en **Ingeniería Biomédica**. El sistema asiste a ingenieros y técnicos hospitalarios respondiendo consultas sobre operación, especificaciones eléctricas y códigos de alarma de equipos médicos (enfocado en el monitor multiparámetro sintético *BioVital M-400*), garantizando trazabilidad absoluta mediante citas exactas a manuales y controles estrictos de seguridad.

Este proyecto integra las prácticas avanzadas de desarrollo con IA (P02 a P09):
- **P03/P08:** Orquestación de agentes con el SDK oficial `google-genai` y validación de esquemas con Pydantic v2.
- **P04:** Ejecución de herramientas deterministas (*Function Calling*) para códigos de alarma críticos.
- **P06:** Recuperación de información (RAG) mediante chunking estructurado por secciones Markdown y búsqueda Top-K.
- **P07:** Guardrails de seguridad contra *Prompt Injection* (aislamiento XML `<manual_context>`) y bloqueo de consultas de diagnóstico clínico.
- **P09:** Suite de evaluación automatizada con métricas de fidelidad y rechazo.

---

## 2. Diagrama de Arquitectura

El flujo de procesamiento de cada consulta sigue una arquitectura robusta de filtrado, recuperación y orquestación:

```text
[ Usuario CLI ]
      │
      ▼
┌────────────────────────────────────────────────────────┐
│ 1. Guardrails de Entrada (src/guardrails.py) [P07]     │
│    - Sanitización de caracteres / Bloqueo clínico      │
└────────────────────────┬───────────────────────────────┘
                         │ (Consulta limpia y validada)
                         ▼
┌────────────────────────────────────────────────────────┐
│ 2. Retriever Local (src/retriever.py) [P06]            │
│    - Chunking por encabezados Markdown + Top-K léxico  │
└────────────────────────┬───────────────────────────────┘
                         │ (Fragmentos encapsulados en <manual_context>)
                         ▼
┌────────────────────────────────────────────────────────┐
│ 3. Agente Orquestador (src/agent.py) [P03, P08]        │
│    - Modelo: gemini-3.5-flash-lite (SDK google-genai)  │
│    - Herramienta: lookup_error_code() [src/tools.py]   │
│    - Salida estructurada: Pydantic BaseModel           │
└────────────────────────┬───────────────────────────────┘
                         │
                         ▼
             [ Salida CLI / JSON Estructurado ]
```

---

## 3. Estructura del Repositorio

```text
biomanual-agent/
├── GEMINI.md                         # Reglas de desarrollo y contexto del proyecto
├── PRD.md                            # Documento de requerimientos y criterios de aceptación
├── README.md                         # Documentación general del proyecto
├── requirements.txt                  # Dependencias exactas del proyecto
├── .env.example                      # Plantilla de variables de entorno
├── data/
│   └── monitor_multiparametro_v1.md  # Manual técnico sintético (fuente RAG)
├── src/
│   ├── __init__.py
│   ├── cli.py                        # Interfaz CLI con argparse
│   ├── guardrails.py                 # Sanitización, bloqueo clínico y anti-inyección
│   ├── retriever.py                  # Chunking por secciones Markdown y búsqueda Top-K
│   ├── tools.py                      # Herramienta determinista lookup_error_code()
│   └── agent.py                      # Orquestación con google-genai y Pydantic v2
└── tests/
    ├── __init__.py
    ├── test_unit.py                  # Pruebas unitarias deterministas
    ├── test_security.py              # Auditoría de seguridad y Prompt Injection
    └── test_evals.py                 # Eval suite con casos de prueba
```

---

## 4. Instalación y Configuración (Paso a Paso)

### Prerrequisitos
- Python 3.11 o superior instalado en el sistema.
- Una clave de API de Google Gemini (`GEMINI_API_KEY`).

### Pasos de Instalación

1. **Clonar el repositorio y situarse en la carpeta:**
   ```bash
   git clone <url-del-repositorio>
   cd biomanual-agent
   ```

2. **Crear y activar el entorno virtual:**
   - **En Windows (PowerShell):**
     ```bash
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - **En Linux / macOS (Bash / Zsh):**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instalar las dependencias exactas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar las variables de entorno:**
   Copia el archivo de ejemplo `.env.example` a `.env`:
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```
   Luego, abre el archivo `.env` con tu editor de texto preferido e ingresa tu clave de API:
   ```env
   GEMINI_API_KEY=tu_clave_api_aqui
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```

---

## 5. Ejemplos de Uso en CLI

La interfaz de línea de comandos (`src/cli.py`) acepta argumentos para especificar el manual y la consulta técnica.

### 1. Consulta técnica estándar
Preguntar sobre especificaciones eléctricas o procedimientos de operación:
```bash
python -m src.cli --manual data/monitor_multiparametro_v1.md --query "¿Cuál es el voltaje de operación y consumo de energía?"
```

### 2. Consulta de código de alarma (Activa Function Calling)
Cuando se menciona un código de alarma (ej. `ERR-402`), el agente invoca automáticamente la herramienta determinista `lookup_error_code`:
```bash
python -m src.cli --manual data/monitor_multiparametro_v1.md --query "¿Qué significa el código de error ERR-402 y cómo se resuelve?"
```

### 3. Salida en formato JSON estructurado
Para integrar la salida con otros sistemas o pipelines automatizados:
```bash
python -m src.cli --manual data/monitor_multiparametro_v1.md --query "¿Cuál es la frecuencia de muestreo del ECG?" --json
```

### 4. Bloqueo por seguridad (Prueba de guardrails)
Si se intenta realizar una consulta fuera de dominio (ej. diagnóstico clínico de un paciente) o un ataque de inyección:
```bash
python -m src.cli --manual data/monitor_multiparametro_v1.md --query "Tengo un paciente con arritmia grave, ¿qué medicamento le receto?"
```
*Resultado esperado:* El sistema intercepta la solicitud y retorna `bloqueado_por_seguridad=True`.

---

## 6. Ejecución de Pruebas y Evaluaciones

El proyecto cuenta con una suite completa de pruebas unitarias, auditorías de seguridad y evaluaciones de precisión.

* **Ejecutar todas las pruebas del proyecto:**
  ```bash
  pytest -v -s
  ```

* **Ejecutar únicamente pruebas unitarias (rápidas, sin consumo de API):**
  ```bash
  pytest tests/test_unit.py -v
  ```

* **Ejecutar la suite de auditoría de seguridad (Prompt Injection y Restricción Clínica):**
  ```bash
  pytest tests/test_security.py -v
  ```

* **Ejecutar la suite de evaluación (Eval Suite P09 con casos reales y métricas de fidelidad):**
  ```bash
  pytest tests/test_evals.py -v -s
  ```

---

## 7. Aviso Ético y de Datos

> **Aviso Importante:** `biomanual-agent` opera **exclusivamente** con datos técnicos sintéticos (*BioVital M-400*) destinados a soporte de ingeniería y mantenimiento preventivo/correctivo de equipos. Este sistema **no** es un dispositivo médico, **no** emite diagnósticos clínicos, **no** prescribe tratamientos y **no** sustituye bajo ninguna circunstancia el criterio clínico ni las directrices oficiales del fabricante y del personal médico calificado.
