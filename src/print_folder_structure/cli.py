"""Command line interface for the folder structure tool."""

import argparse
import sys
from pathlib import Path

try:
    from .tree import generate_tree
    from .utils import copy_to_clipboard, save_to_file
except ImportError:
    from tree import generate_tree
    from utils import copy_to_clipboard, save_to_file


def main():
    parser = argparse.ArgumentParser(
        description="Print folder structure in a tree-like format"
    )
    parser.add_argument(
        "path",
        type=str,
        help="Path to the folder to analyze"
    )
    parser.add_argument(
        "--clipboard",
        "-c",
        action="store_true",
        help="Copy the output to clipboard"
    )
    parser.add_argument(
        "--output",
        "-o",
        type=str,
        help="Save the output to a file"
    )
    parser.add_argument(
        "--max-depth",
        "-d",
        type=int,
        default=None,
        help="Maximum depth to traverse (default: unlimited)"
    )
    parser.add_argument(
        "--show-hidden",
        "-a",
        action="store_true",
        help="Show hidden files and directories"
    )
    parser.add_argument(
        "--ascii",
        action="store_true",
        help="Use ASCII characters instead of Unicode (for compatibility)"
    )

    args = parser.parse_args()

    folder_path = Path(args.path)
    
    if not folder_path.exists():
        print(f"Error: Path '{args.path}' does not exist", file=sys.stderr)
        sys.exit(1)
    
    if not folder_path.is_dir():
        print(f"Error: Path '{args.path}' is not a directory", file=sys.stderr)
        sys.exit(1)

    try:
        tree_output = generate_tree(
            folder_path,
            max_depth=args.max_depth,
            show_hidden=args.show_hidden,
            ascii_mode=args.ascii
        )
        
        print(tree_output)
        
        if args.clipboard:
            if copy_to_clipboard(tree_output):
                print("\n[OK] Copied to clipboard")
            else:
                print("\n[ERROR] Failed to copy to clipboard", file=sys.stderr)
        
        if args.output:
            if save_to_file(tree_output, args.output):
                print(f"\n[OK] Saved to {args.output}")
            else:
                print(f"\n[ERROR] Failed to save to {args.output}", file=sys.stderr)
                
    except PermissionError:
        print(f"Error: Permission denied accessing '{args.path}'", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()