import os
from pathlib import Path


class ProjectScanner:
    """Scans directory and builds context"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.exclude_dirs = {"__pycache__", ".git", ".venv", "venv"}

    def scan(self) -> str:
        """Scan and build full context as single string"""
        print(f"📁 Scanning: {self.project_path}")

        context_parts = []
        file_count = 0

        for root, dirs, files in os.walk(self.project_path):
            dirs[:] = [d for d in dirs if d not in self.exclude_dirs]

            for file in files:
                if file.endswith(".py"):
                    file_path = Path(root) / file
                    relative_path = file_path.relative_to(self.project_path)

                    try:
                        with open(file_path, encoding="utf-8") as f:
                            content = f.read()

                        context_parts.append(f"\n{'=' * 60}\nFile: {relative_path}\n{'=' * 60}\n{content}")
                        file_count += 1

                    except Exception as e:
                        print(f"⚠️  Error reading {relative_path}: {e}")

        print(f"✅ Scanned {file_count} Python files")
        # print("\n".join(context_parts))
        return "\n".join(context_parts)
