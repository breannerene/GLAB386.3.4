import pandas as pd
# Read JSON file
df_cars = pd.read_json('cars.json')
print(df_cars.dtypes)

import pandas as pd
df_cars = pd.read_json('cars.json')
df_cars.describe()

# The df.count() method in Pandas returns the number of non-null (non-NaN) values in each column or row of a DataFrame.
df_cars.count()

# The df.info() method provides a concise summary of a DataFrame.
df_cars.info()

# The head() and tail() functions use to select top and bottom rows of the Pandas DataFrame respectively.
df_cars.head(2)
df_cars.tail(2)

# Also, at and iat properties to access a specific element in the DataFrame.
# DataFrame.iat: We want to access a specific element from a very large DataFrame, 
# but we do not know its column label or row index. 
# We can still access such an element using its column and row positions.
# For that, we can use iat property of python pandas.

df_cars.at[157, 'MPG']
df_cars.iat[157, 1]

# print(df_cars)
# print(df_cars.info)
# print(df_cars.head)
# print(df_cars.tail)
print(df_cars.at)
print(df_cars.iat)


print(df_cars.shape) # Get the number of rows and columns
print(df_cars.shape[0]) # Get the number of rows only
print(df_cars.shape[1]) # Get the number of columns only


# Create DataFrame from dict
student_dict = {'Name': ['Joe', 'Nat', 'Harry'], 'Age': [20, 21, 19], 'Marks': [85.10, 77.80, 91.54]}

student_df = pd.DataFrame(student_dict)

list_Index = student_df.columns    # get col index
print(list_Index)
label = student_df.columns[0]  # 1st col label
print(student_df.columns[0])
Get_As_List = student_df.columns.tolist() # get as a list
print(Get_As_List)

df_cars.axes
df_cars.axes[0]
len(df_cars.axes[0])

print(df_cars.axes)