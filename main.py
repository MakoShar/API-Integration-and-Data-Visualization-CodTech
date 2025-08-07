import requests
import matplotlib.pyplot as plt
import seaborn as sns
import json
import math
from datetime import datetime, timedelta
import random

# --- CONFIGURATION ---
API_KEY = 'a91b22dc90a5112a7039f416b62aeb38'  # Replace with your OpenWeatherMap API key
CITY = 'London'
URL = f'http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric'

# --- MOCK DATA GENERATOR ---
def generate_mock_weather_data():
    """Generate mock weather data for demonstration purposes"""
    mock_data = {
        "city": {"name": CITY},
        "list": []
    }
    
    base_time = datetime.now()
    base_temp = 20  # Base temperature in Celsius
    
    for i in range(40):  # 5 days of 3-hour forecasts
        time_offset = base_time + timedelta(hours=i*3)
        # Add some variation to temperature (sine wave + random noise)
        temp_variation = 5 * math.sin(i * 0.3) + random.uniform(-3, 3)
        temp = base_temp + temp_variation
        
        forecast_entry = {
            "dt_txt": time_offset.strftime("%Y-%m-%d %H:%M:%S"),
            "main": {
                "temp": round(temp, 1),
                "humidity": random.randint(40, 80),
                "pressure": random.randint(1000, 1020)
            },
            "weather": [{"main": "Clear", "description": "clear sky"}]
        }
        mock_data["list"].append(forecast_entry)
    
    return mock_data

# --- FETCH DATA FROM API ---
def fetch_weather_data():
    """Fetch weather data from API or use mock data if API key is not configured"""
    if API_KEY == 'YOUR_OPENWEATHERMAP_API_KEY':
        print("⚠️  Using mock data. To use real data:")
        print("1. Get a free API key from https://openweathermap.org/api")
        print("2. Replace 'YOUR_OPENWEATHERMAP_API_KEY' in the script with your actual key")
        print("3. Rerun the script\n")
        return generate_mock_weather_data()
    
    try:
        response = requests.get(URL)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching real data: {e}")
        print("🔄 Falling back to mock data...\n")
        return generate_mock_weather_data()

# --- PROCESS DATA ---
def process_data(data):
    """Extract temperature and time data from API response"""
    times = []
    temps = []
    humidity = []
    pressure = []
    
    for entry in data['list']:
        times.append(entry['dt_txt'])
        temps.append(entry['main']['temp'])
        humidity.append(entry['main']['humidity'])
        pressure.append(entry['main']['pressure'])
    
    return times, temps, humidity, pressure

# --- VISUALIZE DATA ---
def create_dashboard(times, temps, humidity, pressure):
    """Create a comprehensive weather dashboard with multiple visualizations"""
    # Set the style for better-looking plots
    plt.style.use('seaborn-v0_8')
    
    # Create subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle(f'Weather Dashboard for {CITY}', fontsize=16, fontweight='bold')
    
    # Plot 1: Temperature Trend
    axes[0, 0].plot(range(len(times)), temps, marker='o', linewidth=2, markersize=4, color='red')
    axes[0, 0].set_title('Temperature Forecast', fontweight='bold')
    axes[0, 0].set_ylabel('Temperature (°C)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Plot 2: Humidity Trend
    axes[0, 1].plot(range(len(times)), humidity, marker='s', linewidth=2, markersize=4, color='blue')
    axes[0, 1].set_title('Humidity Forecast', fontweight='bold')
    axes[0, 1].set_ylabel('Humidity (%)')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Pressure Trend
    axes[1, 0].plot(range(len(times)), pressure, marker='^', linewidth=2, markersize=4, color='green')
    axes[1, 0].set_title('Pressure Forecast', fontweight='bold')
    axes[1, 0].set_ylabel('Pressure (hPa)')
    axes[1, 0].set_xlabel('Time Points')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Temperature Distribution
    axes[1, 1].hist(temps, bins=10, alpha=0.7, color='orange', edgecolor='black')
    axes[1, 1].set_title('Temperature Distribution', fontweight='bold')
    axes[1, 1].set_xlabel('Temperature (°C)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].grid(True, alpha=0.3)
    
    # Add some statistics
    avg_temp = sum(temps) / len(temps)
    min_temp = min(temps)
    max_temp = max(temps)
    
    # Add text box with statistics
    stats_text = f'Avg: {avg_temp:.1f}°C\nMin: {min_temp:.1f}°C\nMax: {max_temp:.1f}°C'
    axes[1, 1].text(0.02, 0.98, stats_text, transform=axes[1, 1].transAxes, 
                    bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
                    verticalalignment='top', fontsize=10)
    
    plt.tight_layout()
    plt.show()
    
    # Create a correlation heatmap
    plt.figure(figsize=(8, 6))
    import pandas as pd
    df = pd.DataFrame({
        'Temperature': temps,
        'Humidity': humidity,
        'Pressure': pressure
    })
    
    correlation_matrix = df.corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": .8})
    plt.title('Weather Variables Correlation Matrix', fontweight='bold')
    plt.tight_layout()
    plt.show()

# --- MAIN DASHBOARD ---
def main():
    """Main function to run the weather dashboard"""
    print("🌤️  Weather Data Visualization Dashboard")
    print("=" * 40)
    print(f"📍 Fetching weather data for {CITY}...")
    
    try:
        data = fetch_weather_data()
        times, temps, humidity, pressure = process_data(data)
        
        print(f"✅ Successfully processed {len(temps)} data points")
        print(f"📊 Generating visualization dashboard...")
        
        create_dashboard(times, temps, humidity, pressure)
        
        print("🎉 Dashboard displayed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please check your internet connection and API key.")

if __name__ == "__main__":
    main()
