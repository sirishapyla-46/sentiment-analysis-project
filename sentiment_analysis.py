# ============================================================
#   SENTIMENT ANALYSIS - Mini Project
#   Author: Sirisha
#   Description: Analyzes text sentiment using VADER + TextBlob
# ============================================================

import sys
import os

# ── Install required libraries if missing ──────────────────
def install_requirements():
    import subprocess
    packages = ["vaderSentiment", "textblob", "colorama", "pandas", "matplotlib"]
    for pkg in packages:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    from textblob import TextBlob
    import colorama
    from colorama import Fore, Style, Back
    import pandas as pd
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
except ImportError:
    print("Installing required libraries... Please wait.")
    install_requirements()
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    from textblob import TextBlob
    import colorama
    from colorama import Fore, Style, Back
    import pandas as pd
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches

colorama.init(autoreset=True)

# ── Analyzer Setup ─────────────────────────────────────────
analyzer = SentimentIntensityAnalyzer()

# ── Helper Functions ───────────────────────────────────────

def print_banner():
    print(Fore.CYAN + Style.BRIGHT + """
╔══════════════════════════════════════════════════════════╗
║          🧠  SENTIMENT ANALYSIS MINI PROJECT             ║
║               Powered by VADER + TextBlob                ║
╚══════════════════════════════════════════════════════════╝
""")

def get_sentiment_label(compound_score):
    if compound_score >= 0.05:
        return "POSITIVE", Fore.GREEN + Style.BRIGHT, "😊"
    elif compound_score <= -0.05:
        return "NEGATIVE", Fore.RED + Style.BRIGHT, "😞"
    else:
        return "NEUTRAL", Fore.YELLOW + Style.BRIGHT, "😐"

def analyze_text(text):
    # VADER Analysis
    vader_scores = analyzer.polarity_scores(text)
    compound = vader_scores['compound']
    label, color, emoji = get_sentiment_label(compound)

    # TextBlob Analysis
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity        # -1 to 1
    subjectivity = blob.sentiment.subjectivity  # 0 to 1

    return {
        "text": text,
        "label": label,
        "color": color,
        "emoji": emoji,
        "compound": compound,
        "positive": vader_scores['pos'],
        "negative": vader_scores['neg'],
        "neutral": vader_scores['neu'],
        "polarity": polarity,
        "subjectivity": subjectivity
    }

def print_result(result):
    print("\n" + "─" * 58)
    print(f"  📝 Text     : {result['text']}")
    print(f"  {result['color']}Result    : {result['label']} {result['emoji']}")
    print(f"  Compound Score : {result['compound']:.4f}  (range: -1 to +1)")
    print(f"  🟢 Positive    : {result['positive']*100:.1f}%")
    print(f"  🔴 Negative    : {result['negative']*100:.1f}%")
    print(f"  🟡 Neutral     : {result['neutral']*100:.1f}%")
    print(f"  📊 Polarity    : {result['polarity']:.4f}  (TextBlob)")
    print(f"  🎭 Subjectivity: {result['subjectivity']:.4f}  (0=Objective, 1=Subjective)")
    print("─" * 58)

def analyze_single():
    print(Fore.CYAN + "\n── Single Text Analysis ──────────────────────────────────")
    text = input(Fore.WHITE + "  Enter your text: ").strip()
    if not text:
        print(Fore.RED + "  ⚠ No text entered!")
        return
    result = analyze_text(text)
    print_result(result)

def analyze_multiple():
    print(Fore.CYAN + "\n── Multiple Texts Analysis ───────────────────────────────")
    print(Fore.YELLOW + "  Enter texts one by one. Type 'DONE' when finished.\n")

    results = []
    count = 1
    while True:
        text = input(Fore.WHITE + f"  Text {count}: ").strip()
        if text.upper() == "DONE":
            break
        if text:
            result = analyze_text(text)
            print_result(result)
            results.append(result)
            count += 1

    if results:
        summary(results)
        show_chart(results)

def analyze_from_file():
    print(Fore.CYAN + "\n── Analyze from File ─────────────────────────────────────")
    filename = input(Fore.WHITE + "  Enter filename (e.g. reviews.txt): ").strip()
    if not os.path.exists(filename):
        print(Fore.RED + f"  ⚠ File '{filename}' not found!")
        return

    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    results = []
    for line in lines:
        result = analyze_text(line)
        print_result(result)
        results.append(result)

    if results:
        summary(results)
        show_chart(results)

def analyze_sample_reviews():
    print(Fore.CYAN + "\n── Sample Product Reviews ────────────────────────────────\n")
    sample_texts = [
        "This product is absolutely amazing! I love it so much.",
        "Terrible experience. Worst purchase I've ever made.",
        "It's okay. Nothing special, works as expected.",
        "Super fast delivery and the quality is outstanding!",
        "I hate this. It broke after one day. Very disappointed.",
        "Not bad, could be better but it gets the job done.",
        "Fantastic! Exceeded all my expectations. Highly recommend!",
        "Awful customer service. Never buying from here again.",
    ]

    results = []
    for text in sample_texts:
        result = analyze_text(text)
        print_result(result)
        results.append(result)

    summary(results)
    show_chart(results)

