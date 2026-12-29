import argparse
import sys
from pathlib import Path

from transformers import AutoModelForSequenceClassification, AutoTokenizer


DEFAULT_MODEL_ID = "MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli"
DEFAULT_OUTPUT_DIR = Path("models/studentcare-model")


def download_model(model_id: str, output_dir: Path) -> None:
    """Download a model and tokenizer, then save them for local inference."""
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Downloading {model_id}...")
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForSequenceClassification.from_pretrained(model_id)

    print(f"Saving model and tokenizer to {output_dir}...")
    tokenizer.save_pretrained(output_dir)
    model.save_pretrained(output_dir)
    print("Model download complete.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download the StudentCare AI model locally.")
    parser.add_argument("--model-id", default=DEFAULT_MODEL_ID)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        download_model(args.model_id, args.output_dir)
    except Exception as error:
        print(f"Failed to download model: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
