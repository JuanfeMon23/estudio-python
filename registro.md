# Registro de entrenamiento — Python live coding

## Mapa de lo que se evalúa
1. Fundamentos: strings, listas, diccionarios, bucles  ← en curso
2. Algoritmos: iteración con estado, recursión, memoización (Fibonacci)
3. POO: clases, herencia, composición, clases abstractas
4. Diseño: patrones, capas, arquitectura

## Ejercicios
| # | Ejercicio | Área | Tiempo | Resultado |
|---|---|---|---|---|
| D1 | contar_palabras | Fundamentos | ~3 h | Resuelto (pistas nivel 1-2, `strip` buscado fuera de la doc) |

## Registro de errores
| # | Ejercicio | Qué pasó | Causa | Estado |
|---|---|---|---|---|
| E1 | D1 | Sobrescribí el dict con `split()` | No separar "lo que recorro" de "lo que acumulo" | Corregido |
| E2 | D1 | Usé `TypedDict` / `.get("palabra")` | Modelo mental de TS: dict como objeto, no como mapa | Corregido |
| E3 | D1 | Sin plan, asserts quitados y luego comentados | Escribir sin verificar; falsa confianza | **Patrón activo (x3)** |
| E4 | D1 | `print` en vez de `return` | Mostrar ≠ devolver | Corregido |

## Conceptos nuevos (repaso de memoria pendiente)
- `dict` como mapa: `d[clave] = valor`, `clave in d`, `d.get(clave, defecto)`
- `KeyError`: leer/sumar sobre una clave que no existe
- `str.lower()`, `str.strip(caracteres)`
- `assert`: comprobar que algo es verdad; si no, se detiene
- Cláusula de guarda + `continue`: descartar lo inválido al principio
- Leer la última línea del error: `TipoDeError: detalle`

## Observaciones de hábito
- Al atascarse aparece el impulso de abandonar → regla: una línea + `print`, ejecutar.
- Honestidad al no saber ("si respondo más, invento") → mantener.
