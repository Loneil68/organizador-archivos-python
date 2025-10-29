import os
import shutil
from datetime import datetime

# Carpeta que se va a organizar (ej: Descargas)
folder_path = os.path.expanduser("~/Downloads")

# Diccionario de clasificación por extensiones
type_map = {
    "Imágenes": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".docx", ".doc", ".xlsx", ".pptx", ".txt"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Comprimidos": [".zip", ".rar", ".7z", ".tar"],
    "Otros": []
}

# Crear carpetas si no existen
def ensure_folders(path):
    for folder in type_map.keys():
        folder_path = os.path.join(path, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

# Obtener tipo según extensión
def categorize_file(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in type_map.items():
        if ext in extensions:
            return category
    return "Otros"

# Organizar archivos
def organize():
    ensure_folders(folder_path)
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        if os.path.isdir(full_path):
            continue

        category = categorize_file(file)
        new_dir = os.path.join(folder_path, category)

        # Opcional: organizar también por fecha
        date_folder = datetime.now().strftime("%Y-%m")
        new_dir = os.path.join(new_dir, date_folder)

        if not os.path.exists(new_dir):
            os.makedirs(new_dir)

        shutil.move(full_path, os.path.join(new_dir, file))
        print(f"Movido: {file} → {category}/{date_folder}")

if __name__ == "__main__":
    organize()
