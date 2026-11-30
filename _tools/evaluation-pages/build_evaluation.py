"""Build the "AI evaluation" pages (design C): /he/ai-evaluation/ (primary, Hebrew, RTL) and /ai-evaluation/ (English).

Usage, from the repository root:
    python3 _tools/evaluation-pages/build_evaluation.py
The page shell (fonts, quick nav, header, footer, cookie dialog) and the page CSS come from the AI engineer
builder, which in turn copies them from the AI adoption pages, so all three stay in step.
"""
import html, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engineer-pages"))
import build_engineer as E  # noqa: E402

ROOT, BASE, WA = E.ROOT, E.BASE, E.WA
LAB = "/medical-ai/lab/"

T = {
 "he": dict(
  path="/he/ai-evaluation/", home="/?lang=he", locale="he_IL", og="ai-evaluation-he.png",
  title="בדיקת AI לפני ואחרי ההשקה: סט בדיקה, קו בסיס וניטור | MLAIA",
  desc="MLAIA בונה בדיקה ל-AI שלכם על המקרים שלכם: סט בדיקה עם תשובות ידועות, קו בסיס, השוואת מודלים ופרומפטים, וניטור אחרי ההשקה. לעוזרים, לסוכנים ולמודלי חיזוי.",
  service="בדיקת AI (AI evaluation)", kicker="בדיקת AI",
  h1='בודקים את ה-AI לפני שהוא עולה, <span class="c-accent">וממשיכים לבדוק אחרי.</span>',
  audience="לסמנכ״לי מערכות מידע, למנהלי מוצר ולמובילי דאטה, כשעוזר, סוכן או מודל עומד לעלות לאוויר או כבר באוויר.",
  lead="MLAIA בונה בדיקה ל-AI שלכם על המקרים שלכם: סט בדיקה עם תשובות ידועות, התהליך הקיים כקו בסיס, והטעויות שבאמת חשובות לעסק. בעזרתה בוחרים בין מודלים ופרומפטים לפני ההשקה, ועוקבים אחרי האיכות אחריה.",
  cta1='לתיאום שיחה של 20 דקות <span aria-hidden="true">↖</span>', cta2="לדבר בווטסאפ",
  specs_title="הבדיקה, בקצרה",
  specs=[("מה בודקים","עוזרים, סוכנים ומודלים לחיזוי"),("על מה","מקרים אמיתיים מהארגון, עם תשובות שסוכמו מראש"),("מתי","לפני ההשקה, לפני כל שינוי, ובשוטף אחריה")],
  pain_k="נשמע מוכר?", pain_h="עבד בהדגמה. ומה עכשיו?",
  pains=[("ההדגמה נראתה מצוין","הוא ענה טוב על עשר השאלות שניסיתם. אף אחד לא יודע איך הוא מתמודד עם אלף השאלות הבאות."),
         ("יצא מודל חדש","אולי כדאי לעבור, ואולי לא. בלי סט בדיקה קבוע, ההחלטה נשענת על התרשמות."),
         ("תיקון אחד שבר משהו אחר","שינוי בפרומפט פתר תלונה אחת והחמיר תשובות אחרות, וגיליתם את זה מהמשתמשים."),
         ("הדיוק בחודש השישי","ביום ההשקה המודל היה בסדר. הנתונים והשימוש השתנו, ואף אחד לא מדד.")],
  get_k="מה בודקים", get_h="בדיקה שנבנית על הארגון שלכם.",
  get_lead="לא מבחן כללי מהאינטרנט, אלא בדיקה על המקרים, הנתונים והטעויות שחשובים אצלכם.",
  gets=[("סט בדיקה מהמקרים שלכם","שאלות, מסמכים או רשומות אמיתיים מהארגון, עם תשובות שסוכמו עם המומחים שלכם לפני שה-AI רואה אותם.",[]),
        ("קו בסיס שצריך לעבור","מה התהליך הקיים משיג על אותם מקרים, כדי שה-AI יימדד מול משהו אמיתי ולא מול אפס.",[]),
        ("הטעויות שחשובות","לא מספר דיוק אחד. מפרידים בין טעויות שהעסק יכול לחיות איתן לבין טעויות שאסור שיקרו, ומודדים כל אחת לחוד.",[]),
        ("השוואת מודלים ופרומפטים","מודלים, פרומפטים והגדרות אחזור רצים על אותו סט, וכך בוחרים לפי תוצאות, כולל עלות וזמן תגובה.",[]),
        ("עוזרים וסוכנים","בתשובות: נכונות מול המקור, ציון המקור, וסירוב כשהתשובה לא נמצאת במסמכים. בסוכנים: האם נבחר הכלי הנכון, ומתי נשאל אדם.",[("https://ultrabot.ai/he/knowledge-assistant/","עוזרי ידע ב-Ultrabot",True)]),
        ("מודלים לחיזוי ומודלים קליניים","כיול, תוצאות לפי תת-קבוצות, ההשפעה של סף ההחלטה, ותיקוף על נתונים שהמודל לא ראה.",[("/he/medical-ai/","AI רפואי ←",False)]),
        ("ניטור אחרי ההשקה","אותן בדיקות על השימוש בפועל, עם התראה כשהאיכות או הנתונים זזים, ובדיקה חוזרת לפני כל שינוי שעולה.",[])],
  get_cta=("רוצים לדעת איפה אתם עומדים?","בשיחה של 20 דקות נבין מה כבר נבדק אצלכם, ומה היינו בודקים קודם.","לתיאום שיחה ←"),
  lab_k="לראות את זה בעבודה", lab_h="הדגמות חיות של בדיקה.",
  lab_lead="במעבדת ה-AI הרפואי יש הדגמות אינטראקטיביות של בעיות שבדיקה טובה תופסת. הנתונים בהן סינתטיים, והן אינן פרויקטים של לקוחות.",
  labs=[("model-drift-monitoring","ניטור סחיפה של מודל","מודל שמאבד דיוק לאט, בלי שאף אחד מסתכל."),
        ("calibration-threshold","כיול וסף החלטה","מה משתנה כשמזיזים את הסף, ולמה הסתברות לא מכוילת מטעה."),
        ("subgroup-performance","ביצועים לפי תת-קבוצות","ממוצע טוב שמסתיר קבוצה שבה המודל נכשל."),
        ("validation-sample-size","גודל סט הבדיקה","כמה מקרים צריך כדי שתוצאה תהיה אמינה."),
        ("patient-leakage","דליפה בין אימון לבדיקה","אותו אדם באימון ובבדיקה, ותוצאה שנראית טובה מדי."),
        ("alert-burden","עומס התראות","כמה התראות שווא אנשים מוכנים לסבול, ומה זה עושה לתועלת.")],
  lab_more="(באנגלית)", lab_open="לפתוח את ההדגמה",
  how_k="איך זה עובד", how_h="ארבעה שלבים, מההגדרה ועד הניטור.",
  steps=[("מסכמים על המקרים והרף","עם הבעלים של התהליך: אילו מקרים נכנסים, אילו טעויות אסורות, ואיזו תוצאה מספיקה כדי לעלות."),
         ("בונים את הסט","אוספים מקרים ומתייגים אותם עם המומחים שלכם, ושומרים את הסט מחוץ לכל כוונון."),
         ("בודקים ומשווים","מריצים את התהליך הקיים ואת האפשרויות השונות על הסט, ומדווחים תוצאות עם טווח אי-ודאות."),
         ("מנטרים","מריצים את אותן בדיקות על השימוש בפועל ולפני כל שינוי, ומתריעים כשמשהו זז.")],
  roles_note=("בדיקת AI היא אחד התפקידים שאנחנו ממלאים","/he/ai-engineer/#roles"),
  faq_k="שאלות נפוצות", faq_h="תשובות ישירות.",
  faq=[("כבר בדקנו אותו. למה צריך עוד?","רוב הבדיקות לפני השקה הן כמה עשרות דוגמאות שנבחרו ביד. סט שנבנה מראש ממקרים אמיתיים, עם קו בסיס, מראה איך ה-AI מתמודד עם המקרים שלא חשבתם עליהם, ונותן מספר לעקוב אחריו אחרי ההשקה."),
       ("אפשר לתת ל-AI אחר לבדוק את התשובות?","לפעמים. בדיקה אוטומטית שימושית כשיש הרבה תשובות, אבל צריך לאמת אותה מול בדיקה של מומחים על מדגם לפני שסומכים עליה. אנחנו משתמשים בשתיהן ומראים איפה הן לא מסכימות."),
       ("אתם בודקים גם AI שמישהו אחר בנה?","כן. אפשר לבדוק עוזר, סוכן או מודל של ספק אחר, כל עוד אפשר להריץ אותו על סט הבדיקה."),
       ("הנתונים יוצאים מהארגון?","לא חייבים. אפשר לבנות ולהריץ את הבדיקה בענן של הארגון או בשרתים שלו (on-prem), ולעבוד רק עם כלים ומודלים שאושרו אצלכם."),
       ("מה נשאר אצלנו בסוף?","סט הבדיקה, כללי הניקוד, דוח שמשווה את האפשרויות לקו הבסיס, והגדרות הניטור. כולם שלכם.")],
  c_h="לשיחה של 20 דקות על בדיקת ה-AI שלכם.",
  c_p="ספרו לנו מה אתם רוצים לבדוק: עוזר, סוכן או מודל, ומה כבר נבדק. נחזור אליכם לתיאום שיחה.",
  c_safe="נא לא לצרף מסמכים חסויים, פרטי התחברות או מידע אישי על עובדים או לקוחות.",
  c_wa="ווטסאפ:", f_name="שם", f_co="חברה", f_email="אימייל בעבודה", f_msg="מה אתם רוצים לבדוק",
  f_priv='הפנייה שלכם מטופלת בהתאם ל<a href="/privacy.html">מדיניות הפרטיות</a> שלנו <span class="he-en">(באנגלית)</span>.',
  f_btn="לתיאום שיחה ←", crumb="פירורי לחם",
 ),
 "en": dict(
  path="/ai-evaluation/", home="/", locale="en_GB", og="ai-evaluation.png",
  title="AI Evaluation: Test Sets, Baselines and Monitoring | MLAIA",
  desc="MLAIA builds an evaluation for your AI on your own cases: a test set with known answers, a baseline, model and prompt comparisons, and monitoring.",
  service="AI evaluation", kicker="AI evaluation",
  h1='Test your AI before it goes live, <span class="c-accent">and keep testing after.</span>',
  audience="For CIOs, product and data leads with an assistant, agent or model about to go live, or already live.",
  lead="MLAIA builds an evaluation for your AI on your own cases: a test set with known answers, your current process as the baseline, and the errors that actually matter to your business. You use it to choose between models and prompts before launch, and to watch quality after it.",
  cta1='Book a 20-minute call <span aria-hidden="true">↗</span>', cta2="Message us on WhatsApp",
  specs_title="The evaluation, in short",
  specs=[("What we test","Assistants, agents and predictive models"),("On what","Real cases from your organisation, with answers agreed in advance"),("When","Before launch, before every change, and continuously after")],
  pain_k="Sound familiar?", pain_h="It worked in the demo. Now what?",
  pains=[("The demo looked great","It answered the ten questions you tried. Nobody knows how it does on the next thousand."),
         ("A new model came out","Switching might be better or worse. Without a fixed test set, the decision comes down to impressions."),
         ("One fix broke something else","A prompt change solved one complaint and made other answers worse, and you heard about it from users."),
         ("Accuracy in month six","The model was fine at launch. Data and usage changed, and nobody was measuring.")],
  get_k="What we test", get_h="An evaluation built on your organisation.",
  get_lead="Not a generic benchmark from the internet: a test on the cases, data and errors that matter to you.",
  gets=[("A test set from your own cases","Real questions, documents or records from your organisation, with answers agreed with your experts before the AI sees them.",[]),
        ("A baseline to beat","What your current process achieves on the same cases, so the AI is judged against something real, not against zero.",[]),
        ("The errors that matter","Not a single accuracy number. We separate the errors your business can live with from the ones it cannot, and score them apart.",[]),
        ("Comparing models and prompts","Models, prompts and retrieval settings run on the same set, so a change is chosen on results, including cost and response time.",[]),
        ("Assistants and agents","For answers: correctness against the source, citations, and declining when the answer is not in the documents. For agents: whether the right tool was used, and when a person was asked.",[("https://ultrabot.ai/knowledge-assistant/","Knowledge assistants on Ultrabot",True)]),
        ("Predictive and clinical models","Calibration, results by subgroup, the effect of the decision threshold, and validation on data the model never saw.",[("/medical-ai/","Medical AI →",False)]),
        ("Monitoring after launch","The same checks on live use, with an alert when quality or data drift, and a re-test before every change goes out.",[])],
  get_cta=("Want to know where you stand?","In a 20-minute call we will find out what you have already tested, and tell you what we would test first.","Book a call →"),
  lab_k="See it at work", lab_h="Live demos of evaluation.",
  lab_lead="The Medical AI lab has interactive demos of problems a good evaluation catches. Their data is synthetic, and they are not client projects.",
  labs=[("model-drift-monitoring","Model drift monitoring","A model that slowly loses accuracy while nobody is looking."),
        ("calibration-threshold","Calibration and thresholds","What changes when the threshold moves, and why an uncalibrated probability misleads."),
        ("subgroup-performance","Subgroup performance","A good average that hides a group where the model fails."),
        ("validation-sample-size","Test set size","How many cases a result needs before you can trust it."),
        ("patient-leakage","Train/test leakage","The same person in training and testing, and a result that looks too good."),
        ("alert-burden","Alert burden","How many false alarms people will tolerate, and what that does to the benefit.")],
  lab_more="", lab_open="Open the demo",
  how_k="How it works", how_h="Four steps, from definition to monitoring.",
  steps=[("Agree on the cases and the bar","With the process owner: which cases are in, which errors are unacceptable, and what result is good enough to launch."),
         ("Build the set","Collect cases and label them with your experts, and keep the set out of any tuning."),
         ("Test and compare","Run your current process and the candidate options on the set, and report results with their uncertainty."),
         ("Monitor","Run the same checks on live use and before every change, with an alert when something moves.")],
  roles_note=("AI evaluation is one of the roles we fill","/ai-engineer/#roles"),
  faq_k="Common questions", faq_h="Straight answers.",
  faq=[("We already tested it. Why do more?","Most pre-launch tests are a few dozen hand-picked examples. A set built in advance from real cases, with a baseline, shows how the AI handles the cases you did not think of, and gives you a number to watch after launch."),
       ("Can another AI grade the answers?","Sometimes. Automatic grading helps when there are many answers, but it has to be checked against expert review on a sample before you rely on it. We use both and show where they disagree."),
       ("Do you test AI that someone else built?","Yes. We can evaluate an assistant, agent or model from another vendor, as long as it can be run on the test set."),
       ("Does our data leave the organisation?","It does not have to. The evaluation can be built and run in your own cloud or on-prem, using only tools and models your organisation approved."),
       ("What do we keep at the end?","The test set, the scoring rules, a report comparing the options with the baseline, and the monitoring setup. All of it is yours.")],
  c_h="Book a 20-minute call about testing your AI.",
  c_p="Tell us what you want to test, an assistant, an agent or a model, and what has been tested so far. We will get back to you to set up a call.",
  c_safe="Please don’t include confidential documents, credentials or personal information about employees or customers.",
  c_wa="WhatsApp:", f_name="Name", f_co="Company", f_email="Work email", f_msg="What you want to test",
  f_priv='Your inquiry is handled under our <a href="/privacy.html">Privacy Policy</a>.',
  f_btn="Book a call →", crumb="Breadcrumb",
 ),
}


