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


# Species-Level-evolution
def species_temporal_trend(df, species_col, count, date, top_n=15):
    #analayz temporal trends for individual species
    #Returns:DataFrame with columns: species, year, total_count, mean_count, observations
    df = _ensure_year(df, date)
    df_clean = df.dropna(subset=[species_col,count])
    
    #Identify top species by total observations
    top_species = (df_clean[species_col].value_counts().head(top_n).index.tolist())

    #filter for top species
    df_top = df_clean[df_clean[species_col].isin(top_species)]

    # calculate metrics per species per year 
    result = df_top.groupby([species_col, "year"]).agg({
        count: ['sum', 'mean', 'count']
    }).reset_index()

    result.columns = [species_col, 'year', 'total_count', 'mean_count', 'observations']
    return result

def species_occurrence_frequency(df, species_col, date, site=None):
    df = _ensure_year(df, date)
    df_clean = df.dropna(subset=[species_col])

    results = []
    for species in df_clean[species_col].unique():
        species_data = df_clean[df_clean[species_col] == species]
        metrics = {
            'species': species,
            'total_observations': len(species_data),
            'years_observed': species_data['year'].nunique(),
            'first_year': species_data['year'].min(),
            'last_year': species_data['year'].max()
        }
        if site and site in df_clean.columns:
            metrics['sites_observed'] = species_data[site].nunique()
        results.append(metrics)

    result_df = pd.DataFrame(results).sort_values('total_observations', ascending=False)
    return result_df


def species_seasonal_pattern(df, species_col, date, count=None):
     # Analyze seasonal occurrence patterns for each species.
     #returns:DataFrame with species, month, observations, and optionally mean_abundance
    df = df.copy()
    df[date] = pd.to_datetime(df[date], errors="coerce")
    df['month'] = df[date].dt.month
    df['month_name'] = df[date].dt.month_name()
    
    df_clean = df.dropna(subset=[species_col, 'month'])
    
    agg_dict = {species_col: 'count'}
    
    if count and count in df_clean.columns:
        df_clean = df_clean.dropna(subset=[count])
        agg_dict[count] = 'mean'
    
    result = df_clean.groupby([species_col, 'month', 'month_name']).agg(agg_dict).reset_index()
    
    col_names = [species_col, 'month', 'month_name', 'observations']
    if count and count in df_clean.columns:
        col_names.append('mean_abundance')
    
    result.columns = col_names
    result = result.sort_values([species_col, 'month'])
    
    return result

