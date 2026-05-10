import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data(file_path):
    """Loads the transaction data from a CSV file."""
    return pd.read_csv(file_path)

def preprocess_features(df):
    """Converts categorical data to numeric for training."""
    df_ml = df.copy()
    le = LabelEncoder()
    if 'type' in df_ml.columns:
        df_ml['type'] = le.fit_transform(df_ml['type'])
    
    # Fill missing values if any
    df_ml = df_ml.fillna(0)
    
    # Select features for training
    features = ['step', 'type', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest']
    # Only use features that exist in the file
    available_features = [f for f in features if f in df_ml.columns]
    
    return df_ml[available_features], df_ml['isFraud'] if 'isFraud' in df_ml.columns else None
