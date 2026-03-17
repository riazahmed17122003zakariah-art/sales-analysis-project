import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Product":["Laptop","Phone","Monitor","Tablet","Xbox"],
    "Price":[70000,35000,20000,30000,140000],
    "Quantity":[3,6,4,5,4],
    "City":["Karachi","Islamabad","Lahore","Multan","Peshawar"]
}

df = pd.DataFrame(data)
plt.figure(figsize=(8,5))
df["Total"] = df["Price"] * df["Quantity"]

total_sales_by_product = df.groupby("Product")["Total"].sum()
total_sales_by_city = df.groupby("City")["Total"].sum()

plt.subplot(1,2,1)
total_sales_by_product.plot(kind="bar",color="green")
plt.title("Total Sales Per Product")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.subplot(1,2,2)
total_sales_by_city.plot(kind="pie",autopct="%1.1f%%")
plt.title("Total Sales Per City")
plt.savefig("sales_dashboard.png")
plt.tight_layout()
plt.show()
plt.suptitle("Sales Analysis Dashboard")
df.to_excel("sales_data.xlsx",index=False)
