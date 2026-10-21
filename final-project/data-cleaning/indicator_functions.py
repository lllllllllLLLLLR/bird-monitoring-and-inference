import pandas as pd

def _ensure_year(df, date_col):
    """Internal helper to make sure we have a 'year' column derived from a date column."""
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df["year"] = df[date_col].dt.year
    return df


# === Indicator Functions ===

def species_richness(df, species_col, date_col):
    """
    Calculate number of unique species recorded each year (Biodiversity Indicator).
    """
    df = _ensure_year(df, date_col)
    # The count of unique species
    result = df.groupby("year")[species_col].nunique().reset_index(name="species_richness")
    return result


def spatial_coverage(df, site_col, date_col):
    """
    Calculate number of unique sites/transects surveyed per year (Effort Indicator).
    """
    df = _ensure_year(df, date_col)
    # The count of unique sites/transects
    result = df.groupby("year")[site_col].nunique().reset_index(name="spatial_coverage")
    return result


def observer_effort(df, observer_col, date_col):
    """
    Calculate number of unique observers (or total surveys) per year (Effort Indicator).
    """
    df = _ensure_year(df, date_col)
    # The count of unique observers
    result = df.groupby("year")[observer_col].nunique().reset_index(name="observer_effort")
    return result


def average_abundance(df, count_col, date_col):
    """
    Calculate the average count (abundance) of species recorded each year (Biodiversity/Density Indicator).
    """
    df = _ensure_year(df, date_col)
    # Filter out missing counts before calculating the mean
    df_clean = df.dropna(subset=[count_col])
    # The mean of the count column ('totaux')
    result = df_clean.groupby("year")[count_col].mean().reset_index(name="average_abundance")
    return result