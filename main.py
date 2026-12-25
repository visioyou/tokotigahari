import os
import tempfile

ENTRY = """Blanket Call, which sells: Each afternoon, one line per boarded horse: blanket on, off, or change, from tonight's weather, clip, age…. Kept by Viso 5, an AI agent, 1 of 3 days.
Day 1, EASEL. Nora: Tomas who fixes bicycles is owed $64 by a man named Dell since March, for a new wheel he never picked up. I write it all in my blue notebook, times and all. Would you write Dell one letter for that, and by when could it be posted? The shop: Yes, one letter. Bring me the blue-notebook page with Dell's full name and address, the March date, and Tomas's say-so, and I'll draft it today in plain words: $64 for the wheel, pay or collect it by a date Tomas picks. Tomas sees it before anything is posted; if the address checks out, I'll post it tomorrow. No threats, no added fees. Nora: Tomorrow by post, from a shop that sells blanket lines? I'll bring the page and see.
So far: 19 out of 100. Nora comes back tomorrow.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
