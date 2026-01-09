# Kolam AI Generator

## 🎨 Project Overview

**Kolam AI** is a full-stack web application that analyzes traditional Tamil Kolam (Rangoli) designs and algorithmically regenerates them using computer vision and rule-based algorithms.

### Key Features:

- ✅ Upload and analyze Kolam images
- ✅ Extract design principles (dots, symmetry, loops, intersections)
- ✅ Regenerate Kolams with different symmetry types
- ✅ Download as SVG or PNG
- ✅ Generate Kolams from custom dot counts
- ✅ Explainable AI (no black-box models)
- ✅ Responsive design for mobile and desktop

---

## 🔧 Technology Stack

### Backend

- **Python 3.8+**
- **Flask** - REST API framework
- **OpenCV** - Image processing and computer vision
- **NumPy** - Numerical computations
- **Pillow (PIL)** - Image manipulation
- **SciPy** - Scientific computing

### Frontend

- **React 18** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **SVG** - Vector graphics rendering

### Architecture

```
Frontend (React)          Backend (Flask)         Processing
┌──────────────────┐     ┌─────────────┐        ┌──────────────┐
│ Upload Component │────>│  /upload    │        │   OpenCV     │
│                  │     │             │        │   NumPy      │
│ Analysis Display │────>│  /analyze   │───────>│   Algorithms │
│                  │     │             │        │              │
│ Canvas Display   │────>│  /generate  │        │              │
└──────────────────┘     └─────────────┘        └──────────────┘
```

---

## 📁 Project Structure

```
kolam-ai/
│
├── backend/
│   ├── app.py                          # Main Flask application
│   ├── requirements.txt                 # Python dependencies
│   │
│   └── kolam_analysis/
│       ├── __init__.py
│       ├── preprocess.py               # Image preprocessing
│       ├── dot_detection.py            # Dot grid detection
│       ├── symmetry.py                 # Symmetry analysis
│       ├── loop_detection.py           # Loop/curve detection
│       └── kolam_generator.py          # Kolam generation algorithm
│
├── frontend/
│   ├── public/
│   │   └── index.html                  # Main HTML file
│   │
│   ├── src/
│   │   ├── main.jsx                    # React entry point
│   │   ├── App.jsx                     # Main app component
│   │   ├── index.css                   # Global styles
│   │   ├── api.js                      # API client
│   │   │
│   │   ├── components/
│   │   │   ├── Upload.jsx              # Image upload component
│   │   │   ├── AnalysisResult.jsx      # Analysis display
│   │   │   └── KolamCanvas.jsx         # Generated kolam display
│   │   │
│   │   └── pages/
│   │       ├── Home.jsx                # Home/info page
│   │       └── Generator.jsx           # Main generator page
│   │
│   ├── package.json                    # NPM dependencies
│   ├── vite.config.js                  # Vite configuration
│   ├── tailwind.config.js              # Tailwind configuration
│   └── postcss.config.js               # PostCSS configuration
│
└── README.md                            # This file
```

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+ installed
- Node.js 16+ installed
- npm or yarn package manager

### Backend Setup

1. **Navigate to backend directory:**

   ```bash
   cd backend
   ```

2. **Create virtual environment (recommended):**

   ```bash
   python -m venv venv

   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run Flask server:**
   ```bash
   python app.py
   ```
   Server will start at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory (new terminal):**

   ```bash
   cd frontend
   ```

2. **Install Node dependencies:**

   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```
   Frontend will open at `http://localhost:3000`

### Verify Setup

- Backend API: http://localhost:5000/health
- Frontend: http://localhost:3000

---

## 📡 API Endpoints

### 1. **POST `/upload`**

Upload a Kolam image file.

**Request:**

```
Content-Type: multipart/form-data
{
  "image": <file>
}
```

**Response:**

```json
{
  "image_id": "kolam_20240109_120000",
  "filename": "kolam_20240109_120000.png",
  "upload_time": "20240109_120000",
  "message": "Image uploaded successfully"
}
```

---

### 2. **POST `/analyze`**

Analyze uploaded Kolam image to extract design principles.

**Request:**

```json
{
  "image_id": "kolam_20240109_120000"
}
```

**Response:**

```json
{
  "image_id": "kolam_20240109_120000",
  "grid_size": {
    "rows": 7,
    "cols": 7
  },
  "dot_count": 49,
  "design_principles": {
    "dot_grid_size": "7x7",
    "symmetry": ["vertical", "horizontal"],
    "symmetry_details": {
      "vertical": {
        "detected": true,
        "axis_x": 175,
        "correlation": 0.92
      },
      "horizontal": {
        "detected": true,
        "axis_y": 175,
        "correlation": 0.89
      },
      "radial": {
        "detected": false,
        "rotation_angle": 0.0,
        "correlation": 0.45
      }
    },
    "loops": 3,
    "curves": 8,
    "intersections": 12,
    "crossings": 2
  },
  "visualization": {
    "dots": [
      {"x": 100, "y": 100},
      ...
    ],
    "intersections": [
      {"x": 150, "y": 150},
      ...
    ]
  }
}
```

