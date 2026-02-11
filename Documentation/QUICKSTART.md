# Emotion Classifier - Quick Start Guide

Get up and running in 5 minutes!

---

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Python Dependencies (2 min)

```bash
# Navigate to project directory
cd emotion-classifier

# Install required packages
pip install -r requirements.txt
```

Expected output:
```
Successfully installed flask-3.0.0 flask-cors-4.0.0 torch-2.0.1 transformers-4.35.0 numpy-1.24.3
```

### Step 2: Start Backend Server (1 min)

```bash
# In a terminal, run:
python app.py
```

Expected output:
```
======================================================================
EMOTION DETECTION WEB APPLICATION
======================================================================
[INFO] Starting Flask server on http://localhost:5000
[INFO] Database: emotion_history.db
[INFO] Model: j-hartmann/emotion-english-distilroberta-base
======================================================================
[INFO] Loading emotion classification model...
[SUCCESS] Model loaded successfully!
 * Running on http://0.0.0.0:5000
```

✅ **Backend is running!** Keep this terminal open.

### Step 3: Start Frontend Server (1 min)

Open a **new terminal** in the same directory:

```bash
# Option A: Using Python's built-in server
python -m http.server 8000

# Option B: Using Node's http-server (if installed)
npx http-server

# Option C: Just open the HTML file
# Open file:///full/path/to/index.html in your browser
```

### Step 4: Open in Browser (1 min)

Open your browser to:
- `http://localhost:8000` (if using python -m http.server)
- `http://localhost:8080` (if using http-server)
- Or just open `index.html` directly

✅ **You're done!** 🎉

---

## ✨ Testing the App

### Test 1: Analyze a Happy Text

1. Click **"Detect Emotion"** in the sidebar
2. Copy and paste:
   ```
   I am so happy and excited about this wonderful day!
   ```
3. Click **"Analyze Emotion"**
4. See the result: Joy 😊 (high confidence)

### Test 2: Analyze a Sad Text

1. Enter:
   ```
   I feel so sad and disappointed right now.
   ```
2. Click **"Analyze Emotion"**
3. See the result: Sadness 😢 (high confidence)

### Test 3: Check History

1. Click **"History"** in the sidebar
2. See your previous analyses as cards
3. Each card shows the text, emotions, and timestamp

### Test 4: Multiple Emotions

1. Enter:
   ```
   I'm excited about the event but also nervous and a bit scared!
   ```
2. See multiple emotions detected with different confidence levels

---

## 📊 Understanding Results

### Confidence Score
- **90-100%**: Very confident
- **70-90%**: Confident
- **50-70%**: Somewhat confident
- **Below 50%**: Weak detection

### Emotion Types

| Emoji | Emotion | Example |
|-------|---------|---------|
| 😊 | Joy | Happy, pleased, delighted |
| 😢 | Sadness | Sad, unhappy, depressed |
| 😠 | Anger | Angry, furious, annoyed |
| 😨 | Fear | Scared, afraid, anxious |
| 😲 | Surprise | Surprised, shocked, amazed |
| 🤢 | Disgust | Disgusted, repulsed, bothered |
| 😐 | Neutral | Normal, calm, objective |

---

## 🛠️ Troubleshooting

### "Failed to connect to server"

**Check 1**: Is Flask backend running?
```bash
# You should see this in the Flask terminal:
[INFO] Starting Flask server on http://localhost:5000
```

**Check 2**: Are you using http:// (not file://)?
- ❌ Wrong: `file:///Users/name/project/index.html`
- ✅ Right: `http://localhost:8000`

**Solution**: Start the frontend server:
```bash
python -m http.server 8000
```

### "Model not loaded"

**Why**: Model is downloading on first run (~600MB)

**Solution**:
1. Keep Flask running
2. Check terminal for progress
3. First request takes 30-60 seconds
4. Subsequent requests are fast

### CORS Error in Browser Console

**Cause**: Frontend and backend not communicating

