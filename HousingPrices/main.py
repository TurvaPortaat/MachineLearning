import os
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Tiedostopolku
file_path = os.path.join('DATA', 'housing.csv')

# Ladataan tiedot
data= pd.read_csv(file_path)

# Tarkastellaan miltä näyttää
print(data.info)
print(data.head())

# Putsataan dataa luettavammaksi (poistetaan puuttuvat arvot)
data.dropna(inplace=True)

# Muuteatan kategorinen sarake dummy-sarakkeiksi
ocean_data = pd.get_dummies(data.ocean_proximity)
data = data.join(ocean_data).drop("ocean_proximity", axis=1) 

# Erotellaan piirteet X ja y
X = data.drop("median_house_value", axis=1)
y = data ["median_house_value"]

# Jaetaan data koulutus- ja testiaineistoon
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Luodaan ja koulutetaan malli
reg = LinearRegression()
reg.fit(X_train, y_train)

# Ennustetaan testiaineistolla
preds = reg.predict(X_test)

# Lasketaan virhemittari (MeanSquaredError)
mse = mean_squared_error(y_test, preds)

# Tulostetaan virhemittari
print()
