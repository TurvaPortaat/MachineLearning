import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
csv_file_path = os.path.join('DATA', 'data.csv')

data = pd.read_csv(csv_file_path)
data.drop(['Unnamed: 32'], axis=1, inplace = True)
data.drop(['id'], axis=1, inplace=True)

# print(data.head())




data['diagnosis'] = [1 if value == 'M' else 0 for value in data['diagnosis']]

X = data.drop('diagnosis', axis=1)
Y = data['diagnosis']

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state = 42)

print("Training data", X_train.shape)
print("Testing data", X_test.shape)