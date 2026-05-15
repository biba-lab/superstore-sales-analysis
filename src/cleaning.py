import pandas as pd

def carica_dati(percorso_file: str) -> pd.DataFrame:
    """
    Carica il dataset da un file CSV.
    """
    return pd.read_csv(percorso_file)


def pulisci_dati(df: pd.DataFrame) -> pd.DataFrame:
    """
    Esegue tutte le principali operazioni di data cleaning per il Superstore Dataset:
    - rimozione spazi nei nomi delle colonne
    - conversione delle date
    - creazione di colonne temporali
    - rimozione valori mancanti
    - rimozione duplicati
    - normalizzazione dei nomi delle colonne
    - correzione tipi numerici
    - pulizia stringhe
    """

    # --- 1. Pulizia nomi colonne iniziali ---
    df.columns = df.columns.str.strip()

    # --- 2. Conversione delle date ---
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

    # --- 3. Creazione colonne temporali ---
    df["Order_Year"] = df["Order Date"].dt.year
    df["Order_Month"] = df["Order Date"].dt.month
    df["Order_Day"] = df["Order Date"].dt.day
    df["Order_DOW"] = df["Order Date"].dt.day_name()

    # --- 4. Correzione tipi numerici ---
    if "Sales" in df.columns:
        df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    # --- 5. Pulizia stringhe (nomi, città, categorie) ---
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    # --- 6. Rimozione valori mancanti ---
    df = df.dropna()

    # --- 7. Rimozione duplicati ---
    df = df.drop_duplicates(keep="first")

    # --- 8. Normalizzazione nomi colonne ---
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace("-", "_")
        .str.lower()
    )

    return df

