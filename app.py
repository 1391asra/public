from flask import Flask, render_template_string
import json
import os

app = Flask(__name__)

STEPS = [
    {
        "id": 1,
        "title": "۱. انتخاب سلول پایه",
        "desc": "برای ساخت لایه درم (لایه میانی پوست) کدوم سلول رو انتخاب می‌کنی؟",
        "options": [
            {"name": "فیبروبلاست", "icon": "🟡", "correct": True,
             "why": "فیبروبلاست‌ها کلاژن می‌سازن که پایه لایه درمه!"},
            {"name": "نورون", "icon": "🧠", "correct": False,
             "why": "نورون سلول عصبیه، نه پوست."},
            {"name": "گلبول قرمز", "icon": "🔴", "correct": False,
             "why": "گلبول قرمز توی خونه، نه پوست!"},
        ],
    },
    {
        "id": 2,
        "title": "۲. انتخاب داربست (Scaffold)",
        "desc": "سلول‌ها روی چی رشد کنن؟",
        "options": [
            {"name": "کلاژن طبیعی", "icon": "🧵", "correct": True,
             "why": "کلاژن بستر طبیعی سلول‌های پوستیه."},
            {"name": "پلاستیک", "icon": "🪵", "correct": False,
             "why": "پلاستیک سمی‌یه و سلول روش رشد نمی‌کنه."},
            {"name": "شیشه", "icon": "🔷", "correct": False,
             "why": "شیشه سخت و غیرقابل نفوذه."},
        ],
    },
    {
        "id": 3,
        "title": "۳. محیط کشت",
        "desc": "سلول‌ها توی چه محیطی رشد کنن؟",
        "options": [
            {"name": "محیط کشت با سرم و مواد مغذی", "icon": "🥣", "correct": True,
             "why": "سلول‌ها به غذا و فاکتور رشد نیاز دارن."},
            {"name": "آب خالی", "icon": "💧", "correct": False,
             "why": "آب بدون مواد مغذی، سلول‌ها می‌میرن."},
            {"name": "الکل", "icon": "🍶", "correct": False,
             "why": "الکل سلول‌ها رو می‌کشه!"},
        ],
    },
    {
        "id": 4,
        "title": "۴. لایه‌چینی",
        "desc": "ترتیب درست لایه‌های پوست از بیرون به داخل چیه؟",
        "options": [
            {"name": "اپیدرم ← درم ← هیپودرم", "icon": "📚", "correct": True,
             "why": "درست! اپیدرم بیرونیه، درم وسط، هیپودرم زیر."},
            {"name": "درم ← اپیدرم ← هیپودرم", "icon": "🔀", "correct": False,
             "why": "اپیدرم باید بیرونی‌ترین لایه باشه."},
            {"name": "هیپودرم ← اپیدرم ← درم", "icon": "🌀", "correct": False,
             "why": "ترتیب اشتباهه."},
        ],
    },
    {
        "id": 5,
        "title": "۵. تامین خون‌رسانی",
        "desc": "پوست مصنوعی چطور غذا بگیره؟",
        "options": [
            {"name": "رگ‌زایی (Angiogenesis)", "icon": "🩸", "correct": True,
             "why": "رگ‌های جدید باید تشکیل بشن تا پوست زنده بمونه."},
            {"name": "بدون خون", "icon": "🚫", "correct": False,
             "why": "بدون خون، بافت می‌میره."},
            {"name": "آب‌رسانی از بیرون", "icon": "🚿", "correct": False,
             "why": "پوست زنده به خون نیاز داره، نه آب از بیرون."},
        ],
    },
]

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🧫 ساخت پوست مصنوعی</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: Tahoma, sans-serif;
    background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
    color: #fff;
  }
  .container {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 30px 35px;
    max-width: 600px;
    width: 100%;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
  }
  h1 {
    text-align: center; font-size: 24px;
    margin-bottom: 8px;
    background: linear-gradient(90deg, #ff9a9e, #fad0c4, #fbc2eb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    }
  .subtitle { text-align: center; color: #aaa; font-size: 13px; margin-bottom: 20px; }
  .steps-bar { display: flex; justify-content: space-between; margin-bottom: 25px; padding: 0 10px; }
  .step-dot {
    width: 32px; height: 32px; border-radius: 50%;
    background: rgba(255,255,255,0.1);
    display: flex; align-items: center; justify-content: center;
    font-size: 13px; font-weight: bold;
    border: 2px solid rgba(255,255,255,0.2);
    transition: all 0.3s;
  }
  .step-dot.active {
    background: linear-gradient(135deg, #ff9a9e, #fad0c4);
    color: #1a1a2e; border-color: #fff;
    transform: scale(1.15);
    box-shadow: 0 0 20px rgba(255,154,158,0.6);
  }
  .step-dot.done { background: #2ed573; border-color: #2ed573; }
  .step-title { font-size: 17px; font-weight: bold; margin-bottom: 8px; color: #ffd6e0; }
  .step-desc {
    font-size: 14px; color: #ccc; margin-bottom: 20px; line-height: 1.6;
    padding: 12px; background: rgba(0,0,0,0.25);
    border-radius: 10px; border-right: 3px solid #ff9a9e;
  }
  .options { display: flex; flex-direction: column; gap: 12px; }
  .option {
    display: flex; align-items: center; gap: 15px;
    padding: 15px 18px;
    background: rgba(255,255,255,0.08);
    border: 2px solid rgba(255,255,255,0.15);
    border-radius: 12px; cursor: pointer;
    transition: all 0.25s; font-size: 15px;
    color: #fff; text-align: right; font-family: inherit;
  }
  .option:hover:not(:disabled) {
    background: rgba(255,154,158,0.2);
    border-color: #ff9a9e;
    transform: translateX(-5px);
  }
  .option .icon { font-size: 26px; }
  .option:disabled { cursor: default; opacity: 0.7; }
  .option.correct { background: rgba(46,213,115,0.25); border-color: #2ed573; opacity: 1; }
  .option.wrong { background: rgba(255,71,87,0.25); border-color: #ff4757; opacity: 1; }
  .why-box {
    margin-top: 15px; padding: 12px; border-radius: 10px;
    font-size: 13px; line-height: 1.6; animation: fade 0.3s;
  }
  .why-box.ok { background: rgba(46,213,115,0.15); border-right: 3px solid #2ed573; color: #b8e994; }
  .why-box.no { background: rgba(255,71,87,0.15); border-right: 3px solid #ff4757; color: #ffb3b3; }
  @keyframes fade { from {opacity:0; transform: translateY(-5px);} to {opacity:1; transform: translateY(0);} }
  .next-btn {
    margin-top: 15px; padding: 12px 25px;
    background: linear-gradient(90deg, #ff9a9e, #fbc2eb);
    border: none; border-radius: 10px;
    color: #1a1a2e; font-weight: bold;
    font-size: 15px; cursor: pointer;
    font-family: inherit; width: 100%; display: none;
  }
  .next-btn:hover { opacity: 0.9; }
  .final { text-align: center; padding: 20px 0; }
  .final .skin-emoji { font-size: 80px; animation: bounce 1.5s infinite; }
  @keyframes bounce { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-15px); } }
  .final h2 { margin: 15px 0; color: #2ed573; }
  .final p { color: #ccc; font-size: 14px; line-height: 1.7; }
  .final .btn {
    display: inline-block; margin-top: 20px;
    padding: 12px 30px;
    background: linear-gradient(90deg, #ff9a9e, #fbc2eb);
    color: #1a1a2e; text-decoration: none;
    border-radius: 10px; font-weight: bold;
  }
</style>
</head>
<body>
<div class="container">
  <h1>🧫 ساخت پوست مصنوعی</h1>
  <p class="subtitle">دانشمند مهندسی بافت، مرحله‌به‌مرحله پوست بساز!</p>

  <div class="steps-bar" id="stepsBar">
    {% for step in steps %}
      <div class="step-dot {% if loop.index == 1 %}active{% endif %}">{{ loop.index }}</div>
    {% endfor %}
  </div>

  <div id="stepContent">
    <div class="step-title" id="stepTitle"></div>
    <div class="step-desc" id="stepDesc"></div>
    <div class="options" id="optionsBox"></div>
    <div id="whyBox"></div>
    <button class="next-btn" id="nextBtn">مرحله بعد ←</button>
  </div>
</div>

<script>
const STEPS = {{ steps_json | safe }};
  let current = 0;
  const stepTitle = document.getElementById("stepTitle");
  const stepDesc = document.getElementById("stepDesc");
  const optionsBox = document.getElementById("optionsBox");
  const whyBox = document.getElementById("whyBox");
  const nextBtn = document.getElementById("nextBtn");
  const stepsBar = document.getElementById("stepsBar");
  const stepContent = document.getElementById("stepContent");

  function renderStep() {
    const step = STEPS[current];
    stepTitle.textContent = step.title;
    stepDesc.textContent = step.desc;
    optionsBox.innerHTML = "";
    whyBox.innerHTML = "";
    nextBtn.style.display = "none";
    document.querySelectorAll(".step-dot").forEach((d, i) => {
      d.classList.toggle("active", i === current);
      d.classList.toggle("done", i < current);
    });
    step.options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.className = "option";
      btn.innerHTML = <span class="icon">${opt.icon}</span><span>${opt.name}</span>;
      btn.onclick = () => handleChoice(opt, btn);
      optionsBox.appendChild(btn);
    });
  }

  function handleChoice(opt, btn) {
    const allBtns = optionsBox.querySelectorAll(".option");
    allBtns.forEach(b => b.disabled = true);
    if (opt.correct) {
      btn.classList.add("correct");
      whyBox.innerHTML = <div class="why-box ok">✅ ${opt.why}</div>;
      nextBtn.style.display = "block";
      nextBtn.textContent = (current === STEPS.length - 1) ? "پایان و ساخت پوست ✨" : "مرحله بعد ←";
    } else {
      btn.classList.add("wrong");
      whyBox.innerHTML = <div class="why-box no">❌ ${opt.why}<br><br>دوباره تلاش کن!</div>;
      setTimeout(() => {
        allBtns.forEach(b => { b.disabled = false; b.classList.remove("wrong"); });
      }, 1800);
    }
  }

  nextBtn.onclick = () => {
    current++;
    if (current >= STEPS.length) showFinal();
    else renderStep();
  };

  function showFinal() {
    stepsBar.style.display = "none";
    stepContent.innerHTML = 
      <div class="final">
        <div class="skin-emoji">🧴✨</div>
        <h2>🎉 پوست مصنوعی ساخته شد!</h2>
        <p>
          تبریک! تو موفق شدی با موفقیت یه نمونه پوست مصنوعی بسازی.<br><br>
          این پوست می‌تونه برای <b>درمان سوختگی‌های شدید</b>، <b>زخم‌های مزمن</b> و <b>آزمایش دارو</b> استفاده بشه.
        </p>
        <a href="/" class="btn">🔄 دوباره بساز</a>
      </div>
    ;
  }

  renderStep();
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(
        HTML,
        steps=STEPS,
        steps_json=json.dumps(STEPS, ensure_ascii=False)
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
