from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def index():
    try:
        # جلب نص سورة الكهف بالرسم العثماني المنسق والمدقق (quran-uthmani)
        response = requests.get("https://api.alquran.cloud/v1/surah/18/quran-uthmani")
        data = response.json()

        surah_name = "سُورَةُ الكَهْفِ"
        ayahs = data['data']['ayahs']
    except Exception as e:
        surah_name = "سورة الكهف"
        ayahs = [{"text": "برجاء التحقق من الاتصال بالإنترنت لتحميل الآيات الشريفة بالرسم العثماني.", "numberInSurah": 1}]

    return render_template('index.html', surah_name=surah_name, ayahs=ayahs)

if __name__ == '__main__':
    app.run(debug=True)