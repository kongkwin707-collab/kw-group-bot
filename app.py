
from flask import Flask, request, render_template_string

app = Flask(__name__)

news_list = []
replies = {
    "กฎ": "📋 กรุณาอ่านกฎของกลุ่มและเคารพสมาชิกทุกคน",
    "สวัสดี": "👋 สวัสดีครับ ยินดีต้อนรับเข้าสู่กลุ่ม!",
    "ข่าว": "📢 ติดตามข่าวสารล่าสุดได้จากประกาศของกลุ่ม",
    "ช่วย": "🤖 ต้องการความช่วยเหลือเรื่องอะไรครับ?"
}

HTML = """
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KW GROUP BOT</title>
<style>
body {
    background:#10101b; color:white;
    font-family:Arial,sans-serif;
    padding:25px; max-width:750px; margin:auto;
}
h1 {color:#a78bfa}
.card {
    background:#202035; padding:20px;
    border-radius:14px; margin:18px 0;
}
input, textarea {
    width:95%; padding:12px; margin:8px 0;
    border:0; border-radius:8px;
}
button {
    background:#8054e8; color:white;
    padding:11px 18px; border:0;
    border-radius:8px; cursor:pointer;
}
.item {
    background:#30304a; padding:12px;
    margin:10px 0; border-radius:8px;
}
</style>
</head>
<body>
<h1>🤖 KW GROUP BOT</h1>
<p>News & Auto Reply Dashboard</p>

<div class="card">
<h2>📢 News Manager</h2>
<form method="post" action="/news">
<textarea name="message" placeholder="เขียนข่าวสาร..." required></textarea>
<button>เพิ่มข่าวสาร</button>
</form>
{% for news in news_list %}
<div class="item">
{{ news }}
<button onclick="copyText(this)" data-text="{{ news|e }}">คัดลอก</button>
</div>
{% endfor %}
</div>

<div class="card">
<h2>🤖 Auto Reply</h2>
<form method="post" action="/reply">
<input name="keyword" placeholder="คำสำคัญ" required>
<textarea name="answer" placeholder="ข้อความตอบกลับ" required></textarea>
<button>เพิ่มคำตอบ</button>
</form>
{% for key, value in replies.items() %}
<div class="item">
<strong>{{ key }}</strong><br>
{{ value }}<br>
<button onclick="copyText(this)" data-text="{{ value|e }}">คัดลอกคำตอบ</button>
</div>
{% endfor %}
</div>

<div class="card">
<h2>💬 ทดลองตอบข้อความ</h2>
<form method="post" action="/test">
<input name="message" placeholder="พิมพ์ข้อความทดสอบ..." required>
<button>ทดลองตอบ</button>
</form>
{% if result %}
<p>🤖 {{ result }}</p>
<button onclick="copyText(this)" data-text="{{ result|e }}">คัดลอก</button>
{% endif %}
</div>

<script>
function copyText(button) {
    navigator.clipboard.writeText(button.dataset.text);
    button.textContent = "คัดลอกแล้ว!";
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML, news_list=news_list, replies=replies, result=""
    )

@app.route("/news", methods=["POST"])
def add_news():
    message = request.form.get("message", "").strip()
    if message:
        news_list.append(message[:1000])
    return home()

@app.route("/reply", methods=["POST"])
def add_reply():
    keyword = request.form.get("keyword", "").strip()
    answer = request.form.get("answer", "").strip()
    if keyword and answer:
        replies[keyword[:100]] = answer[:1000]
    return home()

@app.route("/test", methods=["POST"])
def test_reply():
    message = request.form.get("message", "").strip()
    result = "ยังไม่มีคำตอบสำหรับข้อความนี้ครับ"
    for keyword, answer in replies.items():
        if keyword in message:
            result = answer
            break
    return render_template_string(
        HTML, news_list=news_list, replies=replies, result=result
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
