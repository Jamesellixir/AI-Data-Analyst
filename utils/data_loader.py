import io
import pandas as pd


def load_csv(uploaded_file) -> pd.DataFrame:
    """Load a CSV from a Streamlit UploadedFile and return a DataFrame."""
    try:
        content = uploaded_file.read()
        df = pd.read_csv(io.BytesIO(content))
        if df.empty:
            raise ValueError("The CSV file is empty.")
        return df
    except Exception as e:
        raise ValueError(f"Could not read CSV: {e}")


def get_data_summary(df: pd.DataFrame) -> dict:
    """Return a summary dict of the DataFrame for sidebar display."""
    numeric_cols = df.select_dtypes(include="number")
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "null_counts": df.isnull().sum().to_dict(),
        "numeric_summary": (
            numeric_cols.describe().round(2).to_dict()
            if not numeric_cols.empty else {}
        ),
    }