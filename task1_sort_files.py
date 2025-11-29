import argparse
import shutil
from pathlib import Path


def copy_and_sort(src: Path, dst: Path) -> None:
    """Рекурсивно обходить директорію src, знаходить файли та копіює їх у піддиректорії dst/<extension>/"""

    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_and_sort(item, dst)
            else:
                ext = item.suffix.lower().replace('.', '') or "no_extension"
                target_dir = dst / ext
                target_dir.mkdir(parents=True, exist_ok=True)

                shutil.copy2(item, target_dir / item.name)

    except Exception as e:
        print(f"Помилка при обробці {src}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Рекурсивне сортування файлів по розширеннях.")
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument("destination", nargs="?", default="dist",
                        help="Шлях до директорії призначення (за замовчуванням: dist)")

    args = parser.parse_args()

    src = Path(args.source)
    dst = Path(args.destination)

    if not src.exists() or not src.is_dir():
        print("❗ Помилка: вихідна директорія не існує або не є директорією.")
        return

    dst.mkdir(parents=True, exist_ok=True)

    copy_and_sort(src, dst)
    print(f"✅ Готово! Файли скопійовано та розсортовано в: {dst.absolute()}")


if __name__ == "__main__":
    main()
