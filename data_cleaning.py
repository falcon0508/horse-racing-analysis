# data_cleaning.py

import os
from pathlib import Path
import pandas as pd
import numpy as np

from mappings import (
    laptime_column_mapping,
    corner_passing_order_column_mapping,
    important_race_result_cols,
    important_odds_cols,
    sex_mapping,
    surface_mapping,
    weather_mapping,
    track_condition_mapping,
    racecourse_mapping,
)

RAW_DIR = Path("original_data")
CLEAN_DIR = Path("cleaned_data")


def ensure_output_dir() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)


def clean_laptime() -> pd.DataFrame:
    path = RAW_DIR / "laptime.csv"
    df = pd.read_csv(path)
    df = df.rename(columns=laptime_column_mapping)
    return df


def clean_odds() -> pd.DataFrame:
    path = RAW_DIR / "odds.csv"
    df = pd.read_csv(path, usecols=list(important_odds_cols.keys()))
    df = df.rename(columns=important_odds_cols)
    return df


def clean_corner_passing_order() -> pd.DataFrame:
    path = RAW_DIR / "corner_passing_order.csv"
    df = pd.read_csv(path)
    df = df.rename(columns=corner_passing_order_column_mapping)
    return df

def translate_margin(value):
    if pd.isna(value):
        return value

    value = str(value).strip()

    margin_translation = {
        "ハナ": "nose",
        "アタマ": "head",
        "クビ": "neck",
        "大": "distance",
        "同着": "dead_heat",
    }

    if "+" in value:
        parts = value.split("+")
        translated_parts = [
            margin_translation.get(part.strip(), part.strip())
            for part in parts
        ]
        return "+".join(translated_parts)

    return margin_translation.get(value, value)

def parse_margin(value):
    """
    Convert Japanese horse-racing margins into numeric horse-length values.

    Examples:
    ハナ -> 0.05
    アタマ -> 0.2
    クビ -> 0.3
    1/2 -> 0.5
    1.1/4 -> 1.25
    2.1/2+ハナ -> 2.55
    大 -> 10.0
    同着 -> 0.0
    """

    if pd.isna(value):
        return np.nan

    value = str(value).strip()

    special_margins = {
        "ハナ": 0.05,      # nose
        "アタマ": 0.2,    # head
        "クビ": 0.3,      # neck
        "大": 10.0,       # distance
        "同着": 0.0,      # dead heat
    }

    if "+" in value:
        parts = value.split("+")
        return sum(parse_margin(part) for part in parts)

    if value in special_margins:
        return special_margins[value]

    if "." in value and "/" in value:
        whole, fraction = value.split(".")
        numerator, denominator = fraction.split("/")
        return float(whole) + (float(numerator) / float(denominator))

    if "/" in value:
        numerator, denominator = value.split("/")
        return float(numerator) / float(denominator)

    try:
        return float(value)
    except ValueError:
        return np.nan


def clean_race_result() -> pd.DataFrame:
    path = RAW_DIR / "race_result.csv"

    # Only read the columns most relevant to your project
    df = pd.read_csv(path, usecols=list(important_race_result_cols.keys()))
    df = df.rename(columns=important_race_result_cols)

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    # Map categorical values
    if "racecourse_name" in df.columns:
        df["racecourse_name"] = df["racecourse_name"].replace(racecourse_mapping)

    if "margin" in df.columns:
        df["margin_length"] = df["margin"].apply(parse_margin)
        df["margin"] = df["margin"].apply(translate_margin)

    if "sex" in df.columns:
        df["sex"] = df["sex"].replace(sex_mapping)

    if "surface_type" in df.columns:
        df["surface_type"] = df["surface_type"].replace(surface_mapping)

    if "weather" in df.columns:
        df["weather"] = df["weather"].replace(weather_mapping)

    if "track_condition_1" in df.columns:
        df["track_condition_1"] = df["track_condition_1"].replace(track_condition_mapping)

    return df



def save_cleaned_dataframes() -> None:
    ensure_output_dir()

    print("Cleaning laptime.csv ...")
    laptime_df = clean_laptime()
    laptime_df.to_csv(CLEAN_DIR / "laptime_cleaned.csv", index=False)
    print(f"Saved: {CLEAN_DIR / 'laptime_cleaned.csv'}")

    print("Cleaning odds.csv ...")
    odds_df = clean_odds()
    odds_df.to_csv(CLEAN_DIR / "odds_cleaned.csv", index=False)
    print(f"Saved: {CLEAN_DIR / 'odds_cleaned.csv'}")

    print("Cleaning corner_passing_order.csv ...")
    corner_df = clean_corner_passing_order()
    corner_df.to_csv(CLEAN_DIR / "corner_passing_order_cleaned.csv", index=False)
    print(f"Saved: {CLEAN_DIR / 'corner_passing_order_cleaned.csv'}")

    print("Cleaning race_result.csv ...")
    race_result_df = clean_race_result()
    race_result_df.to_csv(CLEAN_DIR / "race_result_cleaned.csv", index=False)
    print(f"Saved: {CLEAN_DIR / 'race_result_cleaned.csv'}")

    print("\nDone.")


if __name__ == "__main__":
    save_cleaned_dataframes()