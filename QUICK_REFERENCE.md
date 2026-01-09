# Quick Reference Guide

## 🚀 Quick Start (60 seconds)

### Windows

```bash
cd kolam-ai
setup.bat
# Then in two terminals:
# Terminal 1: cd backend && venv\Scripts\activate && python app.py
# Terminal 2: cd frontend && npm run dev
```

### macOS/Linux

```bash
cd kolam-ai
chmod +x setup.sh && ./setup.sh
# Then in two terminals:
# Terminal 1: cd backend && source venv/bin/activate && python app.py
# Terminal 2: cd frontend && npm run dev
```

Visit: **http://localhost:3000** ✨

---

## 📁 File Structure at a Glance

```
kolam-ai/
├── backend/                    Flask API + Image processing
├── frontend/                   React UI
├── README.md                   Full documentation
├── INSTALLATION.md             Setup instructions
├── PROJECT_SUMMARY.md          Project overview
├── FILE_MANIFEST.md           This file + file listing
├── setup.bat / setup.sh        Auto setup (run first!)
└── test_backend.py            Testing script
```

---

## 🔧 Configuration

### Change Backend Port

Edit `backend/app.py` line ~500:

```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change from 5000
```

Then update `frontend/src/api.js`:

```javascript
const API_BASE_URL = "http://localhost:5001";
```

### Change Frontend Port

Edit `frontend/vite.config.js`:

```javascript
server: {
    port: 3001,  // Changed from 3000
}
```

### Adjust Image Processing

Edit `backend/kolam_analysis/dot_detection.py`:

```python
def detect_dots_blob(image, min_area=30, max_area=600):  # Adjust min/max
```

---

## 📡 API Quick Reference

| Endpoint              | Method | Purpose                  |
| --------------------- | ------ | ------------------------ |
| `/health`             | GET    | Check if API is running  |
| `/upload`             | POST   | Upload image             |
| `/analyze`            | POST   | Analyze Kolam            |
| `/generate`           | POST   | Generate new Kolam       |
| `/regenerate`         | POST   | Regenerate from analysis |
| `/generate-from-dots` | POST   | Generate from dot count  |
| `/preview/<id>`       | GET    | Get uploaded image       |

### Example: Upload Image

```bash
curl -X POST -F "image=@kolam.jpg" http://localhost:5000/upload
```

### Example: Analyze

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"image_id":"kolam_20240109_120000"}' \
  http://localhost:5000/analyze
```

---

## 🧠 Algorithm Quick Reference

### 1. Preprocessing

- Convert BGR → Grayscale
- Normalize size to 600×600
- Apply CLAHE (contrast enhancement)
- Bilateral filter (noise removal)
- Canny edge detection

### 2. Dot Detection

- SimpleBlobDetector
- Area: 20-500px, Circularity: >0.5, Convexity: >0.7
- Returns: List of dot coordinates

### 3. Grid Clustering

- Sort dots by Y, group by tolerance (10px)
- Sort each row by X
- Creates NxN grid matrix

### 4. Symmetry Analysis

- **Vertical**: Flip left, compare right
- **Horizontal**: Flip top, compare bottom
- **Radial**: Rotate, compare with original
- Confidence: 0-1 correlation score

### 5. Loop Detection

- Contour detection
- Classify: Circularity >0.6 = loop, <0.6 = curve
- Find intersection points
- Count crossings

### 6. Kolam Generation

- Apply symmetry to dot matrix
- Generate Bezier curves
- Output: SVG or PNG

---

## 📊 Key Components

### React Components (5)

| Component      | Location                            | Purpose       |
| -------------- | ----------------------------------- | ------------- |
| Upload         | `src/components/Upload.jsx`         | Image upload  |
| AnalysisResult | `src/components/AnalysisResult.jsx` | Show analysis |
| KolamCanvas    | `src/components/KolamCanvas.jsx`    | Display Kolam |
| Home           | `src/pages/Home.jsx`                | Info page     |
| Generator      | `src/pages/Generator.jsx`           | Main page     |

### Python Modules (6)

| Module          | Location                            | Purpose          |
| --------------- | ----------------------------------- | ---------------- |
| preprocess      | `kolam_analysis/preprocess.py`      | Image prep       |
| dot_detection   | `kolam_analysis/dot_detection.py`   | Detect dots      |
| symmetry        | `kolam_analysis/symmetry.py`        | Analyze symmetry |
| loop_detection  | `kolam_analysis/loop_detection.py`  | Find loops       |
| kolam_generator | `kolam_analysis/kolam_generator.py` | Generate Kolams  |
| app             | `app.py`                            | Flask server     |

---

## 🐛 Common Issues & Fixes

| Issue              | Cause                  | Fix                            |
| ------------------ | ---------------------- | ------------------------------ |
| "Port 5000 in use" | Another app using port | Change port in `app.py`        |
| "No dots detected" | Low image contrast     | Use clearer Kolam image        |
| CORS error         | Backend not running    | Start backend: `python app.py` |
| npm not found      | Node not installed     | Install from nodejs.org        |
| Python not found   | Python not in PATH     | Use full path or reinstall     |

---

## 🎯 Usage Workflow

```
1. Upload Image
   └─ POST /upload → Returns image_id

