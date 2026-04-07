import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import pickle
import numpy as np

df = pd.read_csv('accidents_india.csv')
print("Columns:", df.columns.tolist())
df.dropna(inplace=True)
df = df.rename(columns={'Road_Typ e': 'Road_Type'})

# Numeric conversions with safe fillna
cols_num = ['Sex_Of_Driver', 'Vehicle_Type', 'Speed_limit', 'Road_Type', 'Number_of_Passengers']
for col in cols_num:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    else:
        print(f"Warning: Column '{col}' not found, skipping.")

# Label Encoding
df['Day'] = LabelEncoder().fit_transform(df['Day_of_Week'])
df.drop('Day_of_Week', axis=1, inplace=True)
df['Light'] = LabelEncoder().fit_transform(df['Light_Conditions'])
df.drop('Light_Conditions', axis=1, inplace=True)
df['Severity'] = LabelEncoder().fit_transform(df['Accident_Severity'])
df.drop('Accident_Severity', axis=1, inplace=True)

# Use available features
available_features = ['Sex_Of_Driver', 'Vehicle_Type', 'Speed_limit', 'Road_Type', 'Number_of_Passengers', 'Day', 'Light']
available_features = [f for f in available_features if f in df.columns]
x = df[available_features]
y = df['Severity']

print("Using features:", available_features)
print("Shape:", x.shape)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)
reg = DecisionTreeClassifier(criterion='gini')
reg.fit(x_train, y_train)

pickle.dump(reg, open('test1.pkl', 'wb'))
print("Model saved.")
print("Accuracy:", reg.score(x_test, y_test))
