from pathlib import Path
from functools import lru_cache

import joblib
import pandas as pd


MODEL_PATH = Path(__file__).resolve().parent / "eniyi.joblib"

LOCATION_MAP = {
    "Mahalle_A": 0,
    "Mahalle_B": 1,
    "Mahalle_C": 2,
    "Mahalle_D": 3
}


@lru_cache(maxsize=1)
def load_model():
    return joblib.load(MODEL_PATH)


def predict_price(
    rooms: int,
    area: float,
    age: int,
    location: str
) -> float:

    model = load_model()

    input_data = pd.DataFrame({
        "Oda Sayısı": [rooms],
        "Metrekare": [area],
        "Ev Yaşı": [age],
        "Lokasyon": [LOCATION_MAP[location]]
    })

    prediction = model.predict(input_data)

    return float(prediction[0])