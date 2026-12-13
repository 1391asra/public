from flask import Flask, render_template_string
import json
import os

app = Flask("Game")

STEPS = [
    {"title": "۱. سلول پایه", "desc": "برای ساخت لایه درم کدوم سلول مناسبه؟", "options": [{"name": "فیبروبلاست", "correct": True, "why": "کلاژن می‌سازه."}, {"name": "نورون", "correct": False, "why": "سلول عصبیه."}, {"name": "گلبول قرمز", "correct": False, "why": "توی خونه!"}]},
    {"title": "۲. داربست", "desc": "سلول‌ها روی چی رشد کنن؟", "options": [{"name": "کلاژن طبیعی", "correct": True, "why": "بستر طبیعیه."}, {"name": "پلاستیک", "correct": False, "why": "سمیه."}, {"name": "شیشه", "correct": False, "why": "سخته."}]},
    {"title": "۳. محیط کشت", "desc": "محیط رشد سلول‌ها چیه؟", "options": [{"name": "سرم و مواد مغذی", "correct": True, "why": "غذای سلول‌هاست."}, {"name": "آب خالی", "correct": False, "why": "سلول می‌میره."}, {"name": "الکل", "correct": False, "why": "سلول رو می‌کشه."}]},
    {"title": "۴. لایه‌ها", "desc": "ترتیب درست لایه‌ها؟", "options": [{"name": "اپیدرم ← درم ← هیپودرم", "correct": True, "why": "درسته!"}, {"name": "درم ← اپیدرم ← هیپودرم", "correct": False, "why": "اشتباهه."}, {"name": "هیپودرم ← اپیدرم ← درم", "correct": False, "why": "اشتباهه."}]},
    {"title": "۵. خون‌رسانی", "desc": "پوست چطور غذا بگیره؟", "options": [{"name": "رگ‌زایی", "correct": True, "why": "رگ‌های جدید!"}, {"name": "بدون خون", "correct": False, "why": "می‌میره."}, {"name": "آب از بیرون", "correct": False, "why": "نیاز به خونه."}]}
]

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ساخت پوست مصنوعی</title>
<style>
  body { font-family: Tahoma; background: #1a1a2e; color: white; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; padding: 20px; }
  .box { background: #16213e; padding: 30px; border-radius: 15px; width: 100%; max-width: 400px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
  h2 { color: #e94560; }
  .btn { display: block; width: 100%; padding: 15px; margin: 10px 0; background: #0f3460; color: white; border: 2px solid #e94560; border-radius: 8px; cursor: pointer; font-size: 16px; transition: 0.3s; font-family: inherit; }
  .btn:hover:not(:disabled) { background: #e94560; }
  .msg { margin-top: 15px; font-weight: bold; min-height: 20px; }
</style>
</head>
<body>
<div class="box">
  <h2 id="title"></h2>
  <p id="desc" style="color:#ccc; line-height:1.6;"></p>
  <div id="opts"></div>
  <div id="msg" class="msg"></div>
</div>
<script>
  const steps = {{ steps_json | safe }};
  let c = 0;
  function load() {
    if(c >= steps.length) {
      document.getElementById("title").innerText = "🎉 تبریک! پوست ساخته شد.";
      document.getElementById("desc").innerText = "تو یه دانشمند موفق هستی!";
      document.getElementById("opts").innerHTML = "";
      return;
    }
    let s = steps[c];
    document.getElementById("title").innerText = s.title;
    document.getElementById("desc").innerText = s.desc;
    document.getElementById("msg").innerText = "";
    let html = "";
    s.options.forEach(function(opt) {
      html += '<button class="btn" onclick="check(this, ' + opt.correct + ', \'' + opt.why + '\')">' + opt.name + '</button>';
    });
    document.getElementById("opts").innerHTML = html;
  }
  function check(btn, isCorrect, why) {
    let all = document.querySelectorAll('.btn');
    all.forEach(function(b) { b.disabled = true; });
    if(isCorrect) {
      btn.style.background = "#4e9f3d";
      document.getElementById("msg").style.color = "#4e9f3d";
      document.getElementById("msg").innerText = "✅ " + why;
      c++;
      setTimeout(load, 1000);
    } else {
      btn.style.background = "#e94560";
      document.getElementById("msg").style.color = "#e94560";
      document.getElementById("msg").innerText = "❌ " + why;
      setTimeout(function() {
        all.forEach(function(b) { b.disabled = false; });
        btn.style.background = "#0f3460";
        document.getElementById("msg").innerText = "";
      }, 1500);
    }
  }
  window.onload = function() { load(); };
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, steps_json=json.dumps(STEPS, ensure_ascii=False))

if True:
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