def link(t, href, text, ext):
    if ext:
        arrow = "↖" if t is T["he"] else "↗"
        return f'<a class="c-link" href="{href}" target="_blank" rel="noopener">{html.escape(text)} <span aria-hidden="true">{arrow}</span></a>'
    return f'<a class="c-link" href="{href}">{html.escape(text)}</a>'


def build(lang):
    t = T[lang]
    he = lang == "he"
    url = BASE + t["path"]
    fonts, quick, tail = E.shell(lang)
    quick = quick.replace('href="/he/ai-engineer/" hreflang="he"', 'href="/he/ai-evaluation/" hreflang="he"')
    quick = quick.replace('href="/ai-engineer/" hreflang="en"', 'href="/ai-evaluation/" hreflang="en"')
    esc = html.escape
    jl = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"
    ld = [
        jl({"@context": "https://schema.org", "@type": "Service", "name": "MLAIA " + t["service"], "serviceType": t["service"],
            "description": t["desc"], "url": url, "inLanguage": lang, "areaServed": "IL",
            "provider": {"@type": "Organization", "@id": BASE + "/#organization", "name": "MLAIA Data Science", "url": BASE + "/"}}),
        jl({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}),
        jl({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "MLAIA", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": t["kicker"], "item": url}]}),
    ]
    rtl = ' dir="rtl"' if he else ""
    head = (f'<!doctype html>\n<html lang="{lang}"{rtl}><head><meta charset="UTF-8"><script src="/assets/ga-consent.js"></script>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(t["title"])}</title>'
            f'<meta name="description" content="{esc(t["desc"])}"><meta name="robots" content="index, follow">'
            f'<link rel="canonical" href="{url}">'
            f'<link rel="alternate" hreflang="he" href="{BASE}/he/ai-evaluation/"><link rel="alternate" hreflang="en" href="{BASE}/ai-evaluation/">'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}/ai-evaluation/">'
            f'<meta property="og:title" content="{esc(t["title"])}"><meta property="og:description" content="{esc(t["desc"])}">'
            f'<meta property="og:type" content="website"><meta property="og:locale" content="{t["locale"]}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{BASE}/assets/og/{t["og"]}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/assets/og/{t["og"]}">'
            f'{fonts}<style>{E.CSS}</style><link rel="stylesheet" href="/assets/site-shell.css"><script src="/assets/site-shell.js" defer></script>'
            + "".join(ld) + "\n</head>\n")
    specs = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in t["specs"])
    pains = "".join(f'<article class="c-cell"><span class="c-cell__num">{i:02d}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for i, (h, p) in enumerate(t["pains"], 1))
    gets = ""
    for i, (h, p, links) in enumerate(t["gets"], 1):
        ls = " ".join(link(t, k, x, ext) for k, x, ext in links)
        gets += f'<article class="c-cell"><span class="c-cell__num">{i:02d}</span><h3>{esc(h)}</h3><p>{esc(p)}</p>' + (f'<p class="c-links">{ls}</p>' if ls else "") + "</article>\n      "
    gh, gp, gl = t["get_cta"]
    gets += f'<article class="c-cell e-cta"><h3>{esc(gh)}</h3><p>{esc(gp)}</p><a class="c-link" href="#contact" data-book>{esc(gl)}</a></article>'
    arrow = "←" if he else "→"
    more = f' <span class="he-en">{esc(t["lab_more"])}</span>' if t["lab_more"] else ""
    lab_open = esc(t["lab_open"])
    labs = "".join(f'<article class="c-cell"><h3>{esc(h)}</h3><p>{esc(p)}</p><p class="c-links"><a class="c-link" href="{LAB}{slug}/">{lab_open}{more} {arrow}</a></p></article>'
                   for slug, h, p in t["labs"])
    steps = "".join(f'<article class="c-step"><span class="c-step__num" aria-hidden="true">{i:02d}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for i, (h, p) in enumerate(t["steps"], 1))
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n      " for q, a in t["faq"])
    ltr = ' class="ltr"' if he else ""
    rn, rh = t["roles_note"]
    body = f"""<body class="practice-page engineer c-page" data-practice="ai-evaluation" data-site-shell="true">
{quick}

<main id="main">
<section class="c-hero" aria-labelledby="hero-title">
  <div class="c-wrap c-hero__copy">
    <nav class="c-crumb" aria-label="{t['crumb']}"><a href="{t['home']}">MLAIA</a> / <span>{esc(t['kicker'])}</span></nav>
    <p class="c-kicker">{esc(t['kicker'])}</p>
    <h1 class="c-display" id="hero-title">{t['h1']}</h1>
    <div class="c-hero__row">
      <div class="e-intro">
        <p class="e-audience">{esc(t['audience'])}</p>
        <p>{esc(t['lead'])}</p>
      </div>
      <div class="c-btns">
        <a href="#contact" class="c-btn" data-book>{t['cta1']}</a>
        <a href="{WA}" class="c-btn c-btn--ghost" target="_blank" rel="noopener" data-book>{esc(t['cta2'])}</a>
      </div>
    </div>
    <h2 class="c-specs-title">{esc(t['specs_title'])}</h2>
    <dl class="c-specs">{specs}</dl>
  </div>
</section>

<section class="c-sec" id="familiar" aria-labelledby="familiar-title">
  <div class="c-wrap">
    <div class="c-head">
      <p class="c-kicker"><span class="c-idx">01</span> {esc(t['pain_k'])}</p>
      <h2 class="c-h2" id="familiar-title">{esc(t['pain_h'])}</h2>
    </div>
    <div class="c-cells c-cells--4">{pains}</div>
  </div>
</section>

<section class="c-sec c-sec--alt" id="what-we-test" aria-labelledby="test-title">
  <div class="c-wrap">
    <div class="c-head">
      <p class="c-kicker"><span class="c-idx">02</span> {esc(t['get_k'])}</p>
      <h2 class="c-h2" id="test-title">{esc(t['get_h'])}</h2>
      <p class="c-lead">{esc(t['get_lead'])}</p>
    </div>
    <div class="c-cells c-cells--4">
      {gets}
    </div>
  </div>
</section>

<section class="c-sec" id="lab" aria-labelledby="lab-title">
  <div class="c-wrap">
    <div class="c-head">
      <p class="c-kicker"><span class="c-idx">03</span> {esc(t['lab_k'])}</p>
      <h2 class="c-h2" id="lab-title">{esc(t['lab_h'])}</h2>
      <p class="c-lead">{esc(t['lab_lead'])}</p>
    </div>
    <div class="c-cells">{labs}</div>
  </div>
</section>

<section class="c-sec c-sec--alt" id="how" aria-labelledby="how-title">
  <div class="c-wrap">
    <div class="c-head">
      <p class="c-kicker"><span class="c-idx">04</span> {esc(t['how_k'])}</p>
      <h2 class="c-h2" id="how-title">{esc(t['how_h'])}</h2>
    </div>
    <div class="c-steps e-steps">{steps}</div>
    <p class="c-links"><a class="c-link" href="{rh}">{esc(rn)} {arrow}</a></p>
  </div>
</section>

<section class="c-sec" id="faq" aria-labelledby="faq-title">
  <div class="c-wrap">
    <div class="c-head">
      <p class="c-kicker"><span class="c-idx">05</span> {esc(t['faq_k'])}</p>
      <h2 class="c-h2" id="faq-title">{esc(t['faq_h'])}</h2>
    </div>
    <div class="c-faq">
      {faq}
    </div>
  </div>
</section>

<section class="c-contact" id="contact" aria-labelledby="contact-title">
  <div class="c-wrap c-contact__grid">
    <div class="c-contact__copy">
      <p class="c-kicker">{esc(t['kicker'])}</p>
      <h2 class="c-h2" id="contact-title">{esc(t['c_h'])}</h2>
      <p>{esc(t['c_p'])}</p>
      <p>{esc(t['c_safe'])}</p>
      <p class="c-mono"><a href="mailto:yochai@mlaia.com"{ltr}>yochai@mlaia.com</a><br>{t['c_wa']} <a href="{WA}" target="_blank" rel="noopener"{ltr} data-book>+972 52 484 6282</a></p>
    </div>
    <form class="p-form c-form" action="https://formspree.io/f/mvzdggyq" method="POST">
      <input type="hidden" name="practice" value="ai-evaluation">
      <input type="hidden" name="lang" value="{lang}">
      <div class="c-form__row">
        <label>{t['f_name']}<input name="name" autocomplete="name" required></label>
        <label>{t['f_co']}<input name="company" autocomplete="organization"></label>
      </div>
      <label>{t['f_email']}<input type="email" name="email" autocomplete="email" required></label>
      <label>{esc(t['f_msg'])}<textarea name="message" required></textarea></label>
      <p>{t['f_priv']}</p>
      <button type="submit" class="c-btn">{esc(t['f_btn'])}</button>
      <p class="p-form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>

"""
    out = os.path.join(ROOT, t["path"].strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(head + body + tail)
    print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    for lang in ("he", "en"):
        build(lang)
