# Instrucciones Persistentes para Kilo Code

## Proyecto: Grado Superior Dirección de Cocina
Este archivo contiene instrucciones persistentes que se cargan automáticamente en cada conversación nueva con Kilo Code, asegurando consistencia y memoria DRY (Don't Repeat Yourself) en el flujo de trabajo.

## Descripción General
- **Objetivo**: Organizar y gestionar materiales educativos del curso "Grado Superior Dirección de Cocina".
- **Estructura**: Módulos con Estudio/UD1 y Tareas/Tarea1 o Caso1, conteniendo archivos de estudio, prompts, respuestas y documentos originales.
- **Idioma**: Todas las interacciones en español.

## Modos de Trabajo
- **prompt-tareas**: Crear prompts detallados para tareas. Recopilar preguntas generales (tono: conversacional motivador; perspectiva: estudiante; formato: lista numerada; elementos: ejemplos prácticos y referencias) y específicas por tarea.
- **tareas**: Realizar tareas usando prompts, generando respuestas en `respuesta_*.md`, verificando cumplimiento con documentos originales.
- **code**: Para organización de archivos, creación de carpetas, movimientos de archivos.

## Flujo de Trabajo Estándar
1. Identificar tarea nueva.
2. Cambiar a modo prompt-tareas, recopilar información iterativamente hasta prompt completo.
3. Cambiar a modo tareas, usar prompt para generar respuesta.
4. Verificar cumplimiento con documento original.
5. Organizar archivos en subcarpetas temáticas.
6. Actualizar este archivo si cambian procesos.

## Instrucciones Técnicas
- **Comandos en Windows CMD**: Usar `md` para crear directorios, `move` para mover archivos (uno por uno si falla múltiple).
- **Archivos**: Prompts en `prompt_*.md`, respuestas en `respuesta_*.md`, documentos originales como .docx/.pdf.
- **Verificación**: Comparar respuestas con requisitos en documentos originales para asegurar cobertura completa.

## Memoria Persistente
- Este archivo se actualiza con lecciones aprendidas, cambios en flujo o nuevas instrucciones.
- Mantener DRY: Evitar repetir explicaciones; referenciar este archivo.
- Si se inicia nueva conversación, revisar este archivo para contexto inmediato.

## Conversión Automática a PDF
- Al finalizar tareas realizadas en modo "tareas", convertir automáticamente la respuesta en `respuesta_*.md` a formato PDF usando Node.js y md-to-pdf, guardando el archivo resultante en la misma carpeta.
- Esto aplica a todas las tareas futuras sin necesidad de recordarlo explícitamente.

## Procesamiento Automático de Archivos
- **Conversión automática**: Al añadir PDFs a carpetas de Estudio, convertirlos automáticamente a TXT usando pdf_to_text.py. Al añadir DOCX a carpetas de Tareas, convertirlos automáticamente a TXT usando docx_to_text.py.
- **Creación automática de carpetas**: Al añadir archivos a carpetas generales de módulos (ej. Estudio o Tareas), detectar nuevas unidades/tareas y crear subcarpetas correspondientes (ej. UD1, Tarea1) si no existen.
- Para activar: Ejecutar el script `procesar_archivos.py` después de añadir archivos, o integrarlo en el flujo de trabajo de nuevas tareas.

Última actualización: 4 de diciembre de 2025.