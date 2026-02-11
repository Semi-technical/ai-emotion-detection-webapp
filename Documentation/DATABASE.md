# Emotion Classifier - Database Schema

## Overview

The application uses SQLite as the database for storing analysis history. The database is automatically created on first run.

---

## Database Configuration

```python
# File: emotion_history.db
# Type: SQLite 3
# Location: Same directory as app.py
# Auto-created: Yes (on first app.py run)
```

---

## Database Schema

### Table: `history`

Stores all emotion analysis results.

```sql
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sentence TEXT NOT NULL,
    emotions TEXT NOT NULL,
    emojis TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

#### Column Definitions

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique record identifier |
| `sentence` | TEXT | NOT NULL | Original input text |
| `emotions` | TEXT | NOT NULL | JSON array of emotion names |
| `emojis` | TEXT | NOT NULL | JSON array of emoji characters |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation time |

---

## Data Examples

### Example 1: Simple Joy Detection

```json
{
    "id": 1,
    "sentence": "I am so happy today!",
    "emotions": ["joy"],
    "emojis": ["😊"],
    "created_at": "2025-02-10 14:30:45"
}
```

### Example 2: Multiple Emotions

```json
{
    "id": 2,
    "sentence": "I love this but I'm also scared of the future",
    "emotions": ["joy", "fear", "sadness"],
    "emojis": ["😊", "😨", "😢"],
    "created_at": "2025-02-10 14:35:12"
}
```

### Example 3: Complex Emotion Mix

```json
{
    "id": 3,
    "sentence": "That's absolutely disgusting and I'm furious about it!",
    "emotions": ["disgust", "anger", "surprise"],
    "emojis": ["🤢", "😠", "😲"],
    "created_at": "2025-02-10 14:40:22"
}
```

---

## Data Format Details

### JSON Arrays

Emotions and emojis are stored as JSON strings for flexibility:

```python
# Python example:
import json

emotions_list = ["joy", "surprise"]
emojis_list = ["😊", "😲"]

# Store in database:
emotions_json = json.dumps(emotions_list)  # '["joy", "surprise"]'
emojis_json = json.dumps(emojis_list)      # '["😊", "😲"]'

# Retrieve from database:
emotions = json.loads(emotions_json)  # ["joy", "surprise"]
emojis = json.loads(emojis_json)      # ["😊", "😲"]
```

### Timestamp Format

- **Format**: `YYYY-MM-DD HH:MM:SS`
- **Timezone**: UTC (as stored in SQLite)
- **Example**: `2025-02-10 14:30:45`

---

## Supported Emotions

The model supports 7 emotions:

| Emotion | Emoji | Code |
|---------|-------|------|
| Joy | 😊 | `joy` |
| Sadness | 😢 | `sadness` |
| Anger | 😠 | `anger` |
| Fear | 😨 | `fear` |
| Surprise | 😲 | `surprise` |
| Disgust | 🤢 | `disgust` |
| Neutral | 😐 | `neutral` |

---

## Database Operations

### 1. Create History Entry

**Backend (Python):**
```python
import sqlite3
import json
from datetime import datetime

def save_to_history(sentence, emotions_list, emojis_list):
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    
    emotions_json = json.dumps(emotions_list)
    emojis_json = json.dumps(emojis_list)
    
    c.execute('''
        INSERT INTO history (sentence, emotions, emojis)
        VALUES (?, ?, ?)
    ''', (sentence, emotions_json, emojis_json))
    
    conn.commit()
    conn.close()

# Usage:
save_to_history(
    "I am so happy!",
    ["joy"],
    ["😊"]
)
```

### 2. Retrieve History

**Backend (Python):**
```python
def get_history(limit=50):
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    
    c.execute('''
        SELECT id, sentence, emotions, emojis, created_at 
        FROM history 
        ORDER BY created_at DESC 
        LIMIT ?
    ''', (limit,))
    
    rows = c.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            'id': row[0],
            'sentence': row[1],
            'emotions': json.loads(row[2]),
            'emojis': json.loads(row[3]),
            'created_at': row[4]
        })
    
    return history
```

### 3. Clear History

**Backend (Python):**
```python
def clear_history():
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    c.execute('DELETE FROM history')
    conn.commit()
    conn.close()
