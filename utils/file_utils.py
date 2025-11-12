import os
from pathlib import Path
from typing import Union, List, Optional

class FileUtils:
    @staticmethod
    def read_file(file_path: Union[str, Path]) -> Optional[str]:
        """Read file content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return None

    @staticmethod
    def write_file(file_path: Union[str, Path], content: str) -> bool:
        """Write content to file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"Error writing to file {file_path}: {e}")
            return False

    @staticmethod
    def list_files(directory: Union[str, Path], extensions: Optional[List[str]] = None) -> List[Path]:
        """List files in directory with optional extension filter"""
        try:
            path = Path(directory)
            if not path.exists() or not path.is_dir():
                return []
                
            if extensions:
                return [f for f in path.iterdir() 
                       if f.is_file() and f.suffix.lower() in extensions]
            return [f for f in path.iterdir() if f.is_file()]
        except Exception as e:
            print(f"Error listing files in {directory}: {e}")
            return []

    @staticmethod
    def ensure_directory_exists(directory: Union[str, Path]) -> bool:
        """Ensure directory exists, create if needed"""
        try:
            Path(directory).mkdir(parents=True, exist_ok=True)
            return True
        except Exception as e:
            print(f"Error creating directory {directory}: {e}")
            return False