
                                  #Showing Plot Graph

import pandas as pd
import matplotlib.pyplot as plt

data ={
    'Year':[2020,2021,2022,2023],
    'Sales':[100,150,200,250],
    'Profit':[20,30,40,50],
    'Expenses':[80,120,160,200]
}
data2 =pd.DataFrame(data)

plt.plot(data2["Year"],data2["Sales"],label="Sales")
plt.plot(data2["Year"],data2["Profit"],label="Profit")
plt.plot(data2["Year"],data2["Expenses"],label="Expenses")


plt.title("Finance Analysis")
plt.xlabel("Year")
plt.ylabel("Amount")
plt.legend()
plt.show()
