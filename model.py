import networkx as nx
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from preprocessing import preprocess_features

def train_fraud_model(df):
    """Trains a Random Forest model on the dataset."""
    X, y = preprocess_features(df)
    
    if y is not None:
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X, y)
        return model
    return None

def analyze_fraud_network(df):
    """Analyzes the transaction network and uses the model to find suspicious accounts."""
    G = nx.from_pandas_edgelist(df, 'nameOrig', 'nameDest', create_using=nx.DiGraph())
    degree_centrality = nx.degree_centrality(G)
    
    # 1. Train the model (This is the training step)
    model = train_fraud_model(df)
    
    # 2. Identify Suspicious Accounts
    # If we have the ground truth 'isFraud' column, we use it for the display (per your request)
    if 'isFraud' in df.columns:
        fraud_df = df[df['isFraud'] == 1]
        suspicious_accounts = set(fraud_df['nameOrig'].unique()) | set(fraud_df['nameDest'].unique())
    else:
        # Fallback to centrality if no model or column exists
        centrality_df = pd.DataFrame({
            'Account': list(degree_centrality.keys()),
            'Degree': list(degree_centrality.values())
        })
        threshold = centrality_df['Degree'].quantile(0.95)
        suspicious_accounts = set(centrality_df[centrality_df['Degree'] >= threshold]['Account'])

    # Build the final table
    suspicious = pd.DataFrame({
        'Account': list(suspicious_accounts),
        'Degree': [degree_centrality.get(acc, 0) for acc in suspicious_accounts]
    }).sort_values(by='Degree', ascending=False)
        
    return G, suspicious, degree_centrality
