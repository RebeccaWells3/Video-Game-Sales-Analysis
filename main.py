import pandas as pd


vgdata = pd.read_csv('vgsales.csv')

#what genre had the most global sales?
genre_groups = vgdata.groupby('Genre')

genre_global_sales = genre_groups['Global_Sales']

print(genre_global_sales.sum('Global_Sales'))

#what publisher had the most global sales?
publisher_groups = vgdata.groupby('Publisher')

publisher_global_sales = publisher_groups['Global_Sales']

publisher_sales_totals = publisher_global_sales.sum('Global_Sales')

print(publisher_sales_totals.sort_values(ascending=False))

#what was the most popular genre in each region?
na = genre_groups['NA_Sales']
print('North America: ')
print(na.sum('NA_Sales').sort_values(ascending=False))

eu = genre_groups['EU_Sales']
print('EU:')
print(eu.sum('EU_Sales').sort_values(ascending=False))

jp = genre_groups['JP_Sales']
print('JP: ')
print(jp.sum('JP_Sales').sort_values(ascending=False))

other = genre_groups['Other_Sales']
print('Other')
print(other.sum('Other_Sales').sort_values(ascending=False))
