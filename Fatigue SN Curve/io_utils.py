import pandas as pd

def read_stress_data(filepath):
    """
    Load stress data from a CSV file
    """
    df = pd.read_csv(filepath)
    
    if "stress" not in df.columns:
        raise ValueError("CSV needs a 'stress' column")
    
    return df


def save_results(df, filepath):
    # Save analysis results to CSV
    df.to_csv(filepath, index=False)