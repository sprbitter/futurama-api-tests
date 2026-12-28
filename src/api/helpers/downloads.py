import os


def download_file(filename: str, file_content, folder: str = "downloads"):
    """Загружает изображение и сохраняет его. Возвращает путь к месту файла."""
    os.makedirs(folder, exist_ok=True)
    file_path = f"{folder}/{filename}"
    with open(f"{folder}/{filename}", "wb") as file:
        file.write(file_content)
    return file_path