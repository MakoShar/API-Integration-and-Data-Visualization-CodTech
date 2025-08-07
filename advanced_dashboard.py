"""
Enhanced Weather Dashboard with Additional Features
This version includes more advanced visualizations and data analysis
"""

import requests
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import math
import random

# --- CONFIGURATION ---
API_KEY = 'YOUR_OPENWEATHERMAP_API_KEY'  # Replace with your OpenWeatherMap API key
CITIES = ['London', 'Paris', 'New York', 'Tokyo', 'Sydney']  # Multiple cities for comparison
BASE_URL = 'http://api.openweathermap.org/data/2.5/forecast'

def generate_mock_weather_data(city_name):
    """Generate realistic mock weather data for a specific city"""
    mock_data = {
        "city": {"name": city_name},
        "list": []
    }
    
    base_time = datetime.now()
    # Different base temperatures for different cities
    city_base_temps = {
        'London': 15, 'Paris': 18, 'New York': 20, 
        'Tokyo': 22, 'Sydney': 25
    }
    base_temp = city_base_temps.get(city_name, 20)
    
    for i in range(40):  # 5 days of 3-hour forecasts
        time_offset = base_time + timedelta(hours=i*3)
        # Add seasonal and daily variations
        daily_variation = 8 * math.sin(i * 0.26)  # Daily temperature cycle
        seasonal_variation = 3 * math.sin(i * 0.05)  # Slight seasonal trend
        random_noise = random.uniform(-2, 2)
        
        temp = base_temp + daily_variation + seasonal_variation + random_noise
        
        forecast_entry = {
            "dt_txt": time_offset.strftime("%Y-%m-%d %H:%M:%S"),
            "main": {
                "temp": round(temp, 1),
                "humidity": random.randint(30, 90),
                "pressure": random.randint(995, 1025),
                "feels_like": round(temp + random.uniform(-2, 2), 1)
            },
            "weather": [{"main": "Clear", "description": "clear sky"}],
            "wind": {"speed": random.uniform(0, 15)}
        }
        mock_data["list"].append(forecast_entry)
    
    return mock_data

def fetch_weather_data_for_city(city):
    """Fetch weather data for a specific city"""
    if API_KEY == 'YOUR_OPENWEATHERMAP_API_KEY':
        return generate_mock_weather_data(city)
    
    try:
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        print(f"⚠️  Falling back to mock data for {city}")
        return generate_mock_weather_data(city)

