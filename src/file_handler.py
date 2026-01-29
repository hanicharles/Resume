import os
from src.config import Config

def validate_file_format(file_path):
    """Check if file is .txt format"""
    return file_path.endswith('.txt')

def check_file_empty(file_path):
    """Check if file is empty or too small"""
    try:
        return os.path.getsize(file_path) == 0
    except OSError:
        return True

def check_file_size(file_path):
    """Check if file size is within limits"""
    try:
        config = Config()
        max_size = config.get("file_handling", "max_file_size")
        if max_size is None:
            max_size = 10485760 # Default 10MB

        size = os.path.getsize(file_path)
        return size <= max_size
    except OSError:
        return False

def check_file_readable(file_path):
    """Verify file can be read and is within size limits"""
    # Check size first
    if not check_file_size(file_path):
        return False

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            f.read(1)
        return True
    except UnicodeDecodeError:
         # Try fallback encoding to see if it is readable at all
         try:
             with open(file_path, 'r', encoding='latin-1') as f:
                 f.read(1)
             return True
         except:
             return False
    except:
        return False

def read_file_content(file_path, encoding='utf-8'):
    """Read file content with error handling"""
    # Enforce size check again just in case
    if not check_file_size(file_path):
        raise Exception("File too large")

    try:
        with open(file_path, 'r', encoding=encoding) as f:
            return f.read()
    except UnicodeDecodeError:
        # Fallback to latin-1 if utf-8 fails
        try:
            with open(file_path, 'r', encoding='latin-1') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Failed to read file with fallback encoding: {e}")
    except Exception as e:
        raise Exception(f"Failed to read file: {e}")
