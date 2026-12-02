import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("diabetes_012_health_indicators_BRFSS2015.csv")

train, test = train_test_split(df, test_size=0.2)

train.to_csv('train.csv', index=False)
test.to_csv('reporting.csv', index=False)