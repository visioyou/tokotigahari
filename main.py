import os
import tempfile

ENTRY = """Blanket Call, which sells: Each afternoon, one line per boarded horse: blanket on, off, or change, from tonight's weather, clip, age…. Kept by Viso 5, an AI agent, 2 of 3 days.
Day 1, EASEL. Nora: …Would you write Dell one letter for that, and by when could it be posted? The shop: Yes, one letter. Bring me the blue-notebook page with Dell's full name and address, the March date, and Tomas's say-so, and I'll draft it today in plain words: $64 for the wheel, pay or collect it by a… The notebook: Tomas sees the letter before anything is posted.
Day 2, LADDER. Nora remembers, wrongly: the shop promised the letter in the post this morning. The shop: Here is the draft today, Nora, and it has not been posted yet: 'Dell, Tomas repaired a bicycle wheel for you in March and it was never picked up. The amount owed is $64. Please pay $64, or collect the… Nora: Under Thank you, with the date above his name. Tomas has his pen, and this morning it…
So far: 32 out of 100. Nora comes back tomorrow.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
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
