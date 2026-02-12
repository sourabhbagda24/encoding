import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Sourabh Sharma\OneDrive\Desktop\covid_data\covid_toy.csv")
print(df.head(3))
from sklearn.preprocessing import LabelEncoder
LB=LabelEncoder()

