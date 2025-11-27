# 🚀 Setup & Installation Guide

## CropHealth - Complete Setup Instructions

This guide will help you set up and run the CropHealth application on your system.

## 📋 Prerequisites

Before starting, ensure you have:
- **OS**: Windows, macOS, or Linux
- **Python**: Version 3.11 or higher
- **pip**: Python package manager (comes with Python)
- **Git** (optional, for cloning)
- **Browser**: Chrome, Firefox, Safari, or Edge
- **Internet Connection**: Required for weather API

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| RAM | 2 GB | 4 GB+ |
| Disk Space | 500 MB | 1 GB |
| Python | 3.11 | 3.11+ |
| Internet | Required | Required |

## 🔧 Installation Steps

### Step 1: Verify Python Installation

**Windows:**
```bash
python --version
```

**macOS/Linux:**
```bash
python3 --version
```

You should see: `Python 3.11.x` or higher

If not installed, download from [python.org](https://www.python.org/)

### Step 2: Navigate to Project Directory

**Windows:**
```bash
cd C:\Users\[YourUsername]\Desktop\crop_project
```

**macOS/Linux:**
```bash
cd ~/Desktop/crop_project
```

Or navigate using file explorer/finder to the project folder.

### Step 3: Create Virtual Environment

A virtual environment isolates project dependencies.

**Windows:**
```bash
python -m venv .venv
```

**macOS/Linux:**
```bash
python3 -m venv .venv
```

This creates a `.venv` folder in your project directory.

### Step 4: Activate Virtual Environment

**Windows (Command Prompt):**
```bash
.venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
.venv\Scripts\Activate.ps1
```

If PowerShell restriction error appears, run:
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

✅ **Success**: You should see `(.venv)` in your terminal prompt.

### Step 5: Install Dependencies

```bash
pip install flask requests
```

Or install from requirements.txt (if you have one):
```bash
pip install -r requirements.txt
```

**Dependencies installed:**
- `flask` - Web framework
- `requests` - HTTP library

Verify installation:
```bash
pip list
```

You should see:
```
Flask==3.x.x
requests==2.x.x
```

### Step 6: Verify Project Structure

Ensure all folders exist:
```
crop_project/
├── app.py
├── README.md
├── API_DOCUMENTATION.md
├── SETUP.md (this file)
├── models/
│   └── model.h5
├── static/
│   ├── css/
│   │   └── style.css
│   └── uploads/
└── templates/
    ├── index.html
    ├── weather.html
    ├── soil.html
    ├── crop.html
    ├── result_weather.html
    ├── result_soil.html
    ├── result_crop.html
    └── result.html
```

If any folders are missing, create them:

**Windows:**
```bash
mkdir static\uploads
mkdir templates
mkdir models
```

**macOS/Linux:**
```bash
mkdir -p static/uploads
mkdir -p templates
mkdir -p models
```

### Step 7: Run the Application

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
 * Restarting with reloader
```

✅ **Success!** Your application is running.

### Step 8: Access the Application

Open your browser and visit:
```
http://localhost:5000
```

or

```
http://127.0.0.1:5000
```

You should see the CropHealth home page with three feature cards.

---

## 📱 Using the Application

### Home Page
- Click any card to navigate to that feature
- Cards have hover effects

### Weather Feature
1. Go to `/weather`
2. Enter city name: "Bhopal", "Mumbai", "London", etc.
3. Click "Get Weather"
4. View current conditions and 5-day forecast

### Soil Testing
1. Go to `/soil`
2. Click "Choose file" and select a soil image
3. Click "Analyze Soil"
4. View detailed soil analysis

### Crop Detection
1. Go to `/crop`
2. Click "Choose file" and select a plant leaf image
3. Click "Predict"
4. View disease detection results

---

## 🛠️ Configuration

### Flask Settings

Edit `app.py` to modify:

```python
# Debug mode (auto-reload on changes)
app.run(debug=True)

# Change host/port
app.run(host='0.0.0.0', port=8000)

# Production mode
app.run(debug=False, host='0.0.0.0', port=80)
```

### Upload Directory

Change upload location in `app.py`:

```python
UPLOAD_FOLDER = 'static/uploads'  # Current
UPLOAD_FOLDER = '/path/to/uploads'  # Custom path
```

### Allowed File Types

Edit in `app.py`:

```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'avif'}
# Add more: add 'bmp', 'tiff', etc.
```

### API Timeout

Change timeout for API requests:

```python
requests.get(url, timeout=5)  # Current: 5 seconds
requests.get(url, timeout=10) # Increase to 10 seconds
```

---

## 🌐 Network Configuration

### Local Network Access

To access from other devices on your network:

```bash
python app.py --host 0.0.0.0
```

Then access from another computer:
```
http://[YOUR_IP]:5000
```

Find your IP:
- **Windows**: `ipconfig` → IPv4 Address
- **macOS/Linux**: `ifconfig` → inet

### Port Configuration

If port 5000 is already in use:

```bash
python app.py --port 8080
```

Then access:
```
http://localhost:8080
```

---

## 🔒 Troubleshooting

### Issue: "Command not found: python"

**Solution:**
- Windows: Use `py` instead of `python`
- macOS/Linux: Use `python3` instead of `python`

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
# Ensure virtual environment is activated (see (.venv) in prompt)
pip install flask requests
```

### Issue: "Address already in use"

