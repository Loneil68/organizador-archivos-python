# organizador-archivos-python
Script en Python que organiza automáticamente archivos por tipo (imágenes, documentos, vídeos, música, etc.).

## Descripción
Este proyecto automatiza la gestión de archivos en una carpeta determinada (por ejemplo "Descargas"), detectando los tipos de archivo y moviéndolos a subcarpetas apropiadas, como “Imágenes”, “Documentos”, “Vídeos”, “Música”. Facilita la limpieza y organización de archivos sin esfuerzo manual.

## Funcionalidades
- Detecta archivos nuevos en la carpeta objetivo.
- Clasifica los archivos según su extensión en subcarpetas.
- Soporta múltiples tipos: imágenes (.jpg, .png…), documentos (.pdf, .docx, .xlsx…), vídeos (.mp4, .avi…), música (.mp3, .wav…).
- Manejo de errores y archivos duplicados.
- Fácil de configurar: ajusta la ruta, añade extensiones, etc.

## Tecnologías
- Python 3.x  
- Módulos estándar: `os`, `shutil`, `pathlib`, `datetime`.

## Cómo usar
1. Clona el repositorio:
   ```bash
   git clone https://github.com/Loneil68/organizador-archivos-python.git
