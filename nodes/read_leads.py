import pandas as pd
def load_leads(file_path):
    df = pd.read_excel(file_path)

    return df.to_dict(orient="records")
leads = load_leads("data/leads.xlsx")
print(leads[0])


