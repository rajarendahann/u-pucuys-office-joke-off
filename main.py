import os
from pathlib import Path
import shutil

def main():
    # Resolve source path deterministically and copy to output directory
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    out = Path('/output/entry.txt')
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out)

if __name__ == '__main__':
    main()
