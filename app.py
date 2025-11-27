from flask import Flask, render_template, request
import os
import requests
from datetime import datetime

app = Flask(__name__)

# Create uploads folder if it doesn't exist
UPLOAD_FOLDER = 'static/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'avif'}

# Geocoding API for getting coordinates
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
# Open-Meteo Weather API (completely free, no API key needed)
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/soil', methods=['GET', 'POST'])
def soil():
    img_name = None
    result = None
    
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template("soil.html", error="No file uploaded")
        
        file = request.files['file']
        if file.filename == '':
            return render_template("soil.html", error="No file selected")
        
        if file and allowed_file(file.filename):
            filename = file.filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            img_name = filename
            
            # TODO: Add your soil analysis model here
            result = {
                'moisture': '45%',
                'nitrogen': '150 mg/kg',
                'phosphorus': '80 mg/kg',
                'potassium': '200 mg/kg',
                'ph': '6.5',
                'soil_type': 'Loamy',
                'suggested_crop': 'Wheat'
            }
            
            return render_template("soil.html", img_name=img_name, **result)
    
    return render_template("soil.html")

@app.route('/weather', methods=['GET', 'POST'])
def weather():
    weather_data = None
    
    if request.method == 'POST':
        location = request.form.get('location', '').strip()
        
        if not location:
            weather_data = {'error': 'Please enter a location'}
        else:
            try:
                # Get coordinates for the location using Geocoding API
                geo_params = {
                    'name': location,
                    'count': 1,
                    'language': 'en',
                    'format': 'json'
                }
                geo_response = requests.get(GEOCODING_URL, params=geo_params, timeout=5)
                
                if geo_response.status_code != 200 or 'results' not in geo_response.json() or len(geo_response.json()['results']) == 0:
                    weather_data = {'error': f'Location "{location}" not found. Please try another city.'}
                else:
                    location_data = geo_response.json()['results'][0]
                    latitude = location_data['latitude']
                    longitude = location_data['longitude']
                    city_name = location_data['name']
                    country = location_data.get('country', '')
                    
                    # Get weather data
                    weather_params = {
                        'latitude': latitude,
                        'longitude': longitude,
                        'current': 'temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,cloud_cover',
                        'forecast_days': 5,
                        'daily': 'weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max',
                        'timezone': 'auto'
                    }
                    
                    weather_response = requests.get(WEATHER_URL, params=weather_params, timeout=5)
                    weather_response.raise_for_status()
                    weather_json = weather_response.json()
                    
                    current = weather_json['current']
                    daily = weather_json['daily']
                    
                    # Map WMO codes to conditions
                    def get_weather_condition(code):
                        code_mapping = {
                            0: ('Clear', '☀️'),
                            1: ('Mostly Clear', '☀️'),
                            2: ('Partly Cloudy', '⛅'),
                            3: ('Overcast', '☁️'),
                            45: ('Foggy', '🌫️'),
                            48: ('Foggy', '🌫️'),
                            51: ('Light Drizzle', '🌧️'),
                            53: ('Moderate Drizzle', '🌧️'),
                            55: ('Dense Drizzle', '🌧️'),
                            61: ('Slight Rain', '🌧️'),
                            63: ('Moderate Rain', '🌧️'),
                            65: ('Heavy Rain', '🌧️'),
                            71: ('Slight Snow', '❄️'),
                            73: ('Moderate Snow', '❄️'),
                            75: ('Heavy Snow', '❄️'),
                            80: ('Slight Rain Showers', '🌧️'),
                            81: ('Moderate Rain Showers', '🌧️'),
                            82: ('Violent Rain Showers', '🌧️'),
                            85: ('Slight Snow Showers', '❄️'),
                            86: ('Heavy Snow Showers', '❄️'),
                            95: ('Thunderstorm', '⛈️'),
                            96: ('Thunderstorm with Hail', '⛈️'),
                            99: ('Thunderstorm with Hail', '⛈️'),
                        }
                        return code_mapping.get(code, ('Unknown', '⛅'))
                    
                    condition_text, icon = get_weather_condition(current['weather_code'])
                    
                    weather_info = {
                        'location': f"{city_name}, {country}",
                        'temp': int(current['temperature_2m']),
                        'feels_like': int(current['apparent_temperature']),
                        'description': condition_text,
                        'humidity': current['relative_humidity_2m'],
                        'wind_speed': round(current['wind_speed_10m'], 1),
                        'cloud_cover': current['cloud_cover'],
                        'icon': icon,
                        'forecast': []
                    }
                    
                    # Process 5-day forecast
                    for i in range(len(daily['time'])):
                        day_date = datetime.strptime(daily['time'][i], '%Y-%m-%d')
                        day_name = day_date.strftime('%a')
                        
                        condition_text, icon = get_weather_condition(daily['weather_code'][i])
                        
                        forecast_item = {
                            'day': day_name,
                            'icon': icon,
                            'max_temp': int(daily['temperature_2m_max'][i]),
                            'min_temp': int(daily['temperature_2m_min'][i]),
                            'condition': condition_text,
                            'precipitation': daily['precipitation_sum'][i]
                        }
                        weather_info['forecast'].append(forecast_item)
                    
                    weather_data = weather_info
                    
            except requests.exceptions.Timeout:
                weather_data = {'error': 'Request timed out. Please try again.'}
            except requests.exceptions.RequestException as e:
                weather_data = {'error': f'Error fetching weather data: {str(e)}'}
            except Exception as e:
                weather_data = {'error': f'An error occurred: {str(e)}'}
    
    return render_template("weather.html", weather=weather_data)

@app.route('/crop', methods=['GET', 'POST'])
def crop():
    img_name = None
    result = None
    confidence = None
    
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template("crop.html", error="No file uploaded")
        
        file = request.files['file']
        if file.filename == '':
            return render_template("crop.html", error="No file selected")
        
        if file and allowed_file(file.filename):
            filename = file.filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            img_name = filename
            
            # TODO: Add your crop disease detection model here
            result = "Healthy Leaf"
            confidence = "98.5%"
            
            return render_template("crop.html", img_name=img_name, result=result, confidence=confidence)
    
    return render_template("crop.html")


if __name__ == "__main__":
    app.run(debug=True)
