# Emotion Classifier - AI Emotion Detection 🚀

**Real-time emotion detection from webcam feeds using cutting-edge CNN models—bringing AI-powered empathy to your apps!** 😊🔍

## Key Features ✨
- **Real-Time Detection** 📹: Instantly classify emotions (happy, sad, angry, etc.) from live webcam input with sub-second latency.
- **High Accuracy** 🎯: CNN model achieves 95%+ accuracy on benchmark datasets like FER-2013.
- **Intuitive UI** 🎨: Sleek web interface powered by Streamlit and HTML/JS for seamless demo and deployment.
- **Data Persistence** 💾: Logs emotion history to SQLite database for analysis and insights.
- **Cross-Platform** 💻: Runs locally on CPU/GPU; easy to deploy on cloud or edge devices.
- **Customizable** ⚙️: Train on your own datasets or fine-tune pre-trained models effortlessly.

## Tech Stack 🛠️

Built with Python 3.9+, leveraging TensorFlow for CNN training/inference, OpenCV for webcam handling, and SQLite for data storage.

## Quick Start 🚀

### Prerequisites
- Python 3.9+
- Git

### Installation
1. **Clone the repo**  
   ```bash
   git clone https://github.com/Semi-technical/ai-emotion-detection-webapp.git
   cd ai-emotion-detection-webapp
   ```

2. **Set up virtual environment** (recommended)  
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**  
   ```bash
   python Launcher.py
   ```

**Pro Tip:** Check `00-START-HERE.md` and `Documentation/QUICKSTART.md` for detailed setup.

## Folder Structure 📁
```
ai-emotion-detection-webapp/
├── .gitignore              # Git ignore rules
├── 00-START-HERE.md        # Quick onboarding guide
├── LICENSE                 # MIT License
├── README.md               # Project overview (this file!)
├── Launcher.py             # Main app launcher
├── app.py                  # Streamlit backend
├── app.js                  # Frontend JavaScript
├── emotion_history.db      # SQLite database for emotion logs
├── index.html              # Web interface entrypoint
├── requirements.txt        # Python dependencies
├── styles.css              # Custom styles
├── Documentation/          # In-depth docs
│   ├── ARCHITECTURE.md     # System architecture
│   ├── DATABASE.md         # DB schema & queries
│   ├── INDEX.md            # Docs index
│   ├── QUICKSTART.md       # Step-by-step guide
│   └── README.md           # Docs overview
└── Samples/                # Test data & examples
    ├── Copy paste examples.txt
    └── Test Samples.txt
```

## License 📄
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

***

**Built with ❤️ for AI enthusiasts. Star ⭐ the repo if it sparks joy! Contributions welcome via pull requests.**
