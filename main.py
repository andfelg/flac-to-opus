import argparse
import shutil
import subprocess
from pathlib import Path


def convert_flac_to_opus(src: Path, dst: Path, bitrate: int = 128) -> None:
    """Convierte un archivo FLAC a Opus usando opusenc."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "opusenc",
        "--music",
        "--bitrate",
        str(bitrate),
        str(src),
        str(dst),
    ]
    subprocess.run(cmd, check=True)


def process_directory(input_dir: Path, output_dir: Path, bitrate: int = 128) -> None:
    """Procesa la carpeta de entrada: convierte .flac a .opus y copia el resto."""
    output_dir.mkdir(parents=True, exist_ok=True)

    for src in sorted(input_dir.rglob("*")):
        if not src.is_file():
            continue

        rel = src.relative_to(input_dir)

        if src.suffix.lower() == ".flac":
            dst = output_dir / rel.with_suffix(".opus")
            print(f"Convirtiendo: {src} -> {dst}")
            convert_flac_to_opus(src, dst, bitrate=bitrate)
        else:
            dst = output_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            print(f"Copiando: {src} -> {dst}")
            shutil.copy2(src, dst)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convierte archivos FLAC a Opus y copia los demás archivos sin cambios."
    )
    parser.add_argument(
        "input_dir",
        nargs="?",
        default="./flac",
        help="Carpeta de entrada con los archivos a procesar (por defecto: ./flac)",
    )
    parser.add_argument(
        "output_dir",
        nargs="?",
        default="./opus",
        help="Carpeta de salida donde se guardarán los resultados (por defecto: ./opus)",
    )
    parser.add_argument(
        "--bitrate",
        type=int,
        default=128,
        help="Bitrate en kbps para opusenc (por defecto: 128)",
    )
    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)

    if not input_dir.is_dir():
        raise SystemExit(f"Error: la carpeta de entrada no existe: {input_dir}")

    process_directory(input_dir, output_dir, bitrate=args.bitrate)
    print("Proceso completado.")


if __name__ == "__main__":
    main()