**Solution**:
1. Flask must be running on `http://localhost:5000`
2. Frontend must be served via HTTP (not file://)
3. Both terminals must be open

### Text not analyzing

**Checks**:
- Text must be at least 3 characters
- Model must be loaded (check Flask terminal)
- Network connection is required

---

## 📱 Usage Tips

### Desktop Experience
- Full sidebar navigation
- Large analysis form
- Card-based history view
- Best experience

### Mobile Experience
- Sidebar moves to bottom
- Optimized for touch
- Stacked layouts
- Tap icons only

### Keyboard Shortcuts
- `Tab` - Navigate buttons
- `Enter` - Submit form
- `Esc` - (Can add custom)

---

## 🔧 Common Tasks

### Task 1: Clear History

1. Go to **History**
2. Click **"🗑️ Clear All History"**
3. Confirm deletion
4. History is cleared

### Task 2: Analyze Different Text Types

Try these for different results:

**Positive:**
```
I absolutely love this! It's amazing and wonderful!
```

**Negative:**
```
This is terrible, awful, and completely unacceptable.
```

**Mixed:**
```
I'm excited but also worried about what might happen.
```

**Neutral:**
```
The weather is cool. Today is Tuesday. The sky is blue.
```

### Task 3: Export Results

Copy from history cards and paste into:
- Text document
- Spreadsheet
- Notes app
- Email

---

## 📊 Advanced Features

### Confidence Bars

Each emotion shows a confidence bar:
- **Bar length** = Confidence percentage
- **Color** = Primary theme color
- **Percentage** = Exact confidence value

### Emoji Animations

Emojis bounce when results load for visual appeal

### Smooth Transitions

All sections fade in/out smoothly for professional feel

---

## 🌐 Backend API

If you want to call the API directly:

### Example 1: Using curl

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "I am so happy!"}'
```

### Example 2: Using JavaScript

```javascript
fetch('http://localhost:5000/api/analyze', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: 'I am so happy!' })
})
.then(r => r.json())
.then(data => console.log(data));
```

### Example 3: Using Python

```python
import requests

response = requests.post(
    'http://localhost:5000/api/analyze',
    json={'text': 'I am so happy!'}
)
print(response.json())
```

---

## 📈 Performance Notes

### First Run
- **Time**: 30-60 seconds for first analysis
- **Why**: Model is loading (~300MB)
- **Expected**: `[INFO] Loading emotion classification model...`

### Subsequent Runs
- **Time**: 400-800ms per analysis
- **Speed**: Model is cached in memory
- **Reliability**: Very consistent

### Factors Affecting Speed
- ✅ Good: Text analysis only
- ✅ Good: Modern CPU/GPU
- ❌ Slow: Very long texts (>512 chars)
- ❌ Slow: Low RAM (<4GB)
- ❌ Slow: Multiple concurrent requests

---

## 🔐 Privacy & Data

- ✅ All data stays local
- ✅ No cloud uploads
- ✅ No tracking
- ✅ No analytics
- ✅ User can clear history anytime

---

## 📚 File Structure

```
emotion-classifier/
├── app.py              ← Backend (Python/Flask)
├── index.html          ← Frontend structure
├── styles.css          ← Dark theme styling
├── app.js              ← JavaScript logic
├── requirements.txt    ← Python packages
├── emotion_history.db  ← Database (created on first run)
├── README.md           ← Full documentation
├── DATABASE.md         ← Database details
└── QUICKSTART.md       ← This file
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Flask backend running on localhost:5000
- [ ] Frontend served on localhost:8000
- [ ] Browser can access http://localhost:8000
- [ ] Can analyze text without errors
- [ ] Results display with emotions and confidence
- [ ] History saves and displays
- [ ] Can clear history successfully

---

## 🎯 Next Steps

1. ✅ Complete the 5-minute setup
2. ✅ Try the test sentences
3. ✅ Explore all sections (Home, Detect, History, About)
4. ✅ Try your own text samples
5. ✅ Share with friends!

---

## 💡 Pro Tips

- **Longer texts** get more accurate results
- **Multiple emotions** appear in order of confidence
- **History syncs** automatically as you analyze
- **Mobile friendly** - works on phones too!
- **Fast** - cached model makes it very responsive

---

## 🆘 Need Help?

1. Check the **Troubleshooting** section above
2. Review **README.md** for detailed docs
3. Check **DATABASE.md** for data questions
4. View browser console: `F12 → Console`
5. View Flask logs in terminal

---

## 🎉 You're All Set!

Enjoy using the Emotion Classifier!

For questions, check the full documentation:
- `README.md` - Complete guide
- `DATABASE.md` - Data structure details
- `app.py` - Backend code comments
- `app.js` - Frontend code comments

Happy emotion detecting! 🚀
