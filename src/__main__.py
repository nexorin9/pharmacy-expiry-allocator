# Entry point for running as module: python -m src
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from cli import cli
cli()