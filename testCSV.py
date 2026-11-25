import numpy as np #import numpy - np is the placeholder name so we dont have to type a lot
#numpy is used for math (all of the math)
import pandas as pd #pandas is used for making and managing data tables
from pathlib import Path #used to manage file and folder locations

# Initialize the modern NumPy random generator (seed for reproducibility)
rng = np.random.default_rng(seed=42)

# 1. Create x values (e.g., 100 points from 0 to 10)
x = np.linspace(0, 10, 100) #1st, last, how many
#x is created as a numpy array

# 2. Define the straight line (y = mx + b)
slope = 2.5
intercept = 1.0
y_clean = slope * x + intercept #y_clean is a new array with every index pushed through y=mx+b from earlier

# 3. Generate Gaussian (normal) noise and add it to the line
noise = rng.normal(loc=0.0, scale=1.5, size=x.shape)  #average noise = 0, std dev = 1.5, same #values as x
y_noisy = y_clean + noise

# 1. Define the path and create data/raw/ if it doesn't exist
output_path = Path("data/raw/noisy_line.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

# 2. Build the DataFrame and save to CSV
df = pd.DataFrame({"x": x, "y": y_noisy}) #build a dataframe (table) with pandas
df.to_csv(output_path, index=False) #dataframe to csv in output_path, output=false means dont include now numbers as an extra column
