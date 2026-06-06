import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create a figure
    fig, ax = plt.subplots(figsize=(10, 6))

    # 2. Create scatter plot (Saara data points draw karega)
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Original Data', s=10)

    # 3. Create first line of best fit (1880 se lekar 2050 tak)
    # linregress() automatically data ko analyze karke slope aur intercept nikalta hai
    res_1 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # 1880 se 2050 tak saare saal (years) generate karein
    x_1 = pd.Series([i for i in range(1880, 2051)])
    
    # y = mx + b (Equation of a line) use karke predictions nikalein
    y_1 = res_1.slope * x_1 + res_1.intercept
    
    # Line draw karein
    plt.plot(x_1, y_1, 'r', label='Best Fit Line 1 (1880-2050)')

    # 4. Create second line of best fit (Sirf 2000 se lekar 2050 tak)
    # Pehle data ko filter karein taaki sirf 2000 aur uske baad ka data mile
    df_2000 = df[df['Year'] >= 2000]
    
    # Naye data ka naya linear regression
    res_2 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_2 = pd.Series([i for i in range(2000, 2051)])
    y_2 = res_2.slope * x_2 + res_2.intercept
    plt.plot(x_2, y_2, 'green', label='Best Fit Line 2 (2000-2050)')

    # 5. Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()