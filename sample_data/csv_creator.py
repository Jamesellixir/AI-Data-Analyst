import pandas as pd
import numpy as np

np.random.seed(42)
data = {
    "Month": ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"] * 3,
    "Region": ["North"]*12 + ["South"]*12 + ["West"]*12,
    "Product": np.random.choice(
        ["Chatbot Pro", "Automation Suite", "Document AI"], 36
    ),
    "Revenue_USD": np.random.randint(5000, 30000, 36),
    "Units_Sold": np.random.randint(5, 50, 36),
    "Customer_Rating": np.round(np.random.uniform(3.5, 5.0, 36), 1)
}
pd.DataFrame(data).to_csv("sample_sales.csv", index=False)
print("Sample CSV created.")