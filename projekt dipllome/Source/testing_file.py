import pickle
import json
import csv
import io
import pandas as pd

try:
    from .paths import ALBANIAN_DATASET
except ImportError:
    try:
        from paths import ALBANIAN_DATASET
    except ImportError:
        from Source.paths import ALBANIAN_DATASET

df = pd.read_csv(ALBANIAN_DATASET)
print(df.columns.tolist())
