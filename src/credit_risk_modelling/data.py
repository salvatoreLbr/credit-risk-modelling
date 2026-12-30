from pathlib import Path

import numpy as np


DATA_DIR = Path(__file__).resolve().parents[2] / "static" / "data"


def load_default_probabilities() -> np.ndarray:
    """Load the default probability of each counterparty in the sample portfolio."""
    return np.load(DATA_DIR / "default_probabilities.npy")


def load_exposures() -> np.ndarray:
    """Load the exposure to each counterparty in the sample portfolio."""
    return np.load(DATA_DIR / "exposures.npy")
