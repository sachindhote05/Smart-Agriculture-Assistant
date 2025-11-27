# 🔌 API Documentation

## CropHealth - API Endpoints

This document describes all available API endpoints in the CropHealth application.

## Base URL

```
http://localhost:5000
```

## Table of Contents

1. [Home Route](#home-route)
2. [Weather Routes](#weather-routes)
3. [Soil Routes](#soil-routes)
4. [Crop Routes](#crop-routes)
5. [Error Handling](#error-handling)
6. [External APIs](#external-apis)

---

## Home Route

### GET /

**Description**: Returns the home page with feature cards

**Method**: `GET`

**Parameters**: None

**Response**: HTML page with three feature cards

**Example**:
```bash
curl http://localhost:5000/
```

**Response Code**: 200 OK

---

## Weather Routes

### GET /weather

**Description**: Returns the weather forecast page

**Method**: `GET`

**Parameters**: None

**Response**: HTML weather page form

**Example**:
```bash
curl http://localhost:5000/weather
```

**Response Code**: 200 OK

---

### POST /weather

**Description**: Fetches weather data for a specific city and returns forecast

**Method**: `POST`

**Parameters**:
```
location (form data, required): City name
  - Type: string
  - Example: "Bhopal", "Mumbai", "London"
```

**Response Format**: HTML with JSON data injected

**Response Variables**:
```json
{
  "location": "City Name, Country Code",
  "temp": 28,
  "feels_like": 25,
  "description": "Partly Cloudy",
  "detailed_desc": "Partly Cloudy",
  "humidity": 65,
  "wind_speed": 12.5,
  "pressure": 1013,
  "clouds": 45,
  "icon": "⛅",
  "forecast": [
    {
      "day": "Mon",
      "icon": "☀️",
      "max_temp": 32,
      "min_temp": 22,
      "condition": "Clear",
      "precipitation": 0
    }
  ]
}
```

**Error Response**:
```json
{
  "error": "Location not found. Please try another city."
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/weather \
  -d "location=Bhopal"
```

**Response Code**: 
- 200 OK (Success)
- 400 Bad Request (Invalid input)

**Notes**:
- Uses Open-Meteo API for weather data
- No API key required
- Automatic timezone detection
- Temperature in Celsius
- Wind speed in km/h

---

## Soil Routes

### GET /soil

**Description**: Returns the soil testing page

**Method**: `GET`

**Parameters**: None

**Response**: HTML soil testing form

**Example**:
```bash
curl http://localhost:5000/soil
```

**Response Code**: 200 OK

---

### POST /soil

**Description**: Analyzes soil image and returns analysis results

**Method**: `POST`

**Content-Type**: `multipart/form-data`

**Parameters**:
```
file (form data, required): Image file
  - Type: File (PNG, JPG, JPEG, GIF, AVIF)
  - Max Size: Not limited (recommend < 10MB)
```

**Response Variables**:
```json
{
  "img_name": "filename.jpg",
  "moisture": "45",
  "nitrogen": "150 mg/kg",
  "phosphorus": "80 mg/kg",
  "potassium": "200 mg/kg",
  "ph": "6.5",
  "soil_type": "Loamy",
  "suggested_crop": "Wheat"
}
```

**Error Response**:
```json
{
  "error": "No file uploaded" 
  // or
  "error": "No file selected"
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/soil \
  -F "file=@soil_image.jpg"
```

**Response Code**:
- 200 OK (Success)
- 400 Bad Request (Invalid file)

**Notes**:
- Images stored in `/static/uploads/`
- Current response uses sample data
- TODO: Integrate trained ML model
- Supported formats: PNG, JPG, JPEG, GIF, AVIF

**File Naming**: 
- Original filename is preserved
- Files are not renamed or modified

---

## Crop Routes

### GET /crop

**Description**: Returns the crop disease detection page

**Method**: `GET`

**Parameters**: None

**Response**: HTML crop detection form

**Example**:
```bash
curl http://localhost:5000/crop
```

**Response Code**: 200 OK

---

### POST /crop

**Description**: Analyzes plant leaf image for disease detection

**Method**: `POST`

**Content-Type**: `multipart/form-data`

**Parameters**:
```
file (form data, required): Leaf image file
  - Type: File (PNG, JPG, JPEG, GIF, AVIF)
  - Max Size: Not limited (recommend < 10MB)
```

**Response Variables**:
```json
{
  "img_name": "filename.jpg",
  "result": "Healthy Leaf",
  "confidence": "98.5%"
}
```

**Error Response**:
```json
{
  "error": "No file uploaded"
  // or
  "error": "No file selected"
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/crop \
  -F "file=@leaf_image.jpg"
```

**Response Code**:
- 200 OK (Success)
- 400 Bad Request (Invalid file)

**Notes**:
- Images stored in `/static/uploads/`
- Current response uses sample data
- TODO: Integrate trained deep learning model
- Supported formats: PNG, JPG, JPEG, GIF, AVIF

**Possible Results** (after ML integration):
- Healthy Leaf
- Disease Name (Early Blight, Late Blight, Powdery Mildew, etc.)

---

## Error Handling

### Common Error Codes

| Code | Message | Cause |
|------|---------|-------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid input or file format |
| 404 | Not Found | Route doesn't exist |
| 500 | Internal Server Error | Server error |

### Error Response Format

```json
{
  "error": "Description of error"
}
```

### Validation Rules

#### File Upload
- **Allowed Extensions**: png, jpg, jpeg, gif, avif
- **Must Have**: File content
- **Must Specify**: name="file" in form

#### Location (Weather)
- **Required**: Non-empty string
- **Examples**: "Bhopal", "New York", "Tokyo"
- **Case Insensitive**: Works with any case

---

## External APIs

### Open-Meteo Weather API

**Base URL**: `https://api.open-meteo.com/v1/forecast`

**Documentation**: https://open-meteo.com/

#### Request Parameters

```
latitude (required): Location latitude
longitude (required): Location longitude
current (optional): Current weather variables
  - temperature_2m
  - relative_humidity_2m
  - apparent_temperature
  - weather_code
  - wind_speed_10m
  - cloud_cover
  
daily (optional): Daily forecast variables
  - weather_code
  - temperature_2m_max
  - temperature_2m_min
  - precipitation_sum
  - windspeed_10m_max
  
forecast_days (optional): Number of days (1-16)
timezone (optional): Timezone identifier (auto for automatic)
```

#### Response Format

```json
{
  "latitude": 23.1815,
  "longitude": 79.9864,
  "current": {
    "temperature_2m": 28.5,
    "relative_humidity_2m": 65,
    "weather_code": 2
  },
  "daily": {
    "time": ["2025-11-27", "2025-11-28"],
    "temperature_2m_max": [32, 30],
    "temperature_2m_min": [22, 20]
  }
}
```

#### Weather Codes

| Code | Condition |
|------|-----------|
| 0 | Clear sky |
| 1-2 | Mainly clear |
| 3 | Overcast |
| 45-48 | Fog |
| 51-55 | Drizzle |
| 61-65 | Rain |
| 71-75 | Snow |
| 80-82 | Rain showers |
| 85-86 | Snow showers |
| 95-99 | Thunderstorm |

---

### Geocoding API

**Base URL**: `https://geocoding-api.open-meteo.com/v1/search`

**Purpose**: Convert city names to coordinates

#### Request Parameters

```
name (required): City name
count (optional): Number of results (default: 10)
language (optional): Language code (default: en)
format (optional): Response format (default: json)
```

#### Response Format

```json
{
  "results": [
    {
      "name": "Bhopal",
      "latitude": 23.1815,
      "longitude": 79.9864,
      "country": "India",
      "country_code": "IN"
    }
  ]
}
```

---

## Rate Limiting

- **Open-Meteo**: Unlimited free tier
- **CropHealth**: No rate limiting implemented

---

## Authentication

- **Required**: None
- **API Keys**: Not required for free APIs used

---

## CORS (Cross-Origin Resource Sharing)

- **Enabled**: No (Flask-CORS not implemented)
- **Note**: API is accessed server-side, not from browser JavaScript

---

## Data Types

### Common Data Types

```
String: "Bhopal", "Wheat"
Integer: 28, 150, 65
Float: 12.5, 6.5
Percentage: "45%", "98.5%"
Array: [item1, item2, ...]
Object: {key: value, ...}
```

---

## Requests Library Usage

The application uses Python `requests` library to call external APIs:

```python
import requests

# Example: Geocoding API call
response = requests.get(
    'https://geocoding-api.open-meteo.com/v1/search',
    params={
        'name': 'Bhopal',
        'count': 1,
        'language': 'en',
        'format': 'json'
    },
    timeout=5
)
```

---

## Best Practices

1. **Always validate user input** before sending to APIs
2. **Use timeouts** for API calls (default: 5 seconds)
3. **Handle exceptions** for network errors
4. **Check HTTP status codes** before processing responses
5. **Store uploaded files** securely
6. **Clean up old uploads** periodically

---

## Testing

### Using cURL

```bash
# Test home route
curl http://localhost:5000/

# Test weather route
curl -X POST http://localhost:5000/weather \
  -d "location=Mumbai"

# Test soil route with file
curl -X POST http://localhost:5000/soil \
  -F "file=@test_soil.jpg"

# Test crop route with file
curl -X POST http://localhost:5000/crop \
  -F "file=@test_leaf.jpg"
```

### Using Python

```python
import requests

# Weather request
response = requests.post(
    'http://localhost:5000/weather',
    data={'location': 'Bhopal'}
)
print(response.text)

# File upload
with open('soil.jpg', 'rb') as f:
    files = {'file': f}
    response = requests.post(
        'http://localhost:5000/soil',
        files=files
    )
    print(response.text)
```

---

## Future API Additions

1. GET `/api/weather/<city>` - JSON response
2. GET `/api/soil/<image_id>` - Retrieve past analysis
3. POST `/api/predict` - Unified prediction endpoint
4. WebSocket support for real-time updates
5. Authentication endpoints
6. Data export endpoints (CSV, PDF)

---

**Last Updated**: November 27, 2025
**API Version**: 1.0.0
