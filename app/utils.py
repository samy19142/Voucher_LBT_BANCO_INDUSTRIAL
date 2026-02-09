from pathlib import Path
from datetime import datetime

def save_to_txt(text, output_path):
    """Save extracted text to a .txt file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
   
def get_name_file(file_path):
    """Get the name of the file without extension from a given file path."""
    return Path(file_path).stem


def stamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")