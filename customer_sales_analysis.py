import pandas as pd, numpy as np, matplotlib.pyplot as plt
np.random.seed(42)
n = 1000
dates = pd.date_range('2025-01-01', '2025-12-31', periods=n)
customers = [f'Customer_{i}' for i in np.random.randint(1, 201, n)]
products = np.random.choice(['Laptop','Mobile','Headphones','Watch','Tablet','Shoes','Bag','Camera'], n, p=[.12,.22,.18,.12,.08,.12,.10,.06])
regions = np.random.choice(['North','South','East','West'], n, p=[.3,.25,.2,.25])
price_map = {'Laptop':55000,'Mobile':18000,'Headphones':2500,'Watch':4000,'Tablet':22000,'Shoes':3000,'Bag':2000,'Camera':35000}
quantity = np.random.randint(1, 5, n)
price = np.array([price_map[p] for p in products]) * np.random.uniform(.9, 1.1, n)

df = pd.DataFrame({'Order_Date':dates,'Customer':customers,'Product':products,'Region':regions,'Quantity':quantity,'Price':price.round(0)})
df['Sales'] = df.Quantity * df.Price
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

print(df.head())
print("Total Sales:", df.Sales.sum())
print(df.groupby('Product').Sales.sum().sort_values(ascending=False))
print(df.groupby('Region').Sales.sum())
print(df.groupby('Customer').Sales.sum().sort_values(ascending=False).head(5))

df['Month'] = df.Order_Date.dt.to_period('M').dt.to_timestamp()
df.groupby('Month').Sales.sum().plot(marker='o', title='Monthly Sales Trend')
plt.show()
df.groupby('Product').Sales.sum().plot(kind='bar', title='Sales by Product')
plt.show()
df.groupby('Region').Sales.sum().plot(kind='pie', autopct='%1.1f%%', title='Sales by Region')
plt.show()