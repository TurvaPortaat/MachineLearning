import pandas as pd

data = {
    'Name' : ['Matti', 'Maija', 'Liisa'],
    'Age' : [28, 24, 32],
    'City' : ['Helsinki', 'Espoo', 'Tampere']
        
}

df = pd.DataFrame(data)

print(df)

#print(df['Name'])