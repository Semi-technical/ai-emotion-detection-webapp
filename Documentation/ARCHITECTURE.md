# Emotion Classifier - Architecture & Data Flow

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER BROWSER                             │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                  Frontend (HTML/CSS/JS)                   │  │
│  │  • index.html - UI structure & components                │  │
│  │  • styles.css - Dark theme dashboard styling             │  │
│  │  • app.js - Application logic & event handlers           │  │
│  └───────────────────────────────────────────────────────────┘  │
│                            ↓↑                                    │
│                    HTTP REST API Calls                           │
│                     (JSON payloads)                              │
└─────────────────────────────────────────────────────────────────┘
                              ↓↑
                    CORS Headers Enabled
                              ↓↑
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND SERVER                              │
│                    (Python + Flask)                              │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              app.py (Flask Application)                   │  │
│  │                                                           │  │
│  │  Routes:                                                 │  │
│  │  • POST /api/analyze      - Analyze emotion             │  │
│  │  • GET  /api/history      - Get history                 │  │
│  │  • POST /api/clear-history - Clear history              │  │
│  │  • GET  /health           - Health check                │  │
│  └───────────────────────────────────────────────────────────┘  │
│                            ↓↑                                    │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │          ML Model (HuggingFace Transformers)             │  │
│  │  Model: j-hartmann/emotion-english-distilroberta-base   │  │
│  │  • Loaded in memory on app startup                      │  │
│  │  • Analyzes text for 7 emotion types                    │  │
│  │  • Returns confidence scores for each emotion           │  │
│  │  • ~300MB model size, 1.5GB RAM usage                   │  │
│  └───────────────────────────────────────────────────────────┘  │
│                            ↓↑                                    │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │            SQLite Database                                │  │
│  │           emotion_history.db                             │  │
│  │  Table: history                                          │  │
│  │  • Stores all emotion analyses                          │  │
│  │  • JSON arrays for emotions & emojis                    │  │
│  │  • Timestamps for each entry                            │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

### 1. User Analyzes Text

```
┌──────────────────────────┐
│   User Input in Browser  │
│  "I am so happy today!"  │
└────────────┬─────────────┘
             ↓
┌──────────────────────────┐
│  Frontend Validation     │
│  • Check length > 3      │
│  • Check not empty       │
│  • Check ≤ 512 chars     │
└────────────┬─────────────┘
             ↓
┌──────────────────────────┐
│  Show Loading State      │
│  • Spinner animation     │
│  • Disable button        │
│  • Clear errors          │
└────────────┬─────────────┘
             ↓
       ╔═════════════╗
       ║   Network   ║
       ║   Request   ║
       ║  POST JSON  ║
       ╚═════════════╝
             ↓
┌──────────────────────────────────┐
│   Backend Processing             │
│   app.py:/api/analyze endpoint   │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Load Model (if not loaded)     │
│   DistilRoBERTa base model       │
│   ~30-60 seconds first time      │
│   ~400-800ms subsequent times    │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Analyze Text                   │
│   Input: "I am so happy today!"  │
│   Output: {                      │
│     "emotions": [                │
│       {                          │
│         "emotion": "joy",        │
│         "confidence": 94.5,      │
│         "emoji": "😊"            │
│       },                         │
│       {                          │
│         "emotion": "surprise",   │
│         "confidence": 5.0,       │
│         "emoji": "😲"            │
│       }                          │
│     ]                            │
│   }                              │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Save to Database               │
│   INSERT INTO history (          │
│     sentence,                    │
│     emotions,                    │
│     emojis,                      │
│     created_at                   │
│   )                              │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Return JSON Response           │
│   {                              │
│     "success": true,             │
│     "emotions": [...]            │
│   }                              │
└────────────┬─────────────────────┘
             ↓
       ╔═════════════╗
       ║   Network   ║
       ║   Response  ║
       ║  Return JSON║
       ╚═════════════╝
             ↓
┌──────────────────────────────────┐
│   Frontend Display Results       │
│   • Hide loading state           │
│   • Show emotion badges          │
│   • Animate emojis               │
│   • Display confidence bars      │
│   • Show result text             │
└──────────────────────────────────┘
```

### 2. User Views History

