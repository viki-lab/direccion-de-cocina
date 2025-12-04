import markdown
import html2text

input_file = "Grado_Superior_Direccion_Cocina/Digitalización aplicada a los sectores productivos/Tareas/Tarea2/respuesta_tarea2.md"
output_file = "Grado_Superior_Direccion_Cocina/Digitalización aplicada a los sectores productivos/Tareas/Tarea2/respuesta_tarea2.txt"

with open(input_file, 'r', encoding='utf-8') as f:
    md_content = f.read()

html = markdown.markdown(md_content)

h = html2text.HTML2Text()
h.ignore_links = True
h.ignore_images = True
text = h.handle(html)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(text)