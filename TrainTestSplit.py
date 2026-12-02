import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("Data/diabetes_012_health_indicators_BRFSS2015.csv")

train, reporting = train_test_split(
    df,
    test_size=0.2,
    random_state=42,
    stratify=df["Diabetes_012"]
)

train.to_csv("Data/train.csv", index=False)
reporting.to_csv("Data/reporting.csv", index=False)