```

### 4. Get Statistics

**Backend (Python):**
```python
def get_statistics():
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    
    # Total entries
    c.execute('SELECT COUNT(*) FROM history')
    total = c.fetchone()[0]
    
    # Most common emotion
    c.execute('SELECT emotions FROM history')
    rows = c.fetchall()
    
    emotion_counts = {}
    for row in rows:
        emotions = json.loads(row[0])
        for emotion in emotions:
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
    
    conn.close()
    
    return {
        'total_analyses': total,
        'emotion_counts': emotion_counts,
        'most_common': max(emotion_counts, key=emotion_counts.get) if emotion_counts else None
    }
```

---

## CLI Database Access

### Using sqlite3 Command Line

```bash
# Open database
sqlite3 emotion_history.db

# View table structure
.schema history

# View all records
SELECT * FROM history;

# View with formatting
.mode column
.headers on
SELECT * FROM history LIMIT 10;

# Count records
SELECT COUNT(*) FROM history;

# View specific entry
SELECT * FROM history WHERE id = 1;

# Delete specific entry
DELETE FROM history WHERE id = 1;

# Clear all data
DELETE FROM history;

# Export to CSV
.mode csv
.output history.csv
SELECT * FROM history;
.quit

# Import from CSV
.mode csv
.import history.csv history
```

---

## Database Maintenance

### Backup Database

```bash
# Simple copy
cp emotion_history.db emotion_history_backup.db

# Or use sqlite3
sqlite3 emotion_history.db ".backup emotion_history_backup.db"
```

### Restore from Backup

```bash
cp emotion_history_backup.db emotion_history.db
```

### Vacuum (Optimize)

```bash
sqlite3 emotion_history.db "VACUUM;"
```

### Delete Old Records

```python
import sqlite3
from datetime import datetime, timedelta

def delete_old_records(days_old=30):
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    
    cutoff_date = datetime.now() - timedelta(days=days_old)
    
    c.execute('''
        DELETE FROM history 
        WHERE created_at < ?
    ''', (cutoff_date.isoformat(),))
    
    conn.commit()
    deleted = c.rowcount
    conn.close()
    
    return deleted
```

---

## Performance Considerations

### Indexing

For production with large datasets, add an index:

```sql
CREATE INDEX idx_history_created_at 
ON history(created_at);
```

### Pagination

For large history lists, use pagination:

```python
def get_history_page(page=1, per_page=20):
    conn = sqlite3.connect('emotion_history.db')
    c = conn.cursor()
    
    offset = (page - 1) * per_page
    
    c.execute('''
        SELECT id, sentence, emotions, emojis, created_at 
        FROM history 
        ORDER BY created_at DESC 
        LIMIT ? OFFSET ?
    ''', (per_page, offset))
    
    # ... rest of function
```

### Database Size

- **Average per record**: ~500 bytes
- **1000 records**: ~500 KB
- **10000 records**: ~5 MB
- **100000 records**: ~50 MB

---

## Migration to PostgreSQL (Production)

For production deployment, migrate to PostgreSQL:

```python
import psycopg2

# Create table
def init_db_postgres():
    conn = psycopg2.connect(
        host="localhost",
        database="emotion_classifier",
        user="postgres",
        password="password"
    )
    
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id SERIAL PRIMARY KEY,
            sentence TEXT NOT NULL,
            emotions JSONB NOT NULL,
            emojis JSONB NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
```

---

## Data Privacy

### Considerations

- Text data is stored locally in emotion_history.db
- No data is sent to external services
- Clear History button allows user-initiated deletion
- Database can be encrypted at rest

### GDPR Compliance

For compliance, implement:
- Data export functionality
- Data deletion functionality
- Consent management
- Retention policies

---

## Troubleshooting

### Issue: "Database is locked"

**Cause**: Multiple processes accessing database simultaneously

**Solution**:
```bash
# Restart the app
# Ensure only one Flask instance is running
# Delete and recreate: rm emotion_history.db
```

### Issue: "Table already exists"

**Expected behavior**: The app creates the table if it doesn't exist. Safe to ignore.

### Issue: "No such table: history"

**Cause**: Database file deleted or corrupted

**Solution**:
```bash
# Delete the database file
rm emotion_history.db

# Restart the app - it will recreate the database
python app.py
```

---

## Summary

- **Database Type**: SQLite 3
- **Tables**: 1 (history)
- **Auto-creation**: Yes
- **Backup**: Simple file copy
- **Scalability**: Suitable for up to 100k records
- **Migration**: Easy to PostgreSQL for production

This database design prioritizes simplicity while remaining flexible for production deployment.
