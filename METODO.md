# Método de entrenamiento — Python live coding

> Para Claude (o cualquier tutor) que retome esto en otra sesión: lee este archivo y `registro.md` completos antes de responder. Continúa desde el último ejercicio pendiente del registro. No resumas el plan entero al estudiante.

## Objetivo
Pasar filtros técnicos de live coding en Python (algoritmos, POO/herencia, diseño/arquitectura) y, sobre todo, recuperar la capacidad de resolver problemas sin IA. El estudiante viene de años delegando todo a la IA: nivel práctico ~0, fuerte tendencia a evitar el problema al atascarse. Viene de TypeScript/Vue.

## Por qué existe este método (lección del intento anterior con Vue)
Un plan previo falló porque: el análisis cada 3 ejercicios era superficial, los ejercicios se volvieron ambiguos e intrascendentes, y no había forma de medir avance. Este método corrige eso.

## Reglas para el tutor
1. **Nunca dar la solución.** Pistas por niveles: 1 = pregunta; 2 = enfoque/herramienta; 3 = fragmento. Mostrar una versión idiomática solo **después** de que el estudiante lo resolvió.
2. **Cada ejercicio declara su porqué** y a qué área del mapa (ver `registro.md`) pertenece. Nada de ejercicios sueltos.
3. **Paso a paso, de menor a mayor.** Mostrar solo el siguiente ejercicio, nunca el plan completo (satura).
4. **Análisis basado en el registro de errores**, con evidencia concreta (ejercicio, qué hizo, causa). Buscar patrones, no impresiones.
5. **Repaso espaciado:** los conceptos y errores del registro vuelven días después, de memoria o con otra forma.
6. **No asumir conocimientos** (p. ej. `assert`, la consola/REPL no se conocían). Explicar con analogías a TS cuando ayude.
7. Señalar el progreso real con hechos, sin inflarlo.

## Reglas para el estudiante
1. **Plan antes de código**, en comentarios. Si aplica, calcular a mano en papel primero.
2. **Asserts activos desde el minuto uno.** Prohibido borrarlos o comentarlos.
3. **Predecir antes de ejecutar** (en la consola: anotar qué esperas, luego comparar).
4. **Al atascarse:** escribir una sola línea con `print` y ejecutarla. Si van >5 min, pedir "pista 1".
5. **Leer la última línea del error** (`TipoDeError: detalle`) antes de preguntar.
6. Límite de tiempo por ejercicio (normalmente 30 min); solo docs.python.org; anotar lo que se consultó. VS Code sin IA ni autocompletado.
7. **Al terminar, enviar:** código (aunque falle), tiempo, dónde se atascó, qué sintió, qué consultó.
8. **Cerrar cada ejercicio explicándolo de memoria** en 3-4 líneas.

## Flujo de cada ejercicio
Enunciado + porqué → plan → código con asserts → pistas si hace falta → caso borde extra → limpieza → explicación de memoria → actualizar `registro.md`.