```
┌──────────────────────────┐
│  Click History Section   │
└────────────┬─────────────┘
             ↓
┌──────────────────────────┐
│  Frontend: loadHistory() │
│  Show loading spinner    │
└────────────┬─────────────┘
             ↓
       ╔═════════════╗
       ║   Network   ║
       ║   Request   ║
       ║    GET      ║
       ╚═════════════╝
             ↓
┌──────────────────────────────────┐
│   Backend: /api/history          │
│   SELECT * FROM history          │
│   ORDER BY created_at DESC       │
│   LIMIT 50                       │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Parse Database Results         │
│   Convert JSON strings to arrays │
│   Format timestamps              │
└────────────┬─────────────────────┘
             ↓
┌──────────────────────────────────┐
│   Return History Array           │
│   [{                             │
│     "id": 1,                     │
│     "sentence": "...",           │
│     "emotions": [...],           │
│     "emojis": [...],             │
│     "created_at": "..."          │
│   }, ...]                        │
└────────────┬─────────────────────┘
             ↓
       ╔═════════════╗
       ║   Network   ║
       ║   Response  ║
       ╚═════════════╝
             ↓
┌──────────────────────────────────┐
│   Frontend Display               │
│   • Hide loading spinner         │
│   • Create history cards         │
│   • Animate card appearance      │
│   • Show empty state if no data  │
└──────────────────────────────────┘
```

---

## 🔄 Application State Flow

```
┌─────────────────────────────────────────────────────┐
│              APPLICATION STATE                      │
│  state = {                                          │
│    currentSection: 'home',    // Active section     │
│    lastAnalysisResult: {...}, // Last analysis     │
│    history: [...]             // In-memory cache   │
│  }                                                  │
└─────────────────────────────────────────────────────┘
                         ↓↑
        ┌────────────────┴────────────────┐
        ↓                                  ↓
    Navigation             Analysis & History
    Events                 Events
    
┌──────────────────┐    ┌───────────────────────────┐
│  Section Change  │    │  Analyze Text             │
│  updateState()   │    │  displayResults()         │
│  updateUI()      │    │  saveToHistory()          │
│  loadHistory()   │    │  updateConfidenceBars()   │
└──────────────────┘    └───────────────────────────┘
        ↓                                  ↓
┌──────────────────────────────────────────────────────┐
│          DOM Updates & Animations                    │
│  • Show/hide sections                               │
│  • Update button active states                      │
│  • Display analysis results                         │
│  • Animate cards and emojis                         │
└──────────────────────────────────────────────────────┘
```

---

## 🗂️ Component Architecture

### Frontend Components

```
index.html
├── Sidebar
│   ├── Logo Header
│   │   ├── Logo Icon 🧠
│   │   └── Logo Text "Emotion AI"
│   ├── Navigation Menu
│   │   ├── Home Button
│   │   ├── Detect Emotion Button
│   │   ├── History Button
│   │   └── About Button
│   └── Footer
│       └── Version Number
│
└── Main Content
    ├── Home Section
    │   ├── Hero Section
    │   ├── Features Grid (3 cards)
    │   ├── Example Section
    │   └── CTA Button
    │
    ├── Detect Emotion Section
    │   ├── Page Header
    │   ├── Input Form
    │   │   ├── Textarea
    │   │   └── Character Counter
    │   ├── Action Buttons
    │   │   ├── Analyze Button
    │   │   └── Clear Button
    │   ├── Loading Indicator
    │   ├── Error Message
    │   └── Results Container
    │       ├── Input Text Display
    │       ├── Emotion Badges Grid
    │       └── Confidence Bars
    │
    ├── History Section
    │   ├── Page Header
    │   ├── Clear History Button
    │   ├── Loading State
    │   ├── Empty State
    │   └── History Cards Grid
    │
    └── About Section
        ├── Page Header
        ├── About Cards
        ├── Tech Stack Grid
        └── Emotions List
```

### Backend Components

```
Flask Application
├── Configuration
│   ├── API Base URL
│   ├── Database Path
│   └── Model Name
│
├── Database Layer
│   ├── init_db() - Create table
│   ├── Database Connection Management
│   └── Error Handling
│
├── ML Model Layer
│   ├── Model Loading
│   ├── Text Analysis
│   ├── Emotion Mapping
│   └── Confidence Scoring
│
└── API Endpoints
    ├── POST /api/analyze
    │   ├── Input validation
    │   ├── Model inference
    │   ├── Database insertion
    │   └── Response formatting
    │
    ├── GET /api/history
    │   ├── Database query
    │   ├── Result parsing
    │   └── JSON formatting
    │
    ├── POST /api/clear-history
    │   ├── Database truncation
    │   └── Confirmation response
    │
    └── GET /health
        └── Status check
```

---

## 🔌 API Specification

### Endpoint 1: Analyze Emotion

**Method**: POST
**URL**: `/api/analyze`
**Content-Type**: application/json

**Request**:
```json
{
    "text": "I am so happy today!"
}
```

**Response** (Success):
```json
{
    "success": true,
    "emotions": [
        {
            "emotion": "joy",
            "confidence": 94.5,
            "emoji": "😊"
        },
        {
            "emotion": "surprise",
            "confidence": 4.2,
            "emoji": "😲"
        }
    ]
}
```

**Response** (Error):
```json
{
    "success": false,
    "error": "Please enter some text"
}
```

**Status Codes**:
- `200` - Success
- `400` - Bad request (validation error)
- `500` - Server error

---

### Endpoint 2: Get History

