from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)


EMOJI_MAP = {
    # Basic emotions
    "happy": "😊",
    "sad": "😢",
    "love": "❤️",
    "heart": "❤️",
    "laugh": "😂",
    "angry": "😠",
    "ok": "👌",
    "thanks": "🙏",
    "thank": "🙏",
    "yes": "✔️",
    "no": "❌",
    "cry": "😭",
    "wow": "😮",
    "cool": "😎",
    "excited": "🤩",
    "surprised": "😲",
    "confused": "😕",
    "bored": "🥱",
    "shy": "☺️",
    "blush": "☺️",

    # Celebrations
    "birthday": "🎂",
    "party": "🎉",
    "celebrate": "🥳",
    "congrats": "🎉",
    "congratulations": "🎉",
    "gift": "🎁",
    "flower": "🌸",

    # Daily Life
    "food": "🍔",
    "coffee": "☕",
    "tea": "🍵",
    "school": "🏫",
    "study": "📚",
    "book": "📘",
    "sun": "☀️",
    "moon": "🌙",
    "star": "⭐",
    "home": "🏠",
    "work": "💼",
    "sleep": "😴",
    "phone": "📱",

    # Travel
    "car": "🚗",
    "bike": "🏍️",
    "bus": "🚌",
    "train": "🚆",
    "flight": "✈️",
    "travel": "🌍",

    # Activities
    "run": "🏃",
    "walk": "🚶",
    "music": "🎵",
    "song": "🎵",
    "dance": "💃",
    "game": "🎮",
    "win": "🏆",
    "sports": "⚽",
    "cricket": "🏏",
    "football": "⚽",

    # Money & Work
    "money": "💰",
    "rich": "🤑",
    "job": "👔",
    "idea": "💡",
    "fire": "🔥",

    # Tech & Coding
    "computer": "💻",
    "laptop": "💻",
    "coding": "👨‍💻",
    "code": "👨‍💻",
    "developer": "👩‍💻",
    "robot": "🤖",
    "ai": "🤖",

    # Animals
    "cat": "🐱",
    "dog": "🐶",
    "lion": "🦁",
    "tiger": "🐯",
    "monkey": "🐒",
}


# Helper: keep punctuation but match words ignoring case
word_pattern = re.compile(r"\w+|[^\w\s]", re.UNICODE)

def translate_text(text):
    tokens = word_pattern.findall(text)
    translated_tokens = []
    for tok in tokens:
        lower = tok.lower()
        # if token is a word (letters/digits), try mapping
        if re.match(r"^\w+$", tok):
            if lower in EMOJI_MAP:
                translated_tokens.append(EMOJI_MAP[lower])
            else:
                translated_tokens.append(tok)
        else:
            # punctuation or spaces
            translated_tokens.append(tok)
    # Join tokens with no extra spaces — but ensure proper spacing:
    # tokens include punctuation separately; rebuild carefully
    result = ""
    prev_was_word = False
    for t in translated_tokens:
        if re.match(r"^\w|^\W$", t):  # simplest: if single punctuation or word
            if result and re.match(r"^\w", t):
                # add space before words if previous char not space and not punctuation
                if not result[-1].isspace() and not re.match(r"[^\w\s]", result[-1]):
                    result += " "
            result += t
        else:
            result += t
    # Simpler: replace multiple spaces
    result = re.sub(r"\s+", " ", result).strip()
    return result

@app.route("/", methods=["GET", "POST"])
def index():
    translated = ""
    original = ""
    if request.method == "POST":
        original = request.form.get("text", "")
        translated = translate_text(original)
    return render_template("index.html", original=original, translated=translated)

# API endpoint (optional) for AJAX usage
@app.route("/api/translate", methods=["POST"])
def api_translate():
    data = request.get_json() or {}
    text = data.get("text", "")
    return jsonify({"translated": translate_text(text)})

if __name__ == "__main__":
    app.run(debug=True)
