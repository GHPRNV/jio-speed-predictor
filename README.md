# JIO 4G Speed Predictor - PWA

A Progressive Web App for predicting JIO 4G internet speeds in Karnataka.

## 🚀 Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **PWA**: Service Worker + Web App Manifest
- **Hosting**: Vercel

## 📁 Project Structure

```
speed_project/
├── api/
│   └── index.py          # Flask API (Vercel serverless function)
├── public/
│   ├── index.html        # Main HTML page
│   ├── styles.css        # CSS styles
│   ├── app.js            # Frontend JavaScript
│   ├── sw.js             # Service Worker for PWA
│   ├── manifest.json     # PWA Manifest
│   └── icons/            # App icons
├── jio_speed_model.pkl   # ML Model (you need to add this)
├── vercel.json           # Vercel configuration
├── requirements.txt      # Python dependencies
└── README.md
```

## 🛠️ Local Development

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your ML model** (`jio_speed_model.pkl`) to the root folder

3. **Run locally**:
   ```bash
   cd api
   python index.py
   ```
   Open http://localhost:5000

## 🌐 Deploy to Vercel

1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel**:
   ```bash
   vercel login
   ```

3. **Deploy**:
   ```bash
   vercel
   ```

4. **For production**:
   ```bash
   vercel --prod
   ```

## 📱 PWA Features

- ✅ Installable on mobile/desktop
- ✅ Offline capable (caches static assets)
- ✅ Responsive design
- ✅ App-like experience

## 🎨 Generate Icons

To generate all icon sizes from the SVG:

```bash
pip install Pillow cairosvg
python generate_icons.py
```

## ⚠️ Important

Make sure `jio_speed_model.pkl` is in the project root before deploying. The model should accept a DataFrame with columns `['signal_strength', 'is_download']`.