2. Auto-Analyze
   └─ POST /analyze → Returns design principles

3. Regenerate
   ├─ Select symmetry type
   └─ POST /regenerate → Returns SVG

4. Export
   ├─ Download SVG/PNG
   ├─ Print
   └─ Share
```

---

## 📈 Performance Tips

1. **Optimize Images**

   - 500-800px size recommended
   - Clear contrast (dark dots on light background)
   - JPG or PNG format

2. **Improve Detection**

   - Adjust blob detection parameters in `dot_detection.py`
   - Tune preprocessing thresholds

3. **Faster Generation**
   - Use SVG (faster than PNG conversion)
   - Reduce grid size for complex images

---

## 🔐 Security Checklist

- [ ] CORS configured for your domain
- [ ] File upload size limits set
- [ ] Input validation enabled
- [ ] Error messages sanitized
- [ ] File permissions correct

---

## 📚 Documentation Map

| Document           | For          | Contains                            |
| ------------------ | ------------ | ----------------------------------- |
| README.md          | General info | Full guide, API, algorithms         |
| INSTALLATION.md    | Setup help   | Installation steps, troubleshooting |
| PROJECT_SUMMARY.md | Overview     | Architecture, features, statistics  |
| FILE_MANIFEST.md   | File listing | All files, organization             |
| This file          | Quick ref    | Fast lookup, commands               |

---

## 🚀 Deployment Quick Steps

### Local

```bash
python app.py  # Backend
npm run dev    # Frontend
```

### Production

```bash
# Backend
pip install gunicorn
gunicorn -w 4 app:app

# Frontend
npm run build
# Deploy 'dist' folder
```

### Docker

```bash
docker build -t kolam-ai .
docker run -p 5000:5000 kolam-ai
```

---

## 💡 Useful Commands

### Backend

```bash
# Run tests
python test_backend.py

# Check dependencies
pip freeze

# Update packages
pip install -r requirements.txt --upgrade
```

### Frontend

```bash
# Development
npm run dev

# Production build
npm run build

# Preview build
npm run preview
```

### Project

```bash
# Clean up
rm -rf backend/uploads/* backend/outputs/*

# Git
git add .
git commit -m "message"
git push
```

---

## 🎨 Customization Quick Guide

### Change UI Colors

Edit `frontend/tailwind.config.js`:

```javascript
theme: {
  extend: {
    colors: {
      primary: '#your-color',
    },
  },
}
```

### Add New API Endpoint

Edit `backend/app.py`:

```python
@app.route('/new-endpoint', methods=['POST'])
def new_endpoint():
    # Your code here
    return jsonify(result)
```

### Modify Algorithm

Edit relevant file in `backend/kolam_analysis/`:

```python
def your_function(param):
    # Your code
    return result
```

---

## 📊 Project Stats

- **Total Files:** 24
- **Total Code:** 4500+ lines
- **Backend Modules:** 6
- **React Components:** 5
- **API Endpoints:** 6
- **Algorithms:** 6
- **Documentation:** 1700+ lines

---

## ✅ Verification Checklist

After setup, verify:

- [ ] Backend running: http://localhost:5000/health
- [ ] Frontend running: http://localhost:3000
- [ ] Can upload image
- [ ] Analysis works
- [ ] Can download Kolam
- [ ] Symmetry options work
- [ ] Print works

---

## 🎓 Learning Path

1. **Start:** Read README.md overview
2. **Setup:** Follow INSTALLATION.md
3. **Explore:** Check `backend/app.py` and `frontend/src/App.jsx`
4. **Learn:** Review algorithms in `kolam_analysis/`
5. **Extend:** Modify and add features
6. **Deploy:** Follow production guide

---

## 📞 Quick Help

**Having issues?**

1. Check error message in terminal
2. Look in INSTALLATION.md troubleshooting
3. Run `test_backend.py` to verify setup
4. Check documentation in README.md
5. Review code comments

**Want to customize?**

1. Find relevant file in file structure
2. Edit configuration or code
3. Restart servers
4. Test changes

---

## 🎯 Next Steps

1. ✅ Run setup
2. ✅ Start servers
3. ✅ Open http://localhost:3000
4. ✅ Upload Kolam image
5. ✅ View analysis
6. ✅ Generate Kolam
7. ✅ Download result
8. ✅ Share project

**Happy Kolam generating! 🎨**

---

**Last Updated:** January 2024
**Version:** 1.0.0
**Status:** Production Ready ✅