---

### 3. **POST `/generate`**

Generate a new Kolam from design principles.

**Request:**

```json
{
  "grid_size": {"rows": 7, "cols": 7},
  "symmetry": "vertical",
  "dot_matrix": [[1,1,1,...], ...],  // optional
  "output_format": "svg"              // or "png"
}
```

**Response (SVG):**

```
Content-Type: image/svg+xml
<svg>...</svg>
```

**Response (PNG):**

```
Content-Type: image/png
<binary PNG data>
```

---

### 4. **POST `/regenerate`**

Regenerate Kolam from previously analyzed image with different settings.

**Request:**

```json
{
  "image_id": "kolam_20240109_120000",
  "symmetry": "horizontal",
  "output_format": "svg"
}
```

**Response:** SVG or PNG file

---

### 5. **POST `/generate-from-dots`**

Generate Kolam from custom dot count (bonus feature).

**Request:**

```json
{
  "dot_count": 25,
  "symmetry": "radial"
}
```

**Response:** SVG file

---

### 6. **GET `/preview/<image_id>`**

Get preview of uploaded image.

**Response:** PNG image file

---

## 🧠 Algorithm Details

### 1. **Image Preprocessing**

```python
preprocess_kolam_image(image_path) → (original, grayscale, normalized, edges)
```

- Convert to grayscale
- Normalize size and contrast
- Apply bilateral filtering for noise reduction
- Edge detection using Canny algorithm

### 2. **Dot Detection**

```python
detect_dots_blob(image) → [(x, y), ...]
```

- Uses SimpleBlobDetector from OpenCV
- Filters by area, circularity, and convexity
- Returns list of dot center coordinates

### 3. **Grid Clustering**

```python
cluster_dots_into_grid(dots, tolerance=10) → (grid_dots, grid_size)
```

- Clusters nearby dots into grid positions
- Estimates grid dimensions
- Extracts binary dot matrix

### 4. **Symmetry Analysis**

```python
analyze_symmetry(image) → {
  "symmetry_types": ["vertical", "horizontal", ...],
  "vertical": {...},
  "horizontal": {...},
  "radial": {...}
}
```

- Detects vertical, horizontal, and radial symmetry
- Uses image correlation for symmetry detection
- Returns symmetry confidence scores

### 5. **Loop & Curve Detection**

```python
analyze_loops_and_curves(image, contours) → {
  "num_loops": int,
  "num_curves": int,
  "num_intersections": int,
  ...
}
```

- Detects contours in edge-detected image
- Classifies as loops (closed) or curves (open)
- Identifies intersection points
- Counts loop crossings

### 6. **Kolam Generation**

```python
KolamGenerator(grid_size).generate_symmetric_kolam(dot_matrix, symmetry_type)
```

- Creates dot matrix from input
- Applies selected symmetry transformation
- Generates Bezier curves connecting dots
- Outputs SVG or PIL Image

---

## 🎯 How It Works (User Flow)

1. **Upload Phase**

   - User selects Kolam image
   - Frontend sends to `/upload` endpoint
   - Backend stores image, returns `image_id`

2. **Analysis Phase**

   - Frontend automatically calls `/analyze` with `image_id`
   - Backend processes image through pipeline:
     - Preprocessing → Dot Detection → Clustering
     - Symmetry Analysis → Loop/Curve Detection
   - Returns comprehensive design analysis

3. **Visualization Phase**

   - Frontend displays extracted design principles
   - Shows dot grid, symmetry type, loop count, etc.

4. **Regeneration Phase**

   - User selects symmetry type
   - Frontend calls `/regenerate` or `/generate`
   - Backend generates new Kolam using algorithms
   - Frontend renders SVG in canvas

5. **Export Phase**
   - User downloads as SVG or PNG
   - Can print directly from browser

---

## 📚 Code Examples

### Using the Backend API (Python)

```python
import requests

# 1. Upload image
with open('kolam.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post('http://localhost:5000/upload', files=files)
    image_id = response.json()['image_id']

# 2. Analyze image
response = requests.post('http://localhost:5000/analyze',
    json={'image_id': image_id})
analysis = response.json()
print(f"Grid size: {analysis['grid_size']}")
print(f"Symmetry: {analysis['design_principles']['symmetry']}")

# 3. Generate Kolam
response = requests.post('http://localhost:5000/generate',
    json={
        'grid_size': analysis['grid_size'],
        'symmetry': 'vertical',
        'output_format': 'svg'
    })
svg_content = response.text
```

