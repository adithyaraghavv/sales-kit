"""`sales-kit setup` copies the skill into ~/.claude/skills."""
import shutil, sys
from pathlib import Path


def main():
    if sys.argv[1:] != ["setup"]:
        sys.exit("usage: sales-kit setup")
    source = Path(__file__).parent / "skill"
    target = Path.home() / ".claude" / "skills" / "sales-kit"
    shutil.copytree(source, target, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    print(f"installed /sales-kit: {target}")
