# Studio Formula — a reusable product-photo prompt with one filled example.
import os
from pathlib import Path

TEXT = (
    "FORMULA: Studio e-commerce photo of [PRODUCT + material/color], centered, "
    "full product, margin, on [SURFACE] against [BACKGROUND]; "
    "LIGHTING: [key softbox side], [fill], [rim]; "
    "CAMERA: [angle], [lens], product height; "
    "STYLE: [look], sharp label, true color, soft contact shadow, subtle reflection, "
    "no hands/text/extra props, 4:5.\n"
    "FILLED: Studio e-commerce photo of a matte amber glass candle jar, cream label, "
    "centered, full jar, margin, on pale travertine against seamless warm-white background; "
    "LIGHTING: large softbox upper-left, white fill right, narrow rim behind; "
    "CAMERA: 45° three-quarter, 85mm lens, jar height; "
    "STYLE: clean premium minimal, sharp label, true amber color, soft contact shadow, "
    "subtle reflection, no hands/text/extra props, 4:5."
)


def main() -> None:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.sep
    output_dir = Path(base) / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
