"""Tests for the tree generation functionality."""

import tempfile
from pathlib import Path
import pytest

from print_folder_structure.tree import generate_tree, count_items


def test_generate_tree_single_file():
    """Test tree generation for a single file."""
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp_path = Path(tmp.name)
        
    try:
        result = generate_tree(tmp_path, ascii_mode=True)
        assert tmp_path.name in result
    finally:
        tmp_path.unlink()


def test_generate_tree_empty_directory():
    """Test tree generation for an empty directory."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        result = generate_tree(tmp_path, ascii_mode=True)
        assert tmp_path.name in result


def test_generate_tree_with_subdirectories():
    """Test tree generation with subdirectories."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        
        # Create test structure
        (tmp_path / "subdir1").mkdir()
        (tmp_path / "subdir2").mkdir()
        (tmp_path / "file1.txt").write_text("test")
        (tmp_path / "subdir1" / "nested_file.txt").write_text("nested")
        
        result = generate_tree(tmp_path, ascii_mode=True)
        
        assert "subdir1" in result
        assert "subdir2" in result
        assert "file1.txt" in result
        assert "nested_file.txt" in result
        assert "|--" in result or "+--" in result


def test_count_items():
    """Test item counting functionality."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        
        # Create test structure
        (tmp_path / "dir1").mkdir()
        (tmp_path / "dir2").mkdir()
        (tmp_path / "file1.txt").write_text("test")
        (tmp_path / "file2.txt").write_text("test")
        (tmp_path / "dir1" / "nested_file.txt").write_text("nested")
        
        dir_count, file_count = count_items(tmp_path)
        
        assert dir_count == 2
        assert file_count == 3


def test_generate_tree_max_depth():
    """Test tree generation with depth limit."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        
        # Create deep structure
        (tmp_path / "level1").mkdir()
        (tmp_path / "level1" / "level2").mkdir()
        (tmp_path / "level1" / "level2" / "level3").mkdir()
        (tmp_path / "level1" / "level2" / "level3" / "deep_file.txt").write_text("deep")
        
        result = generate_tree(tmp_path, max_depth=2, ascii_mode=True)
        
        assert "level1" in result
        assert "level2" in result
        # level3 and deep_file.txt should not appear with max_depth=2
        assert "deep_file.txt" not in result