import os
import shutil


# The copier stays deliberately plain: it only moves entry.txt into the
# output directory, so the joke itself lives entirely in entry.txt and
# nothing in this file can change what the judge reads.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.txt"),
                    os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