**Method**: GET
**URL**: `/api/history`
**Parameters**: None

**Response** (Success):
```json
{
    "success": true,
    "history": [
        {
            "id": 1,
            "sentence": "I am so happy today!",
            "emotions": ["joy", "surprise"],
            "emojis": ["😊", "😲"],
            "created_at": "2025-02-10 14:30:45"
        },
        {
            "id": 2,
            "sentence": "This is terrible.",
            "emotions": ["anger", "disgust"],
            "emojis": ["😠", "🤢"],
            "created_at": "2025-02-10 14:25:30"
        }
    ]
}
```

**Status Codes**:
- `200` - Success
- `500` - Server error

---

### Endpoint 3: Clear History

**Method**: POST
**URL**: `/api/clear-history`

**Response**:
```json
{
    "success": true,
    "message": "History cleared successfully"
}
```

**Status Codes**:
- `200` - Success
- `500` - Server error

---

## 📁 Database Schema

```
emotion_history.db (SQLite)
│
└── Table: history
    ├── id (INTEGER PRIMARY KEY)
    │   └── Auto-incrementing unique ID
    │
    ├── sentence (TEXT NOT NULL)
    │   └── Original input text
    │
    ├── emotions (TEXT NOT NULL)
    │   └── JSON array: ["joy", "surprise"]
    │
    ├── emojis (TEXT NOT NULL)
    │   └── JSON array: ["😊", "😲"]
    │
    └── created_at (TIMESTAMP)
        └── Record creation timestamp
```

---

## 🔐 Security Layers

```
┌─────────────────────────────────────┐
│     Frontend Input Validation       │
│  • Check text length (3-512 chars)  │
│  • Prevent empty submissions        │
│  • Client-side validation           │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│     CORS Headers                    │
│  • Origin validation                │
│  • Method validation                │
│  • Header validation                │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│     Backend Input Validation        │
│  • Check JSON structure             │
│  • Verify text field exists         │
│  • Validate text content            │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│     Database Safety                 │
│  • Parameterized queries            │
│  • SQL injection prevention         │
│  • Type validation                  │
└─────────────────────────────────────┘
```

---

## 🎬 User Interaction Flow

### Typical User Journey

```
1. Page Load
   └─→ Initialize state
   └─→ Setup event listeners
   └─→ Load history from backend

2. View Home
   └─→ See features overview
   └─→ Read example analysis

3. Navigate to Detect
   └─→ Click "Detect Emotion"
   └─→ See empty analysis form

4. Enter Text & Analyze
   └─→ Type text in textarea
   └─→ Click "Analyze Emotion"
   └─→ Wait for results
   └─→ See emotion badges with emojis
   └─→ See confidence bars

5. View History
   └─→ Click "History"
   └─→ See previous analyses as cards

6. Clear History (Optional)
   └─→ Click "Clear All History"
   └─→ Confirm deletion
   └─→ History cleared

7. View About
   └─→ Click "About"
   └─→ See project info & tech stack
```

---

## ⚡ Performance Characteristics

### Model Performance
```
First Run (Model Loading):
└─→ 30-60 seconds
  • Download model: 300MB
  • Load to memory: 1.5GB RAM
  • Initialize transformers

Subsequent Runs (Cached Model):
└─→ 400-800ms per request
  • 100ms: HTTP overhead
  • 200-400ms: Model inference
  • 100ms: Database write
  • 100ms: HTTP response

Database Performance:
└─→ INSERT: <10ms
└─→ SELECT: <50ms (up to 1000 records)
└─→ DELETE: <10ms
```

### Frontend Performance
```
Initial Load:
└─→ HTML: 50KB
└─→ CSS: 70KB
└─→ JavaScript: 30KB
└─→ Total: 150KB
└─→ Load time: <1 second

Animation Performance:
└─→ CSS animations: 60fps
└─→ Smooth transitions
└─→ GPU accelerated
└─→ No janky scrolling
```

---

## 🚀 Scalability Path

```
Current (SQLite):
├─→ Single database file
├─→ Local disk storage
├─→ ~100k records max
└─→ Single server

Scale Up (PostgreSQL):
├─→ Network database
├─→ Multiple servers
├─→ Millions of records
└─→ Backup & replication

Scale Out (Microservices):
├─→ API Gateway
├─→ Model Service (GPU)
├─→ Database Service
├─→ Cache Layer (Redis)
└─→ Load Balancer
```

---

## 📝 Summary

This architecture provides:

✅ **Clean Separation** - Frontend, backend, database
✅ **RESTful API** - Standard HTTP methods
✅ **Responsive UI** - Smooth animations
✅ **Efficient ML** - Cached model inference
✅ **Data Persistence** - SQLite database
✅ **Error Handling** - Graceful failures
✅ **Security** - Input validation, CORS
✅ **Scalability** - Path to production deployment

The modular design allows each component to be improved independently without affecting others.
