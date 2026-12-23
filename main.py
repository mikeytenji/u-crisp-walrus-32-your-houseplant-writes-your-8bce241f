import os
from pathlib import Path

LINE = "Performance review: I am the third plant in this pot since 2021. He waters whichever of us is dying, calls me resilient, and has promoted himself for keeping me alive."


def validate(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry line contains a control character")
        if code > 126:
            raise ValueError("entry line must be plain ASCII")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("entry line must not have stray whitespace")


def candidate_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path.cwd() / "output")
    unique = []
    for item in dirs:
        if item not in unique:
            unique.append(item)
    return unique


def main():
    validate(LINE)
    last_error = None
    for out_dir in candidate_dirs():
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            target = out_dir / "entry.txt"
            target.write_text(LINE + chr(10), encoding="ascii")
            print("wrote", target, len(LINE), "chars")
            return
        except OSError as error:
            last_error = error
            continue
    raise last_error


if __name__ == "__main__":
    main()
