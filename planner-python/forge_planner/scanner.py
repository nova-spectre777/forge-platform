from __future__ import annotations
import json
import os
from pathlib import Path
import subprocess
from .models import RepositoryManifest

class ScannerError(RuntimeError):
    pass

def scan_repository(path: str | os.PathLike[str], scanner: str | None = None) -> RepositoryManifest:
    root = Path(path).resolve()
    if not root.is_dir():
        raise ScannerError(f"not a directory: {root}")
    executable = scanner or os.getenv("FORGE_SCANNER")
    if executable:
        try:
            proc = subprocess.run([executable, str(root)], check=False, capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ScannerError(f"scanner failed to start: {exc}") from exc
        if proc.returncode != 0:
            raise ScannerError(proc.stderr.strip() or f"scanner exited {proc.returncode}")
        try:
            return RepositoryManifest.from_dict(json.loads(proc.stdout))
        except (json.JSONDecodeError, TypeError, ValueError) as exc:
            raise ScannerError("scanner returned invalid JSON") from exc
    return _python_fallback(root)

def _python_fallback(root: Path) -> RepositoryManifest:
    languages: dict[str, int] = {}
    ext_map = {".py":"Python", ".js":"JavaScript", ".ts":"TypeScript", ".go":"Go", ".java":"Java", ".cpp":"C++", ".cc":"C++", ".c":"C", ".rs":"Rust"}
    ignored = {".git", "node_modules", ".venv", "venv", "build", "dist", "target"}
    files = dirs = total = 0
    for p in root.rglob("*"):
        if any(part in ignored for part in p.relative_to(root).parts):
            continue
        if p.is_dir():
            dirs += 1
        elif p.is_file():
            files += 1
            try: total += p.stat().st_size
            except OSError: pass
            lang = ext_map.get(p.suffix.lower())
            if lang: languages[lang] = languages.get(lang, 0) + 1
    builds=[]
    for name,label in [("pyproject.toml","pyproject"),("package.json","npm"),("go.mod","go-modules"),("Cargo.toml","cargo"),("CMakeLists.txt","cmake"),("Makefile","make"),("Dockerfile","docker")]:
        if (root/name).exists(): builds.append(label)
    signals=[]
    if (root/"package.json").exists() and not (root/"tsconfig.json").exists(): signals.append("migration:typescript-candidate")
    if not (root/"Dockerfile").exists(): signals.append("container:missing-dockerfile")
    if not (root/"tests").exists() and not (root/"test").exists(): signals.append("tests:missing-conventional-dir")
    return RepositoryManifest(str(root), files, dirs, total, languages, builds, signals)