def create_multi_city_dashboard():
    """Create a comprehensive dashboard comparing multiple cities"""
    print("🌍 Multi-City Weather Comparison Dashboard")
    print("=" * 50)
    
    # Fetch data for all cities
    all_city_data = {}
    for city in CITIES:
        print(f"📍 Fetching data for {city}...")
        all_city_data[city] = fetch_weather_data_for_city(city)
    
    # Process data into a combined DataFrame
    combined_data = []
    for city, data in all_city_data.items():
        for entry in data['list'][:24]:  # First 24 entries (3 days)
            combined_data.append({
                'City': city,
                'DateTime': entry['dt_txt'],
                'Temperature': entry['main']['temp'],
                'Humidity': entry['main']['humidity'],
                'Pressure': entry['main']['pressure'],
                'FeelsLike': entry['main']['feels_like'],
                'WindSpeed': entry.get('wind', {}).get('speed', 0)
            })
    
    df = pd.DataFrame(combined_data)
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    
    # Create comprehensive visualizations
    plt.style.use('seaborn-v0_8')
    fig = plt.figure(figsize=(20, 15))
    
    # 1. Temperature comparison across cities
    plt.subplot(3, 3, 1)
    for city in CITIES:
        city_data = df[df['City'] == city]
        plt.plot(city_data.index, city_data['Temperature'], marker='o', label=city, linewidth=2)
    plt.title('Temperature Comparison Across Cities', fontweight='bold', fontsize=14)
    plt.ylabel('Temperature (°C)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 2. Average temperature by city (bar chart)
    plt.subplot(3, 3, 2)
    avg_temps = df.groupby('City')['Temperature'].mean().sort_values(ascending=True)
    bars = plt.bar(avg_temps.index, avg_temps.values, color=plt.cm.viridis(np.linspace(0, 1, len(avg_temps))))
    plt.title('Average Temperature by City', fontweight='bold', fontsize=14)
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45)
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.1, f'{height:.1f}°C', 
                ha='center', va='bottom', fontweight='bold')
    
    # 3. Humidity comparison
    plt.subplot(3, 3, 3)
    humidity_data = df.groupby('City')['Humidity'].mean().sort_values()
    plt.barh(humidity_data.index, humidity_data.values, color='lightblue')
    plt.title('Average Humidity by City', fontweight='bold', fontsize=14)
    plt.xlabel('Humidity (%)')
    
    # 4. Temperature vs Humidity scatter plot
    plt.subplot(3, 3, 4)
    colors = plt.cm.Set3(np.linspace(0, 1, len(CITIES)))
    for i, city in enumerate(CITIES):
        city_data = df[df['City'] == city]
        plt.scatter(city_data['Temperature'], city_data['Humidity'], 
                   label=city, alpha=0.7, s=50, color=colors[i])
    plt.title('Temperature vs Humidity', fontweight='bold', fontsize=14)
    plt.xlabel('Temperature (°C)')
    plt.ylabel('Humidity (%)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 5. Pressure comparison
    plt.subplot(3, 3, 5)
    for city in CITIES:
        city_data = df[df['City'] == city]
        plt.plot(city_data.index, city_data['Pressure'], marker='s', label=city, linewidth=2)
    plt.title('Pressure Comparison', fontweight='bold', fontsize=14)
    plt.ylabel('Pressure (hPa)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 6. Wind speed comparison
    plt.subplot(3, 3, 6)
    wind_data = df.groupby('City')['WindSpeed'].mean().sort_values(ascending=False)
    plt.bar(wind_data.index, wind_data.values, color='lightgreen')
    plt.title('Average Wind Speed by City', fontweight='bold', fontsize=14)
    plt.ylabel('Wind Speed (m/s)')
    plt.xticks(rotation=45)
    
    # 7. Correlation heatmap
    plt.subplot(3, 3, 7)
    correlation_data = df[['Temperature', 'Humidity', 'Pressure', 'FeelsLike', 'WindSpeed']].corr()
    sns.heatmap(correlation_data, annot=True, cmap='coolwarm', center=0, 
                square=True, linewidths=0.5, cbar_kws={"shrink": .8})
    plt.title('Weather Variables Correlation', fontweight='bold', fontsize=14)
    
    # 8. Temperature distribution
    plt.subplot(3, 3, 8)
    for city in CITIES:
        city_data = df[df['City'] == city]
        plt.hist(city_data['Temperature'], alpha=0.6, label=city, bins=10)
    plt.title('Temperature Distribution', fontweight='bold', fontsize=14)
    plt.xlabel('Temperature (°C)')
    plt.ylabel('Frequency')
    plt.legend()
    
    # 9. Summary statistics
    plt.subplot(3, 3, 9)
    plt.axis('off')
    summary_stats = df.groupby('City').agg({
        'Temperature': ['mean', 'min', 'max'],
        'Humidity': 'mean'
    }).round(1)
    
    summary_text = "City Weather Summary:\n\n"
    for city in CITIES:
        temp_mean = summary_stats.loc[city, ('Temperature', 'mean')]
        temp_min = summary_stats.loc[city, ('Temperature', 'min')]
        temp_max = summary_stats.loc[city, ('Temperature', 'max')]
        humidity_mean = summary_stats.loc[city, ('Humidity', 'mean')]
        
        summary_text += f"{city}:\n"
        summary_text += f"  Avg: {temp_mean}°C ({temp_min}-{temp_max}°C)\n"
        summary_text += f"  Humidity: {humidity_mean}%\n\n"
    
    plt.text(0.1, 0.9, summary_text, transform=plt.gca().transAxes, 
             fontsize=10, verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.suptitle('🌤️ Comprehensive Weather Dashboard - Multi-City Analysis', 
                 fontsize=18, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.show()
    
    print("✅ Multi-city dashboard generated successfully!")
    print(f"📊 Analyzed data for {len(CITIES)} cities with {len(df)} total data points")

def main():
    """Main function with user choice"""
    print("🌤️  Advanced Weather Data Visualization")
    print("=" * 45)
    
    if API_KEY == 'YOUR_OPENWEATHERMAP_API_KEY':
        print("⚠️  Using mock data for demonstration.")
        print("💡 To use real data, get a free API key from:")
        print("   https://openweathermap.org/api")
        print()
    
    create_multi_city_dashboard()

if __name__ == "__main__":
    main()