**Solution:**
```bash
# Kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID [PID] /F

# macOS/Linux:
lsof -i :5000
kill -9 [PID]
```

### Issue: Virtual environment won't activate

**Windows Solution:**
```bash
# If standard method fails, try:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.venv\Scripts\Activate.ps1
```

### Issue: "City not found" in weather

**Solution:**
- Check spelling: "bhopal" not "bhopel"
- Try country code: "Bhopal, India"
- Try major cities: "New York", "London"

### Issue: Image upload not working

**Solution:**
- Ensure `/static/uploads/` directory exists
- Create it if missing:
  ```bash
  mkdir static/uploads
  ```
- Check file format (PNG, JPG, JPEG, GIF, AVIF only)
- Keep file size under 10MB

### Issue: Styling looks broken

**Solution:**
- Clear browser cache: Ctrl+Shift+Delete (Chrome/Firefox)
- Verify CSS file exists: `static/css/style.css`
- Check file path in `<link>` tag
- Restart Flask server

---

## 📦 Dependency Management

### View Installed Packages

```bash
pip list
```

### Create Requirements File

```bash
pip freeze > requirements.txt
```

### Install from Requirements

```bash
pip install -r requirements.txt
```

### Update Packages

```bash
pip install --upgrade flask requests
```

### Uninstall Packages

```bash
pip uninstall flask requests
```

---

## 🧪 Testing

### Test Routes

```bash
# Windows: Use PowerShell or Command Prompt

# Test home page
curl http://localhost:5000/

# Test weather route
curl -X POST http://localhost:5000/weather -d "location=Bhopal"

# Test soil upload
curl -X POST http://localhost:5000/soil -F "file=@test.jpg"
```

### Browser Developer Tools

1. Press `F12` to open Developer Tools
2. Go to **Console** tab
3. Go to **Network** tab to see API calls
4. Go to **Sources** to debug JavaScript

---

## 🚪 Stopping the Server

**Method 1**: Press `Ctrl+C` in terminal

**Method 2**: Close the terminal window

**Note**: Always stop properly to release the port

---

## 🔄 Updating the Application

### Update Code

```bash
# Make changes to files
# Changes auto-reload in debug mode
# Press refresh in browser to see changes
```

### Update Dependencies

```bash
pip install --upgrade flask requests
```

### Restart Server

```bash
# Stop: Ctrl+C
# Start: python app.py
```

---

## 🐛 Debug Mode

### Enable Debug Mode (default)

In `app.py`:
```python
if __name__ == "__main__":
    app.run(debug=True)  # Auto-reload enabled
```

### Disable for Production

```python
if __name__ == "__main__":
    app.run(debug=False)  # Auto-reload disabled
```

### View Logs

Check terminal output:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

---

## 📊 Performance Optimization

### Reduce Load Time

1. Optimize images before upload
2. Minimize CSS/JavaScript (if added)
3. Use browser caching

### Handle Large Files

Current setup handles reasonably large files, but:
1. Keep images under 10MB
2. Test with your typical file sizes
3. Monitor `static/uploads/` folder size

---

## 🔐 Security Notes

### Development vs Production

**Development:**
- Use `debug=True`
- Open to localhost only
- OK for testing

**Production:**
- Use `debug=False`
- Use WSGI server (Gunicorn, uWSGI)
- Add authentication
- Use HTTPS
- Validate all inputs

### File Upload Security

Current implementation:
- ✅ Validates file extensions
- ❌ Doesn't validate file content (add in production)
- ❌ Doesn't limit file size (add in production)

---

## 📚 Additional Resources

### Flask Documentation
- Official Docs: https://flask.palletsprojects.com/
- Tutorial: https://flask.palletsprojects.com/tutorial/

### Python Virtual Environments
- Docs: https://docs.python.org/3/venv/
- Guide: https://realpython.com/python-virtual-environments-a-primer/

### Weather API (Open-Meteo)
- Website: https://open-meteo.com/
- Documentation: https://open-meteo.com/en/docs
- Playground: https://open-meteo.com/en/docs/geocoding-api

---

## 🎓 Learning Path

1. **Understand HTML/CSS**: Review `templates/` and `static/css/`
2. **Learn Flask Basics**: Study `app.py` routes
3. **Explore APIs**: Check API calls in `app.py`
4. **Integrate ML Models**: Add model.h5 predictions
5. **Database**: Add database for data persistence
6. **Deploy**: Deploy to Heroku, AWS, or local server

---

## ✅ Checklist

Before considering setup complete:

- [ ] Python 3.11+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (flask, requests)
- [ ] All folders exist
- [ ] `app.py` is in root directory
- [ ] `static/uploads/` directory exists
- [ ] `templates/` has all HTML files
- [ ] Server starts without errors
- [ ] Can access `http://localhost:5000`
- [ ] Weather feature works with city input
- [ ] Can upload images to soil/crop routes
- [ ] Styling loads correctly

---

## 🆘 Need Help?

1. Check this guide again
2. Review terminal output for error messages
3. Check browser console (F12)
4. Try restarting: Stop server (Ctrl+C) → Start again
5. Clear browser cache
6. Deactivate/reactivate virtual environment

---

## 📞 Quick Reference

```bash
# Activate virtual environment
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS/Linux

# Install dependencies
pip install flask requests

# Run application
python app.py

# Stop server
Ctrl+C

# Access application
http://localhost:5000
```

---

**Last Updated**: November 27, 2025
**Setup Version**: 1.0.0
