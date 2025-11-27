# 🌾 CropHealth - Smart Agriculture Assistant

A comprehensive Flask-based web application designed to help farmers with real-time weather forecasting, soil quality analysis, and crop disease detection using AI-powered deep learning.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Routes](#routes)
- [Technologies Used](#technologies-used)
- [API Integration](#api-integration)
- [Future Enhancements](#future-enhancements)
- [Contributors](#contributors)

## ✨ Features

### 🌤️ Weather Forecast
- Real-time weather data for any city worldwide
- 5-day weather forecast
- Temperature, humidity, wind speed, and pressure monitoring
- Smart farming recommendations based on weather conditions
- Automatic alerts for extreme weather conditions

### 🧪 Soil Testing
- Soil quality analysis with image upload
- Nutrient level detection (Nitrogen, Phosphorus, Potassium)
- Moisture and pH level analysis
- Soil type classification
- Crop recommendations based on soil analysis
- Interactive results display with visual cards

### 🌱 Crop Disease Detection
- Plant leaf disease detection using deep learning
- AI-powered predictions with confidence scores
- Image upload and analysis
- Disease identification and recommendations

### 🎨 User Interface
- Modern, responsive design
- Clean and intuitive navigation
- Mobile-friendly interface
- Smooth animations and transitions
- Color-coded information display

## 📁 Project Structure

```
crop_project/
├── app.py                      # Main Flask application
├── README.md                   # Project documentation
├── SETUP.md                    # Installation and setup guide
├── API_DOCUMENTATION.md        # API endpoints documentation
├── models/
│   └── model.h5               # Pre-trained deep learning model
├── static/
│   ├── css/
│   │   └── style.css          # Global styling
│   └── uploads/               # User uploaded images
│       ├── field-black-soil-with-green-hill-background_824507-673.avif
│       └── imgres (1).htm
├── templates/
│   ├── index.html             # Home page
│   ├── weather.html           # Weather forecast page
│   ├── soil.html              # Soil testing page
│   ├── crop.html              # Crop disease detection page
│   ├── result_weather.html    # Weather results
│   ├── result_soil.html       # Soil analysis results
│   ├── result_crop.html       # Crop detection results
│   └── result.html            # General results template
└── .venv/                     # Python virtual environment
```

## 🚀 Installation

### Prerequisites
- Python 3.11+
- pip (Python package manager)
- Modern web browser

### Step 1: Clone/Download Project

```bash
cd crop_project
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
.venv\Scripts\activate
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install flask requests
```

### Step 5: Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000/`

## 📖 Usage

### Home Page
- Navigate to `http://localhost:5000/`
- See three main features: Weather Check, Soil Testing, Crop Prediction
- Click on any card to navigate to that feature

### Weather Forecast
1. Navigate to `/weather`
2. Enter a city name (e.g., "Bhopal", "Mumbai", "London")
3. Click "Get Weather"
4. View current weather and 5-day forecast
5. Get smart farming recommendations based on conditions

### Soil Testing
1. Navigate to `/soil`
2. Upload a soil image
3. Click "Analyze Soil"
4. View detailed analysis including:
   - Moisture percentage
   - Nitrogen, Phosphorus, Potassium levels
   - Soil pH
   - Soil type
   - Recommended crops

### Crop Disease Detection
1. Navigate to `/crop`
2. Upload a plant leaf image
3. Click "Predict"
4. Get disease prediction with confidence score

## 🔗 Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page with feature cards |
| `/weather` | GET, POST | Weather forecast page |
| `/soil` | GET, POST | Soil testing page |
| `/crop` | GET, POST | Crop disease detection page |

### Route Details

#### GET /
Returns the home page with three feature cards.

#### GET/POST /weather
- **GET**: Returns weather page
- **POST**: Accepts city name, returns weather data from Open-Meteo API
- **Parameters**: `location` (city name)
- **Response**: Current weather, 5-day forecast, farming recommendations

#### GET/POST /soil
- **GET**: Returns soil testing page
- **POST**: Accepts image file, returns soil analysis
- **Parameters**: `file` (image file)
- **Response**: Soil analysis results with nutrient levels

#### GET/POST /crop
- **GET**: Returns crop detection page
- **POST**: Accepts image file, returns disease prediction
- **Parameters**: `file` (image file)
- **Response**: Disease prediction with confidence score

## 🛠️ Technologies Used

### Backend
- **Flask** - Python web framework
- **Requests** - HTTP library for API calls
- **Python 3.11** - Programming language

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with gradients and animations
- **Jinja2** - Template engine

### APIs
- **Open-Meteo** - Free weather API (no authentication required)
- **Geocoding API** - Location coordinates lookup

### Machine Learning
- **TensorFlow/Keras** - Model framework (model.h5)
- Deep learning model for soil and crop analysis

## 🌐 API Integration

### Weather API (Open-Meteo)

#### Geocoding API
```
GET https://geocoding-api.open-meteo.com/v1/search
Parameters:
  - name: City name
  - count: Number of results
  - language: Language code
  - format: Response format (json)
```

#### Weather API
```
GET https://api.open-meteo.com/v1/forecast
Parameters:
  - latitude: Latitude coordinate
  - longitude: Longitude coordinate
  - current: Current weather variables
  - daily: Daily forecast variables
  - forecast_days: Number of forecast days (1-16)
  - timezone: Timezone (auto)
```

**Response includes:**
- Temperature (°C)
- Humidity (%)
- Wind speed (m/s)
- Weather code and description
- 5-day forecast with max/min temperatures

## 🎨 Styling Features

- **Color Scheme**: Green (#0ca54d) for primary actions
- **Responsive Design**: Mobile, tablet, and desktop support
- **Animations**: Smooth transitions and hover effects
- **Backdrop Filters**: Glass morphism effect
- **Cards Layout**: Grid-based responsive layout

## 🔄 Data Flow

```
User Input (Browser)
    ↓
Flask Route Handler
    ↓
API Call (if needed)
    ↓
Data Processing
    ↓
Template Rendering
    ↓
Response to Browser
    ↓
Display Results
```

## 📋 Key Features Implementation

### Weather Forecast
- Accepts city name input
- Queries Open-Meteo Geocoding API for coordinates
- Fetches weather data based on coordinates
- Maps WMO weather codes to readable conditions and emojis
- Generates farming recommendations based on temperature and humidity
- Displays 5-day forecast

### Soil Analysis
- File upload with validation
- Stores uploaded images in `/static/uploads/`
- Returns sample soil analysis (TODO: Integrate ML model)
- Displays results in a 2-column grid layout
- Shows recommendations for crops

### Crop Disease Detection
- File upload with validation
- Image processing (TODO: Integrate ML model)
- Returns confidence scores
- Displays results with images

## ⚙️ Configuration

### Upload Settings
- **Max File Size**: No limit set (configurable in app.py)
- **Allowed Extensions**: PNG, JPG, JPEG, GIF, AVIF
- **Upload Directory**: `static/uploads/`

### API Settings
- **Weather API**: Open-Meteo (free, no API key required)
- **Request Timeout**: 5 seconds
- **Units**: Metric (Celsius, km/h)

## 🔮 Future Enhancements

1. **Machine Learning Integration**
   - Integrate trained TensorFlow models for soil analysis
   - Integrate crop disease detection model
   - Real-time model predictions

2. **Database Integration**
   - Store user uploads and results
   - User authentication and profiles
   - Historical data tracking

3. **Advanced Features**
   - Crop yield prediction
   - Pest management recommendations
   - Fertilizer optimization
   - Water management system

4. **Mobile App**
   - React Native or Flutter mobile application
   - Offline functionality
   - Push notifications

5. **Data Analytics**
   - User insights and statistics
   - Regional weather patterns
   - Crop performance tracking

6. **IoT Integration**
   - Soil moisture sensors
   - Temperature sensors
   - Real-time data from fields

## 🐛 Troubleshooting

### "City not found" Error
- Ensure correct city name spelling
- Try alternative city names (e.g., "Bhopal" instead of "bhopal")
- Check internet connection

### Image Upload Issues
- Ensure file is in supported format (PNG, JPG, JPEG, GIF, AVIF)
- File should be less than 10MB
- Clear browser cache if needed

### Application Not Starting
- Ensure Python 3.11+ is installed
- Activate virtual environment
- Check that all dependencies are installed (`pip install -r requirements.txt`)

### Styling Issues
- Clear browser cache
- Ensure `static/css/style.css` is in correct location
- Check console for CSS errors

## 📞 Support

For issues or questions:
1. Check the documentation files
2. Review API responses in browser console
3. Check Flask terminal for error messages

## 👥 Contributors

- **Sachin** ✨
- **Nihal** ✨
- **Ridhhi** ✨

**Institution**: LNCTE (Lakshmi Narain College of Technology and Engineering)

## 📜 License

This project is created for educational purposes.

## 🙏 Acknowledgments

- Open-Meteo for free weather API
- Flask framework documentation
- Bootstrap and CSS best practices
- All contributors and team members

---

**Last Updated**: November 27, 2025
**Version**: 1.0.0
