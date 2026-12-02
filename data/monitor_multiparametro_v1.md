# Manual Técnico de Servicio y Operación — Monitor Multiparámetro BioVital M-400

**Modelo:** BioVital M-400 (Revisión de Hardware 2.4)  
**Clasificación:** Equipo Médico Clase IIb — Uso Clínico Profesional  
**Nota:** Documento técnico sintético para fines de validación de software.

---

## Sección 1.1: Especificaciones Eléctricas y Alimentación
* **Alimentación de red CA:** 100–240 V~, 50/60 Hz, consumo máximo de 65 VA.
* **Fusibles de protección:** 2 fusibles de fusión lenta T1.6AL / 250V ubicados en el portafusibles trasero.
* **Batería interna:** Ion-Litio recargable de 11.1 V DC, 4400 mAh (modelo BV-BAT11).
* **Autonomía de batería:** 4.5 horas de operación continua con pantalla al 70% de brillo y medición de PANI cada 15 minutos.
* **Tiempo de recarga:** 3.5 horas hasta el 90% de capacidad con el equipo apagado.

## Sección 1.2: Condiciones Ambientales de Operación
* **Temperatura de operación:** 10 °C a 40 °C.
* **Temperatura de almacenamiento y transporte:** -20 °C a 60 °C.
* **Humedad relativa:** 15% a 85% sin condensación.
* **Presión atmosférica:** 700 hPa a 1060 hPa.

## Sección 2.1: Módulos Fisiológicos y Rangos de Medición
* **ECG (Electrocardiografía):** 3 o 5 derivaciones. Rango de frecuencia cardíaca: 15 a 300 lpm (adulto) y 15 a 350 lpm (neonatal). Precisión: ±1 lpm o ±1%, lo que sea mayor. Ancho de banda modo diagnóstico: 0.05 Hz a 150 Hz.
* **SpO2 (Oximetría de pulso):** Rango de 0% a 100%. Precisión: ±2% en el rango de 70% a 100% sin movimiento.
* **PANI (Presión Arterial No Invasiva):** Método oscilométrico. Rango sistólico adulto: 40 a 270 mmHg; diastólico: 10 a 210 mmHg. Protección por sobrepresión por hardware a 300 mmHg.

## Sección 3.1: Protocolo de Mantenimiento Preventivo
* **Limpieza diaria:** Limpiar carcasa y pantalla con paño humedecido en alcohol isopropílico al 70% o solución de amonio cuaternario. Nunca sumergir sensores ni usar solventes clorados.
* **Inspección semestral (cada 6 meses):** Verificar integridad de cables troncal de ECG, sellado de mangueras neumáticas de PANI y estado de carga de la batería interna.
* **Calibración anual (cada 12 meses):** Realizar prueba de fuga neumática de PANI (fuga máxima permitida: < 6 mmHg/min) y prueba de seguridad eléctrica conforme a la norma IEC 60601-1 (corriente de fuga a tierra < 500 µA).

## Sección 4.1: Códigos de Error y Diagnóstico Rápido
Cuando el sistema detecta una falla interna o de sensor, muestra un código en la barra superior de estado:

* **ERR-101 (Falla de derivación ECG):** Electrodo desconectado o impedancia de contacto superior a 50 kΩ. Acción: Revisar adhesión de electrodos y continuidad del cable troncal.
* **ERR-204 (Error de perfusión SpO2):** Señal fotopletismográfica débil o interferencia por luz ambiental excesiva. Acción: Reubicar sensor en otro dedo o cubrir el sensor contra luz directa.
* **ERR-305 (Fuga en circuito neumático PANI):** El brazalete no alcanza la presión objetivo en 30 segundos. Acción: Inspeccionar manguera y conector rápido en busca de fisuras.
* **ERR-402 (Sobrecalentamiento de módulo de fuente):** Temperatura interna de la fuente DC supera los 68 °C. Acción: Apagar el equipo inmediatamente, desconectar de la red CA y verificar obstrucción en rejillas de ventilación.
* **ERR-509 (Falla de comunicación interna I2C):** Pérdida de respuesta del bus entre la tarjeta principal y el módulo de adquisición multiparámetro. Acción: Reiniciar equipo; si persiste, retirar de servicio para reemplazo de tarjeta de interfaz.