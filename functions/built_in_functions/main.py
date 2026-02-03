# Dictionary of products with price and quantity sold as strings
products = {
    "Apple": ["1.20", "50"],   # "Item": [price, quantity sold]
    "Banana": ["0.50", "100"],
    "Cherry": ["2.50", "25"],
    "Mango": ["1.75", "40"]
}
#Zip iki ve daha üstü listeyi indeksine göre birleştirir.Tuple içinde saklar

total_sales_list = []
for key,value in products.items():
    value[0]=float(value[0])
    value[1]=int(value[1])
    #Değerler kalıcı değişir
    total_sales_list.append(value[0]*value[1])

total_sum=sum(total_sales_list)
min_sales=min(total_sales_list)
max_sales=max(total_sales_list)

for (urun,sales) in zip(products.keys(),total_sales_list):
    print(f"Total sales for {urun}: ${sales}.")
print(f"Total sum of all sales: ${total_sum}.")
print(f"Minimum sales: ${min_sales}.")
print(f"Maximum sales: ${max_sales}.")
