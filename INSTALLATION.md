# Installation & Setup Guide

## 🚀 Quick Start (Windows)

### Step 1: Prerequisites

Ensure you have installed:

- **Python 3.8 or higher** - Download from https://www.python.org/downloads/
- **Node.js 16+** - Download from https://nodejs.org/

### Step 2: Run Setup Script

Navigate to the project folder and double-click `setup.bat`:

```
kolam-ai/
└── setup.bat  ← Double-click this
```

This will automatically:

- Create Python virtual environment
- Install Python dependencies
- Install Node dependencies

### Step 3: Start the Application

**Terminal 1 (Backend):**

```bash
cd backend
venv\Scripts\activate
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
```

**Terminal 2 (Frontend - new terminal window):**

```bash
cd frontend
npm run dev
```

You should see:

```
Local:            http://localhost:3000/
```

### Step 4: Open Browser

Visit **http://localhost:3000** - Kolam AI should be running!

---

## 🐧 Setup for macOS/Linux

### Step 1: Prerequisites

```bash
# Check Python
python3 --version

# Check Node
node --version
```

If not installed, use Homebrew:

```bash
brew install python@3.9 node
```

### Step 2: Run Setup Script

```bash
chmod +x setup.sh
./setup.sh
```

### Step 3: Start Application

**Terminal 1:**

```bash
cd backend
source venv/bin/activate
python app.py
```

**Terminal 2:**

```bash
cd frontend
npm run dev
```

### Step 4: Open Browser

Visit **http://localhost:3000**

---

## 🔧 Manual Setup (if setup script fails)

### Backend Setup

1. **Navigate to backend:**

   ```bash
   cd backend
   ```

2. **Create virtual environment:**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Verify installation:**

   ```bash
   python -c "import cv2; print('OpenCV installed')"
   python -c "import numpy; print('NumPy installed')"
   python -c "import flask; print('Flask installed')"
   ```

5. **Run server:**
   ```bash
   python app.py
   ```

### Frontend Setup

1. **Navigate to frontend:**

   ```bash
   cd frontend
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Verify installation:**

   ```bash
   npm list react vite
   ```

4. **Start dev server:**
   ```bash
   npm run dev
   ```

---

## 🐛 Troubleshooting Installation

### Issue: "Python not found"

```bash
# Check Python path
python --version
# or
python3 --version
```

**Solution:** Add Python to PATH or use full path: `C:\Python39\python.exe`

### Issue: "pip: command not found"

```bash
# Use python module directly
python -m pip install -r requirements.txt
```

### Issue: "OpenCV installation failed"

```bash
# Try pre-built wheel
pip install opencv-python==4.8.1.78
```

### Issue: "npm install stuck"

```bash
# Clear npm cache
npm cache clean --force

# Remove node_modules
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

### Issue: "Port 5000 already in use"

Change Flask port in `backend/app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

Update frontend in `frontend/src/api.js`:

```javascript
const API_BASE_URL = "http://localhost:5001"; // Updated port
```

### Issue: "Port 3000 already in use"

Change Vite port in `frontend/vite.config.js`:

```javascript
server: {
    port: 3001,  // Changed from 3000
}
```

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] Backend running at http://localhost:5000/health
- [ ] Frontend running at http://localhost:3000
- [ ] Can upload image (try sample in `backend/uploads/`)
- [ ] Image analysis works
- [ ] Kolam generation works
- [ ] Can download SVG/PNG

---

## 📊 System Requirements

| Component  | Requirement                    |
| ---------- | ------------------------------ |
| Python     | 3.8+                           |
| Node.js    | 16+                            |
| RAM        | 2GB minimum, 4GB recommended   |
| Disk Space | 500MB (including dependencies) |
| OS         | Windows, macOS, Linux          |

---

## 🔒 Security Notes

1. **CORS Configuration:** Currently allows all origins (development)

   - For production: Configure `CORS(app, resources={r"/api/*": {"origins": "your-domain.com"}})`

2. **File Upload Limits:** Currently unlimited

   - For production: Add `MAX_CONTENT_LENGTH = 16 * 1024 * 1024` (16MB)

3. **Database:** Currently uses in-memory storage
   - For production: Use MongoDB or SQLite

---

## 🚀 Production Deployment

### Backend (with Gunicorn)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend (build for production)

```bash
npm run build
# Deploy 'dist' folder to hosting (Vercel, Netlify, etc.)
```

### Docker Setup

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:

```bash
docker build -t kolam-ai .
docker run -p 5000:5000 kolam-ai
```

---

## 📚 Additional Resources

- **Python Virtual Environments:** https://docs.python.org/3/tutorial/venv.html
- **OpenCV Installation:** https://docs.opencv.org/master/d5/de5/tutorial_py_setup_in_windows.html
- **React Documentation:** https://react.dev/
- **Vite Documentation:** https://vitejs.dev/
- **Flask Documentation:** https://flask.palletsprojects.com/

---

## ❓ Getting Help

If you encounter issues:

1. Check error messages carefully
2. Look in Troubleshooting section above
3. Verify all prerequisites are installed
4. Check logs in terminal
5. Try manual setup if script fails
6. Clear cache: `pip cache purge`, `npm cache clean --force`

---

## 🎉 Next Steps

Once installed:

1. **Try the application:** http://localhost:3000
2. **Run backend tests:** `python test_backend.py`
3. **Explore the code:** Start with `frontend/src/App.jsx` and `backend/app.py`
4. **Customize:** Follow the README for customization guide
5. **Deploy:** Use production deployment steps above

Happy Kolam generating! 🎨
