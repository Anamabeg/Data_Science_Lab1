import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename):
    """Reads data from a CSV file using pandas."""
    return pd.read_csv(filename)

def plot_line_graph(df):
    """Produces a line plot for GDP trends over time."""
    plt.figure(figsize=(10, 6))
    plt.plot(df['Year'], df['Bangladesh'], label='Bangladesh', marker='o')
    plt.plot(df['Year'], df['India'], label='India', marker='s')
    plt.plot(df['Year'], df['Pakistan'], label='Pakistan', marker='^')
    
    plt.title('GDP Growth Trends (2015-2024)')
    plt.xlabel('Year')
    plt.ylabel('GDP (Billion USD)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_bar_chart(df):
    """Produces a bar chart comparing GDP for the year 2024."""
    latest = df.iloc[-1]
    countries = ['Bangladesh', 'India', 'Pakistan']
    values = [latest['Bangladesh'], latest['India'], latest['Pakistan']]
    
    plt.figure(figsize=(8, 5))
    plt.bar(countries, values, color=['green', 'orange', 'blue'])
    plt.title('Country GDP Comparison (2024)')
    plt.xlabel('Country')
    plt.ylabel('GDP (Billion USD)')
    plt.tight_layout()
    plt.show()

def plot_scatter_plot(df):
    """Produces a scatter plot to show correlation."""
    plt.figure(figsize=(8, 5))
    plt.scatter(df['Bangladesh'], df['Pakistan'], color='red')
    plt.title('Correlation: Bangladesh vs Pakistan GDP')
    plt.xlabel('Bangladesh GDP')
    plt.ylabel('Pakistan GDP')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Main Execution
if __name__ == "__main__":
    # Ensure 'data.csv' is in the same folder as this script
    df = load_data('data.csv')
    
    # Generate the visuals
    plot_line_graph(df)
    plot_bar_chart(df)
    plot_scatter_plot(df)