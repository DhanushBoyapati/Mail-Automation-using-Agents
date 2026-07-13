import pandas as pd

def load_sent_emails(path):

    df = pd.read_excel(path)

    return df.to_dict(
        orient="records"
    )