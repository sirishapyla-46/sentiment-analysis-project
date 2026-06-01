# 🧠 Sentiment Analysis Mini Project

Analyzes text sentiment (Positive / Negative / Neutral) using **VADER** and **TextBlob**.

---

## 📁 Project Structure

```
sentiment_analysis/
├── sentiment_analysis.py   ← Main program
├── reviews.txt             ← Sample input file
├── requirements.txt        ← Libraries needed
└── README.md               ← This file
```

---

## ⚙️ Setup in VS Code

### Step 1 — Install Libraries
Open the **VS Code Terminal** and run:
```bash
pip install -r requirements.txt
```

### Step 2 — Run the Program
```bash
python sentiment_analysis.py
```

---

## 🎯 Features

| Option | Description |
|--------|-------------|
| 1 | Analyze a single sentence |
| 2 | Analyze multiple texts one by one |
| 3 | Load and analyze from `reviews.txt` |
| 4 | Demo with sample product reviews |
| 5 | Exit |

---

## 📊 Output
- Sentiment label: **POSITIVE / NEGATIVE / NEUTRAL**
- Compound score, Positive %, Negative %, Neutral %
- TextBlob Polarity & Subjectivity score
- **Bar chart + Pie chart** saved as `sentiment_results.png`

---

## 🛠 Libraries Used

| Library | Purpose |
|---------|---------|
| `vaderSentiment` | Main sentiment scoring engine |
| `textblob` | Secondary polarity + subjectivity analysis |
| `colorama` | Colored terminal output |
| `matplotlib` | Chart generation |
| `pandas` | Data handling |

---

## 💡 How VADER Works
- **Compound score** ranges from **-1 (most negative)** to **+1 (most positive)**
- Score ≥ 0.05 → Positive
- Score ≤ -0.05 → Negative
- Between -0.05 and 0.05 → Neutral
## Project Output

![Sentiment Analysis Result](sentiment_results.png)