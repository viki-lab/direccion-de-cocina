# Guía del Proyecto: Grado Superior Dirección de Cocina

## Descripción del Proyecto
Este proyecto organiza y gestiona los materiales educativos del curso "Grado Superior Dirección de Cocina". Incluye módulos temáticos con contenido de estudio y tareas prácticas. El objetivo es facilitar el aprendizaje autónomo mediante la creación de prompts detallados para tareas y su posterior realización, verificando el cumplimiento de los requisitos originales.

## Estructura de Carpetas
La estructura del proyecto está organizada por módulos, cada uno con subcarpetas temáticas:

- **Módulos principales**:
  - Control del aprovisionamiento de materias primas
  - Digitalización aplicada a los sectores productivos
  - Gestión de la calidad y de la seguridad e higiene alimentaria
  - Inglés
  - Itinerario para la empleabilidad
  - Procesos de elaboración culinaria
  - Procesos de preelaboración y conservación en cocina
  - Sostenibilidad aplicada al sistema productivo

- **Dentro de cada módulo**:
  - **Estudio/**: Contiene subcarpetas por unidad (ej. UD1/) con archivos de estudio (resumenes, PDFs, TXTs).
  - **Tareas/**: Contiene subcarpetas por tarea (ej. Tarea1/, Caso1/) con el documento de tarea, prompt, respuesta y elaboraciones.

Ejemplo:
```
Grado_Superior_Direccion_Cocina/
├── Control del aprovisionamiento de materias primas/
│   ├── Estudio/
│   │   └── UD1/
│   │       ├── resumen_tema1.html
│   │       ├── resumen_tema1.md
│   │       ├── UD1_Seleccion de Materias Primas.pdf
│   │       └── UD1_Seleccion de Materias Primas.txt
│   └── Tareas/
│       └── Tarea1/
│           ├── elaboraciones_tarea1.md
│           ├── prompt_tarea1.md
│           ├── Tarea1_UD1.docx
│           └── respuesta_tarea1.md
```

## Modos de Trabajo
- **prompt-tareas**: Modo para crear prompts detallados para tareas educativas. Se recopilan preguntas generales (tono, perspectiva, formato, elementos adicionales) y específicas por tarea, generando instrucciones precisas para el AI.
- **tareas**: Modo para realizar tareas usando los prompts creados. Se genera la respuesta completa, verificando cumplimiento con documentos originales.

## Flujo de Trabajo
1. **Crear Prompts**: Usar modo prompt-tareas para cada tarea nueva, recopilando información iterativamente hasta tener un prompt completo.
2. **Realizar Tareas**: Usar modo tareas para ejecutar la tarea basada en el prompt, generando respuestas en archivos `respuesta_*.md`.
3. **Verificar Cumplimiento**: Comparar la respuesta con el documento original de la tarea para asegurar que cubre todos los requisitos.
4. **Organizar Archivos**: Mantener la estructura de carpetas, moviendo archivos a subcarpetas temáticas cuando sea necesario.

## Instrucciones Técnicas
- **Sistema Operativo**: Windows 10, con VS Code como entorno de desarrollo.
- **Comandos**: Usar CMD para operaciones de archivos (md para crear directorios, move para mover archivos). Evitar comandos Unix como `mkdir -p` o `mv`, ya que no son compatibles.
- **Idioma**: Todas las interacciones y documentos en español.
- **Actualizaciones**: Este documento se actualiza según evolucione el proyecto. Revisar periódicamente para nuevas instrucciones.

## Notas Adicionales
- Los prompts se diseñan desde la perspectiva del estudiante, con formato de lista numerada y elementos como ejemplos prácticos y referencias a materiales.
- Al iniciar un nuevo chat o sesión en VS Code, revisar esta guía para recordar el flujo de trabajo.
- Mantener la organización para facilitar el acceso y el aprendizaje continuo.

Última actualización: 17 de noviembre de 2025.