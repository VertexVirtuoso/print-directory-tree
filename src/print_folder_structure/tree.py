"""Core tree generation logic for folder structure visualization."""

import os
import sys
from pathlib import Path
from typing import List, Optional, NamedTuple


class TreeChars(NamedTuple):
    """Tree drawing characters for different display modes."""
    branch: str      # ├── or |--
    last: str        # └── or +--
    vertical: str    # │   or |
    space: str       # "   " or "   "


# Beautiful Unicode characters for modern terminals
UNICODE_CHARS = TreeChars(
    branch="├── ",
    last="└── ", 
    vertical="│   ",
    space="    "
)

# ASCII fallback for compatibility
ASCII_CHARS = TreeChars(
    branch="|-- ",
    last="+-- ",
    vertical="|   ",
    space="    "
)


def detect_unicode_support() -> bool:
    """
    Detect if the terminal supports Unicode characters.
    
    Returns:
        True if Unicode is likely supported
    """
    # Check environment variables that indicate Unicode support
    if os.environ.get('PYTHONIOENCODING', '').lower().startswith('utf'):
        return True
    
    # Check if we're on Windows (historically poor Unicode support in cmd)
    if sys.platform == 'win32':
        # Windows Terminal and PowerShell Core support Unicode well
        term = os.environ.get('TERM', '')
        wt_session = os.environ.get('WT_SESSION')
        if wt_session or 'xterm' in term:
            return True
        return False
    
    # Unix-like systems generally support Unicode well
    return True


def generate_tree(
    path: Path,
    max_depth: Optional[int] = None,
    show_hidden: bool = False,
    ascii_mode: bool = False,
    _current_depth: int = 0,
    _prefix: str = "",
    _is_last: bool = True,
    _chars: Optional[TreeChars] = None
) -> str:
    """
    Generate a tree-like representation of a folder structure.
    
    Args:
        path: The path to generate the tree for
        max_depth: Maximum depth to traverse (None for unlimited)
        show_hidden: Whether to show hidden files and directories
        ascii_mode: Force ASCII characters instead of Unicode
        _current_depth: Current recursion depth (internal)
        _prefix: Current line prefix (internal)
        _is_last: Whether this is the last item in its parent (internal)
        _chars: Tree characters to use (internal)
    
    Returns:
        String representation of the tree structure
    """
    if max_depth is not None and _current_depth > max_depth:
        return ""
    
    # Initialize tree characters on first call
    if _chars is None:
        if ascii_mode or not detect_unicode_support():
            _chars = ASCII_CHARS
        else:
            _chars = UNICODE_CHARS
    
    # Get the display name and tree characters
    if _current_depth == 0:
        # Root directory
        tree_part = path.name or str(path)
        lines = [tree_part]
    else:
        # Choose the appropriate tree character
        connector = _chars.last if _is_last else _chars.branch
        tree_part = f"{_prefix}{connector}{path.name}"
        lines = [tree_part]
    
    # If this is a directory, process its contents
    if path.is_dir():
        try:
            # Get directory contents
            entries = []
            for entry in path.iterdir():
                # Skip hidden files unless requested
                if not show_hidden and entry.name.startswith('.'):
                    continue
                entries.append(entry)
            
            # Sort entries: directories first, then files, both alphabetically
            entries.sort(key=lambda x: (x.is_file(), x.name.lower()))
            
            # Process each entry
            for i, entry in enumerate(entries):
                is_last_entry = i == len(entries) - 1
                
                # Determine the new prefix for child items
                if _current_depth == 0:
                    new_prefix = ""
                else:
                    new_prefix = _prefix + (_chars.space if _is_last else _chars.vertical)
                
                # Recursively generate tree for this entry
                subtree = generate_tree(
                    entry,
                    max_depth=max_depth,
                    show_hidden=show_hidden,
                    ascii_mode=ascii_mode,
                    _current_depth=_current_depth + 1,
                    _prefix=new_prefix,
                    _is_last=is_last_entry,
                    _chars=_chars
                )
                
                if subtree:
                    lines.append(subtree)
                    
        except PermissionError:
            # If we can't read the directory, indicate this
            error_prefix = _prefix + (_chars.space if _is_last else _chars.vertical)
            lines.append(f"{error_prefix}[Permission Denied]")
    
    return "\n".join(lines)


def count_items(path: Path, show_hidden: bool = False) -> tuple[int, int]:
    """
    Count the number of directories and files in a path.
    
    Args:
        path: The path to count items in
        show_hidden: Whether to include hidden items
    
    Returns:
        Tuple of (directory_count, file_count)
    """
    if not path.is_dir():
        return (0, 1 if path.is_file() else 0)
    
    dir_count = 0
    file_count = 0
    
    def _count_recursive(current_path: Path):
        nonlocal dir_count, file_count
        
        try:
            for entry in current_path.iterdir():
                if not show_hidden and entry.name.startswith('.'):
                    continue
                
                if entry.is_dir():
                    dir_count += 1
                    _count_recursive(entry)
                elif entry.is_file():
                    file_count += 1
        except PermissionError:
            pass
    
    _count_recursive(path)
    return (dir_count, file_count)