def summary(results):
    pos = sum(1 for r in results if r["label"] == "POSITIVE")
    neg = sum(1 for r in results if r["label"] == "NEGATIVE")
    neu = sum(1 for r in results if r["label"] == "NEUTRAL")
    total = len(results)

    print(Fore.CYAN + Style.BRIGHT + "\n╔══════════ SUMMARY ══════════╗")
    print(f"  Total Texts  : {total}")
    print(Fore.GREEN + f"  😊 Positive  : {pos} ({pos/total*100:.1f}%)")
    print(Fore.RED   + f"  😞 Negative  : {neg} ({neg/total*100:.1f}%)")
    print(Fore.YELLOW+ f"  😐 Neutral   : {neu} ({neu/total*100:.1f}%)")
    print(Fore.CYAN + Style.BRIGHT + "╚═════════════════════════════╝\n")

def show_chart(results):
    labels = [r["label"] for r in results]
    compounds = [r["compound"] for r in results]
    colors = ["green" if l == "POSITIVE" else "red" if l == "NEGATIVE" else "gold"
              for l in labels]

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.patch.set_facecolor("#1a1a2e")

    # ── Bar Chart ──
    ax1 = axes[0]
    ax1.set_facecolor("#16213e")
    x = range(len(results))
    bars = ax1.bar(x, compounds, color=colors, edgecolor="#0f3460", linewidth=1.5, width=0.6)
    ax1.axhline(0.05, color="green", linestyle="--", linewidth=0.8, alpha=0.6)
    ax1.axhline(-0.05, color="red", linestyle="--", linewidth=0.8, alpha=0.6)
    ax1.axhline(0, color="white", linewidth=0.5, alpha=0.3)
    ax1.set_title("Compound Sentiment Scores", color="white", fontsize=13, fontweight="bold", pad=12)
    ax1.set_xlabel("Text Index", color="#aaa", fontsize=10)
    ax1.set_ylabel("Compound Score", color="#aaa", fontsize=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"#{i+1}" for i in x], color="#ccc")
    ax1.tick_params(colors="#aaa")
    ax1.set_ylim(-1.1, 1.1)
    for spine in ax1.spines.values():
        spine.set_edgecolor("#0f3460")

    pos_patch = mpatches.Patch(color="green", label="Positive")
    neg_patch = mpatches.Patch(color="red", label="Negative")
    neu_patch = mpatches.Patch(color="gold", label="Neutral")
    ax1.legend(handles=[pos_patch, neg_patch, neu_patch],
               facecolor="#0f3460", labelcolor="white", fontsize=9)

    # ── Pie Chart ──
    ax2 = axes[1]
    ax2.set_facecolor("#16213e")
    pos_c = labels.count("POSITIVE")
    neg_c = labels.count("NEGATIVE")
    neu_c = labels.count("NEUTRAL")
    sizes, pie_labels, pie_colors = [], [], []
    for val, lbl, col in [(pos_c, "Positive", "#00c853"), (neg_c, "Negative", "#d50000"), (neu_c, "Neutral", "#ffd600")]:
        if val > 0:
            sizes.append(val); pie_labels.append(lbl); pie_colors.append(col)

    wedges, texts, autotexts = ax2.pie(
        sizes, labels=pie_labels, colors=pie_colors,
        autopct="%1.1f%%", startangle=140,
        textprops={"color": "white", "fontsize": 11},
        wedgeprops={"edgecolor": "#1a1a2e", "linewidth": 2}
    )
    for at in autotexts:
        at.set_fontsize(10)
        at.set_color("white")
    ax2.set_title("Sentiment Distribution", color="white", fontsize=13, fontweight="bold", pad=12)

    plt.suptitle("🧠 Sentiment Analysis Results", color="white",
                 fontsize=15, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig("sentiment_results.png", dpi=150, bbox_inches="tight",
                facecolor="#1a1a2e")
    print(Fore.GREEN + "  ✅ Chart saved as 'sentiment_results.png'")
    plt.show()

# ── Main Menu ──────────────────────────────────────────────

def main():
    print_banner()
    while True:
        print(Fore.CYAN + "\n  Choose an option:")
        print(Fore.WHITE + "  [1] Analyze a single text")
        print(Fore.WHITE + "  [2] Analyze multiple texts")
        print(Fore.WHITE + "  [3] Analyze from a .txt file")
        print(Fore.WHITE + "  [4] Run sample product reviews demo")
        print(Fore.RED   + "  [5] Exit\n")

        choice = input(Fore.YELLOW + "  ➤ Enter choice (1-5): ").strip()

        if choice == "1":
            analyze_single()
        elif choice == "2":
            analyze_multiple()
        elif choice == "3":
            analyze_from_file()
        elif choice == "4":
            analyze_sample_reviews()
        elif choice == "5":
            print(Fore.CYAN + "\n  👋 Goodbye! Thanks for using Sentiment Analyzer.\n")
            break
        else:
            print(Fore.RED + "  ⚠ Invalid choice. Enter 1 to 5.")

if __name__ == "__main__":
    main()
