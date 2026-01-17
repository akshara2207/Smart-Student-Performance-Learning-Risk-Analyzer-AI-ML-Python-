import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

def preprocess_data():
    df = pd.read_csv("student_data.csv")

    le = LabelEncoder()
    df["performance"] = le.fit_transform(df["performance"])

    X = df.drop("performance", axis=1)
    y = df["performance"]

    return train_test_split(X, y, test_size=0.2, random_state=42), le

