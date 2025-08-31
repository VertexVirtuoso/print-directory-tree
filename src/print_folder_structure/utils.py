"""Utility functions for clipboard and file operations."""

from pathlib import Path
from typing import Optional


def copy_to_clipboard(text: str) -> bool:
    """
    Copy text to the system clipboard.
    
    Args:
        text: The text to copy
        
    Returns:
        True if successful, False otherwise
    """
    try:
        import pyperclip
        pyperclip.copy(text)
        return True
    except ImportError:
        print("Warning: pyperclip not installed. Clipboard functionality disabled.")
        return False
    except Exception:
        return False


def save_to_file(text: str, filename: str) -> bool:
    """
    Save text to a file.
    
    Args:
        text: The text to save
        filename: The filename to save to
        
    Returns:
        True if successful, False otherwise
    """
    try:
        file_path = Path(filename)
        
        # Create parent directories if they don't exist
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    except Exception:
        return False


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human readable format.
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"


def is_text_file(file_path: Path) -> bool:
    """
    Check if a file is likely a text file based on its extension.
    
    Args:
        file_path: Path to the file
        
    Returns:
        True if likely a text file
    """
    text_extensions = {
        '.txt', '.md', '.py', '.js', '.html', '.css', '.json', '.xml',
        '.yaml', '.yml', '.toml', '.ini', '.cfg', '.conf', '.log',
        '.csv', '.sql', '.sh', '.bat', '.ps1', '.dockerfile', '.gitignore',
        '.readme', '.license', '.changelog', '.makefile'
    }
    
    return file_path.suffix.lower() in text_extensions