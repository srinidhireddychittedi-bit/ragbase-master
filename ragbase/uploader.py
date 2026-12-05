import tempfile
from pathlib import Path
from typing import List

from streamlit.runtime.uploaded_file_manager import UploadedFile

from ragbase.config import Config


def upload_files(files: List[UploadedFile]) -> List[Path]:
    """Save uploaded files to a fresh, unique folder.

    Each call gets its own folder so that uploads from different users
    (or different browser tabs) never delete or overwrite each other.
    """
    Config.Path.DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    upload_dir = Path(tempfile.mkdtemp(dir=Config.Path.DOCUMENTS_DIR))
    file_paths = []
    for file in files:
        file_path = upload_dir / Path(file.name).name
        with file_path.open("wb") as f:
            f.write(file.getvalue())
        file_paths.append(file_path)
    return file_paths
