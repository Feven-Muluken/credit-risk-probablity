import pandas as pd # type: ignore

def create_features(df):
    df['TransactionStartTime'] = pd.to_datetime(df['TransactionStartTime'])

    agg = df.groupby('CustomerId').agg(
        total_amount=('Amount', 'sum'),
        avg_amount=('Amount', 'mean'),
        txn_count=('TransactionId', 'count'),
        std_amount=('Amount', 'std')
    ).reset_index()

    return agg
def compute_rfm(df):
    snapshot_date = df['TransactionStartTime'].max() + pd.Timedelta(days=1)

    rfm = df.groupby('CustomerId').agg({
        'TransactionStartTime': lambda x: (snapshot_date - x.max()).days,
        'TransactionId': 'count',
        'Amount': 'sum'
    }).reset_index()

    rfm.columns = ['CustomerId', 'Recency', 'Frequency', 'Monetary']
    return rfm