### Using the Frontend Components

```jsx
import { uploadImage, analyzeImage, regenerateFromAnalysis } from "./api";

// Upload
const result = await uploadImage(file);

// Analyze
const analysis = await analyzeImage(result.image_id);

// Regenerate
const svg = await regenerateFromAnalysis(result.image_id, "vertical", "svg");
```

---

## 🎨 Customization Guide

### Change API Base URL

Edit `frontend/src/api.js`:

```javascript
const API_BASE_URL = "http://your-backend-url:5000";
```

### Adjust Grid Spacing

Edit `backend/kolam_analysis/kolam_generator.py`:

```python
generator = KolamGenerator(grid_size, dot_spacing=50)  # Change from 40 to 50
```

### Modify Blob Detection Parameters

Edit `backend/kolam_analysis/dot_detection.py`:

```python
def detect_dots_blob(image, min_area=30, max_area=600):  # Adjust thresholds
    ...
```

### Add New Symmetry Type

Edit `backend/kolam_analysis/kolam_generator.py`:

```python
def _apply_diagonal_symmetry(self, dot_matrix):
    # Implement diagonal symmetry logic
    ...
```

---

## 🐛 Troubleshooting

### Issue: "Failed to load image"

- **Solution:** Ensure image format is JPG, PNG, GIF, or BMP
- Check image file is not corrupted

### Issue: "No dots detected"

- **Solution:** Image might have low contrast
- Try uploading a clearer Kolam image
- Adjust `min_area` and `max_area` in dot detection

### Issue: CORS error

- **Solution:** Ensure Flask CORS is enabled (it is by default)
- Check frontend is accessing correct backend URL
- Clear browser cache

### Issue: API not responding

- **Solution:** Verify backend is running: `http://localhost:5000/health`
- Check Python version (3.8+)
- Reinstall dependencies: `pip install -r requirements.txt --upgrade`

---

## 📦 Building for Production

### Backend

```bash
cd backend
# Set Flask environment
set FLASK_ENV=production  # or: export FLASK_ENV=production

# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Frontend

```bash
cd frontend
npm run build
# Deploy contents of 'dist' folder to hosting service
```

---

## 🎓 Educational Value

This project demonstrates:

- **Computer Vision:** Image preprocessing, edge detection, feature detection
- **Image Processing:** Blob detection, contour analysis, symmetry detection
- **Algorithms:** Clustering, grid detection, curve generation
- **Full-Stack Development:** REST API design, frontend-backend integration
- **Cultural Computing:** Preserving and analyzing traditional art

---

## 📄 Performance Metrics

- **Image Analysis:** ~1-2 seconds per image (600x600px)
- **Kolam Generation:** <100ms
- **SVG Rendering:** Real-time for grids up to 20x20
- **Frontend Load:** ~2-3 seconds with all dependencies

---

## 🚀 Future Enhancements

1. **ML Model Integration:** Train CNN to classify Kolam types
2. **Animation:** Animate Kolam drawing process (Turtle Graphics style)
3. **Database:** Store user designs and patterns
4. **Mobile App:** React Native for iOS/Android
5. **Social Features:** Share and save designs
6. **Pattern Library:** Pre-built Kolam patterns
7. **AR Visualization:** Augmented reality Kolam placement

---

## 📚 References

- **OpenCV Documentation:** https://docs.opencv.org/
- **Kolam Art History:** https://en.wikipedia.org/wiki/Rangoli
- **Computer Vision Basics:** https://www.coursera.org/courses?search=computer%20vision

---

## 📝 License

This project is created for educational purposes. Feel free to use, modify, and distribute.

---

## 👤 Author

Created as a hackathon project demonstrating AI applications in cultural heritage preservation.

---

## 💡 Tips for Best Results

1. **Image Upload:**

   - Use clear, well-lit Kolam images
   - Avoid shadows and reflections
   - JPG or PNG format recommended
   - 500x500px to 800x800px optimal

2. **Dot Detection:**

   - Ensure dots are clearly visible
   - High contrast between dots and background

3. **Symmetry Analysis:**

   - Works best with perfectly symmetric patterns
   - Partial symmetries are detected with lower confidence

4. **Generation:**
   - Experiment with different symmetry types
   - Download and compare with original

---

## 🙏 Acknowledgments

Dedicated to preserving Tamil cultural heritage through technology.

**Happy Kolam generation! 🎨**
