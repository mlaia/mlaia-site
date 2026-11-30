"""Render 1200x630 share images (og:image) for MLAIA pages with headless Chrome.

Usage, from the repository root:
    python3 _tools/share-images/make_cards.py
Writes assets/og-image.png (site default) and assets/og/<name>.png.
"""
import html, os, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FIGS = os.path.join(ROOT, "_tools", "audio-pages", "figures")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1200, 630

CSS = """
*{box-sizing:border-box;margin:0}
html,body{width:1200px;height:630px;overflow:hidden}
body{background:#0a1628;color:#fff;font-family:'DM Sans',Arial,sans-serif;position:relative}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 85% 0%,rgba(0,87,255,.35),transparent 55%)}
.card{position:relative;height:100%;padding:56px 64px;display:flex;gap:48px}
.logo{font-family:'Syne',sans-serif;font-weight:800;font-size:34px;letter-spacing:-1.5px}
.logo span{color:#3d7bff}
.eyebrow{margin-top:40px;color:#66d9f0;font-weight:700;font-size:17px;letter-spacing:.16em;text-transform:uppercase}
h1{margin-top:16px;font-size:54px;line-height:1.06;letter-spacing:-.035em;font-weight:700}
.sub{margin-top:20px;font-size:23px;line-height:1.4;color:#c7d2e3}
.url{position:absolute;left:64px;bottom:48px;font-size:19px;color:#8fa3c0;font-weight:600}
.panel{background:#fff;border-radius:14px;padding:20px;display:flex;align-items:center;justify-content:center}
.panel svg{width:100%;height:100%}
.side .text{flex:0 0 520px}
.side .panel{flex:1;height:518px}
.stack{flex-direction:column;gap:0}
.stack .head{display:flex;align-items:baseline;gap:28px}
.stack .head .eyebrow{margin-top:0}
.stack h1{font-size:44px;margin-top:22px}
.stack .panel{margin-top:26px;height:372px}
.stack .url{display:none}
.list{flex-direction:column;align-items:stretch;justify-content:center;gap:0;padding:12px 32px;color:#0a1628}
.list div{display:flex;gap:18px;align-items:baseline;padding:18px 0;border-bottom:1px solid #dce3f0;font-size:25px;font-weight:700}
.list div:last-child{border-bottom:0}
.list small{font-family:ui-monospace,Menlo,monospace;color:#0057ff;font-size:19px;font-weight:600;min-width:34px}
"""
HEAD = ('<!doctype html><html><head><meta charset="utf-8">'
        '<link href="https://fonts.googleapis.com/css2?family=Syne:wght@800&family=DM+Sans:wght@400;600;700&display=block" rel="stylesheet">'
        f'<style>{CSS}</style></head><body>')
LOGO = '<div class="logo">ML<span>AI</span>A</div>'


def fig(name):
    return open(os.path.join(FIGS, name)).read()


def rows(items):
    return '<div class="panel list">' + "".join(
        f"<div><small>{i:02d}</small>{html.escape(t)}</div>" for i, t in enumerate(items, 1)) + "</div>"


def side(eyebrow, title, sub, url, panel):
    return (HEAD + f'<div class="card side"><div class="text">{LOGO}<div class="eyebrow">{eyebrow}</div>'
            f'<h1>{title}</h1><div class="sub">{sub}</div></div>{panel}<div class="url">{url}</div></div></body></html>')


def stack(eyebrow, title, panel):
    return (HEAD + f'<div class="card stack"><div class="head">{LOGO}<div class="eyebrow">{eyebrow}</div></div>'
            f'<h1>{title}</h1>{panel}</div></body></html>')


LAB_DEMOS = ["Noise filtering", "Beamforming", "Active noise control",
             "Bearing fault vibration", "Sound event detection", "Speech enhancement"]

CARDS = {
    "og-image.png": side("Specialist AI consulting", "Audio, medical AI<br>&amp; prediction.",
                         "Led by Dr. Yochai Edlitz · Ph.D., Weizmann Institute", "mlaia.com",
                         rows(["Audio & acoustics", "Medical AI", "Prediction & causal analysis", "AI agents & voice agents"])),
    "og/audio-ai.png": side("Audio &amp; Acoustics", "Intelligence starts<br>with the signal.",
                            "Acoustics, classical DSP and machine learning, engineered together.", "mlaia.com/audio-ai",
                            rows(["Microphone arrays & beamforming", "Noise reduction & ANC", "On-device audio AI", "Vibration analysis"])),
    "og/audio-lab-v2.png": side("Interactive audio lab", "Change it. See it.<br>Hear it.",
                                "Six browser experiments in signal processing. No microphone or uploads needed.", "mlaia.com/audio-ai/lab",
                                rows(LAB_DEMOS)),
    "og/beamforming-microphone-arrays.png": side("Audio &amp; Acoustics", "Microphone array<br>beamforming.",
                                                 "Geometry sets the limits before any algorithm runs.", "mlaia.com/audio-ai/beamforming-microphone-arrays",
                                                 f'<div class="panel">{fig("bf-patterns-b.svg")}</div>'),
    "og/noise-reduction-anc.png": stack("Audio &amp; Acoustics", "Noise reduction &amp; active noise cancellation",
                                        f'<div class="panel">{fig("anc-timing.svg")}</div>'),
    "og/edge-audio-ai.png": stack("Audio &amp; Acoustics", "On-device audio AI, within memory, latency and power",
                                  f'<div class="panel">{fig("edge-cascade.svg")}</div>'),
    "og/sound-event-detection.png": side("Audio &amp; Acoustics", "Sound event<br>detection.",
                                         "How it works, how it is measured, and a demo you can run.", "mlaia.com/audio-ai/sound-event-detection",
                                         rows(["Features, threshold & post-processing", "Event-based F1 & false alarms per hour", "Classical detector vs neural model", "Interactive threshold demo"])),
    "og/vibration-analysis.png": side("Audio &amp; Acoustics", "Vibration analysis<br>&amp; machine learning.",
                                      "Find the fault the raw spectrum hides.", "mlaia.com/audio-ai/vibration-analysis",
                                      f'<div class="panel">{fig("vib-envelope.svg")}</div>'),
    "og/clinical-model-validation.png": side("Medical AI", "Clinical model<br>validation.",
                                             "Validate the model before a reviewer does.", "mlaia.com/medical-ai/clinical-model-validation",
                                             rows(["Leakage & patient splits", "Temporal & external validation", "Calibration & clinical usefulness", "Subgroups & TRIPOD+AI reporting"])),
    "og/medical-imaging-ai.png": side("Medical AI", "Medical<br>imaging AI.",
                                      "Models that hold up on the next scanner.", "mlaia.com/medical-ai/medical-imaging-ai",
                                      rows(["Segmentation & detection", "Scanner & site shift", "Reader disagreement", "Metrics beyond Dice", "DICOM de-identification"])),
    "og/clinical-data-deidentification.png": side("Medical AI", "Clinical data<br>de-identification.",
                                                  "Use clinical data. Protect the patients in it.", "mlaia.com/medical-ai/clinical-data-deidentification",
                                                  rows(["Structured records", "Free-text notes", "Images & DICOM", "Measured residual risk"])),
    "og/ai-agents.png": side("AI Agents &amp; Voice Agents", "Agents that answer,<br>speak and act.",
                             "LangGraph, Amazon Bedrock and n8n, with people on the decisions.", "mlaia.com/ai-agents",
                             rows(["LangGraph agents", "AI agents on AWS", "Voice agents", "AI avatars", "n8n automation"])),
    "og/langgraph-agents.png": side("AI Agents · LangGraph", "Agents as<br>explicit graphs.",
                                    "State you can inspect, steps you can test.", "mlaia.com/ai-agents/langgraph-agents",
                                    rows(["Typed shared state", "Tool calls with limits", "Human approval steps", "Step-level evaluation"])),
    "og/aws-bedrock-agents.png": side("AI Agents · AWS", "AI agents<br>on AWS.",
                                      "In your account, under your controls.", "mlaia.com/ai-agents/aws-bedrock-agents",
                                      rows(["Amazon Bedrock & AgentCore", "Lambda & Step Functions", "Transcribe, Polly & Connect", "Budgets & least privilege"])),
    "og/voice-agents.png": side("AI Agents · Voice", "Voice agents that<br>answer in time.",
                                "And stop when you interrupt.", "mlaia.com/ai-agents/voice-agents",
                                rows(["Turn detection", "Streaming speech-to-text", "Agent with tools", "Text-to-speech", "Barge-in"])),
    "og/ai-avatars.png": side("AI Agents · Avatars", "A face for<br>your assistant.",
                              "Lip-synced to what it actually says.", "mlaia.com/ai-agents/ai-avatars",
                              rows(["Rendered in the browser or app", "Audio-driven lip sync", "Photoreal video avatars", "Characters & mascots"])),
    "og/n8n-automation.png": side("AI Agents · Automation", "Automate the<br>routine steps.",
                                  "Keep people on the decisions.", "mlaia.com/ai-agents/n8n-automation",
                                  rows(["Lead & inquiry routing", "Document intake", "Support triage", "Approvals & error paths"])),
    "og/demand-forecasting.png": stack("Prediction · Demand", "Demand forecasting for every item, including the slow ones",
                                       f'<div class="panel">{fig("pred-intermittent.svg")}</div>'),
    "og/churn-prediction.png": side("Prediction · Churn", "Who will leave.<br>Who an offer keeps.",
                                    "Calibrated churn risk, and uplift to target offers.", "mlaia.com/predictive-intelligence/churn-prediction",
                                    rows(["Churn label without leakage", "Survival framing", "Calibrated risk", "Thresholds vs team capacity", "Uplift, not just risk"])),
    "og/causal-inference.png": stack("Prediction · Causal", "Causal inference: what did the change actually do?",
                                     f'<div class="panel">{fig("pred-did.svg")}</div>'),
    "og/beamforming-vs-single-mic-noise-reduction.png": side(
        "Audio &amp; Acoustics · Comparison", "Beamforming vs<br>single-mic noise reduction.",
        "Separate by direction, or by time and frequency.", "mlaia.com/audio-ai",
        rows(["What each separates on", "Hardware & data needs", "Latency & compute", "How each one fails", "How we'd choose"])),
    "og/prophet-vs-lightgbm-demand-forecasting.png": side(
        "Prediction · Comparison", "Prophet vs LightGBM<br>for demand forecasting.",
        "One model per series, or one model for every item.", "mlaia.com/predictive-intelligence",
        rows(["Data needs", "Compute", "Uncertainty", "Intermittent demand", "How each one fails"])),
}


# One card per audio-lab demo page (/audio-ai/lab/<slug>/), titled after its H1.
for slug, title, sub, items in [
    ("noise-filtering", "Low-pass filter<br>noise reduction.", "Set the SNR and cutoff, then hear what the filter keeps.",
     ["Input SNR", "Butterworth cutoff", "Output SNR", "Signal retained"]),
    ("beamforming", "Microphone array<br>beamforming simulator.", "Steer a delay-and-sum array between two sources.",
     ["Steering angle", "Number of microphones", "Directional response", "Listen to the output"]),
    ("active-noise-control", "Active noise<br>control (ANC).", "Cancel a 180 Hz hum with an opposing tone.",
     ["Anti-noise phase", "Anti-noise amplitude", "Destructive interference", "Residual amplitude"]),
    ("bearing-fault-vibration", "Bearing fault<br>vibration analysis.", "Envelope analysis finds the defect the raw spectrum hides.",
     ["Shaft imbalance", "Outer-race defect", "Raw spectrum", "Envelope spectrum & BPFO"]),
    ("sound-event-detection", "Sound event<br>detection.", "Tune an energy detector against ground truth.",
     ["Broadband vs 1–6 kHz feature", "Threshold", "Hits & misses", "False alarms"]),
    ("speech-enhancement", "Spectral subtraction<br>speech enhancement.", "Trade noise reduction against distortion and musical noise.",
     ["Noise type & input SNR", "Over-subtraction", "Spectral floor", "Clean, noisy, enhanced"]),
]:
    CARDS[f"og/lab-{slug}.png"] = side("Interactive audio lab", title, sub, f"mlaia.com/audio-ai/lab/{slug}", rows(items))


# Medical AI lab: the hub card and one card per demo page (/medical-ai/lab/<slug>/), titled after its H1.
MED_LAB_DEMOS = ["Heart rate from a noisy ECG", "Patient-level leakage", "Calibration & thresholds",
                 "Scanner shift", "Dice vs clinical error", "Note de-identification"]
CARDS["og/medical-lab.png"] = side("Interactive medical AI lab", "Interactive<br>Medical AI Lab.",
                                   "Fifteen browser demos on synthetic data. No patient data, nothing uploaded.", "mlaia.com/medical-ai/lab",
                                   rows(MED_LAB_DEMOS))
for slug, title, sub, items in [
    ("heart-rate-ecg", "Heart rate from<br>a noisy ECG.", "Right on average, wrong beat by beat.",
     ["Motion artifact", "QRS detector", "Missed & false beats", "Pass / fail check"]),
    ("patient-leakage", "Patient-level<br>data leakage.", "Same model, two test scores.",
     ["Split by record", "Split by patient", "Visits per patient", "AUC on new patients"]),
    ("calibration-threshold", "Calibration &amp;<br>decision thresholds.", "Same ranking, different usefulness.",
     ["Risk threshold", "Prevalence", "Calibration plot", "Net benefit"]),
    ("scanner-shift", "Scanner shift in<br>medical imaging.", "Tuned on scanner A, tested on scanner B.",
     ["Contrast & noise", "Intensity window", "Dice on A vs B", "Normalisation"]),
    ("dice-vs-clinical-error", "Dice score vs<br>clinical error.", "A high Dice can hide a missed lesion.",
     ["Dice", "HD95 boundary distance", "Lesions detected", "Small-lesion size"]),
    ("note-deidentification", "De-identifying<br>a clinical note.", "Names are easy. The rest re-identifies.",
     ["English, Hebrew, mixed", "Rule strictness", "Caught & missed", "Over-redaction"]),
    ("nodule-volume-slice-thickness", "Nodule volume &amp;<br>slice thickness.", "Same nodule, different volume. In 3D.",
     ["Slice thickness", "Slice position", "Partial volume", "25% growth criterion"]),
    ("validation-sample-size", "Sample size for<br>model validation.", "A good number from a small study.",
     ["Patients & prevalence", "Positive cases", "95% interval", "Patients for ±5 points"]),
    ("subgroup-performance", "Hidden subgroup<br>failure.", "Good overall, weak for some.",
     ["Subgroup share", "Signal in the subgroup", "AUC per group", "Sensitivity per group"]),    ("slice-by-slice-segmentation", "Slice-by-slice<br>segmentation.", "Each slice fine, the lesion in pieces. In 3D.",
     ["Missed slices", "Volume Dice", "Lesions reported", "Longest diameter"]),
    ("predictive-value-prevalence", "Predictive value<br>&amp; prevalence.", "Accurate test, mostly false positives. In 3D.",
     ["Prevalence", "Sensitivity & specificity", "Positive predictive value", "Positives per 1,000"]),
    ("shortcut-learning", "Shortcut learning<br>in medical imaging.", "It learned the hospital, not the disease.",
     ["Tag and diagnosis", "Same hospitals", "New hospital", "Weight on the tag"]),
    ("model-drift-monitoring", "Model drift<br>&amp; monitoring.", "It worked at launch. Then it slipped.",
     ["Labelled cases per month", "Drift per month", "Alarm margin", "Months undetected"]),
    ("alert-burden", "Alert burden.", "A good AUC, an alert every half hour.",
     ["Model AUC", "Sensitivity", "Patients per nurse", "Alerts per shift"]),
    ("confounder-shift", "Confounder shift<br>in clinical AI.", "BMI is a prior. Keep it out of the evidence.",
     ["BMI link in the study", "BMI link in use", "Study prior vs local prior", "Stated vs actual risk"]),
    ("digital-twin-what-if", "Digital twin<br>of one patient.", "Fit it. Ask what-if. Check you can trust it.",
     ["Fit on past months", "Held-out error", "What-if with a range", "Another patient"]),
]:
    CARDS[f"og/lab-{slug}.png"] = side("Interactive medical AI lab", title, sub, f"mlaia.com/medical-ai/lab/{slug}", rows(items))


# AI adoption practice: English card, and a Hebrew (RTL) card for /he/ai-adoption/.
ADOPTION = ["Map where AI pays off", "Choose the tools", "Usage & data policy",
            "Training by role", "Skills & workflows for teams", "Pilot, then production"]
CARDS["og/ai-adoption.png"] = side("AI Adoption for Organisations", "AI that works in<br>the organisation.",
                                   "From strategy to working use, by a team that builds AI in production.",
                                   "mlaia.com/ai-adoption", rows(ADOPTION))
HE_CSS = ("body{font-family:'Heebo',Arial,sans-serif}.eyebrow{letter-spacing:0;font-size:20px}"
          "h1{letter-spacing:-.01em;line-height:1.12}.url{left:auto;right:64px}"
          ".list div{font-size:24px}.logo{direction:ltr;text-align:right}")
HE_HEAD = (HEAD.replace('<html>', '<html lang="he" dir="rtl">')
           .replace('family=Syne', 'family=Heebo:wght@400;600;700;800&family=Syne')
           .replace('</style>', HE_CSS + '</style>'))

def side_he(eyebrow, title, sub, url, panel):
    """Right-to-left variant of side() for Hebrew pages (Heebo, URL kept left to right)."""
    return (HE_HEAD + f'<div class="card side"><div class="text">{LOGO}<div class="eyebrow">{eyebrow}</div>'
            f'<h1>{title}</h1><div class="sub">{sub}</div></div>{panel}<div class="url" dir="ltr">{url}</div></div></body></html>')


CARDS["og/ai-adoption-he.png"] = side_he("הטמעת AI בארגון", "AI שעובד בארגון,<br>לא רק במצגת.",
                                         "מאסטרטגיה לשימוש בפועל,<br>עם צוות שבונה AI בייצור.",
                                         "mlaia.com/he/ai-adoption",
                                         rows(["ממפים איפה AI משתלם", "בוחרים את הכלים", "מדיניות שימוש ונתונים",
                                               "הדרכה לפי תפקיד", "skills ותהליכי עבודה לצוותים", "פיילוט, ומשם לייצור"]))

# AI engineer for organisations: English card, and a Hebrew (RTL) card for /he/ai-engineer/.
CARDS["og/ai-engineer.png"] = side("AI Engineer for Organisations", "An AI engineer,<br>without the hire.",
                                   "Embedded in your organisation, with a team of AI scientists behind them.",
                                   "mlaia.com/ai-engineer",
                                   rows(["Map and prioritise use cases", "A pilot that reaches production", "RAG, assistants and agents",
                                         "Forecasting and data models", "Usage policy and security", "Training and handover"]))
CARDS["og/ai-engineer-he.png"] = side_he("מהנדס AI לארגון", "מהנדס AI לארגון,<br>בלי חצי שנה של גיוס.",
                                         "משתלב אצלכם בארגון,<br>עם צוות מדעני AI מאחוריו.",
                                         "mlaia.com/he/ai-engineer",
                                         rows(["מיפוי ותעדוף מקרי שימוש", "פיילוט שמגיע לייצור", "RAG, עוזרים וסוכנים",
                                               "חיזוי ומודלים על הנתונים", "מדיניות שימוש ואבטחה", "הדרכה והעברת ידע"]))

# AI evaluation: English card, and a Hebrew (RTL) card for /he/ai-evaluation/.
CARDS["og/ai-evaluation.png"] = side("AI Evaluation", "Test your AI before<br>it goes live.",
                                     "And keep testing after: a test set from your own cases, a baseline, monitoring.",
                                     "mlaia.com/ai-evaluation",
                                     rows(["A test set from your own cases", "A baseline to beat", "The errors that matter",
                                           "Comparing models and prompts", "Assistants, agents and models", "Monitoring after launch"]))
CARDS["og/ai-evaluation-he.png"] = side_he("בדיקת AI", "בודקים את ה-AI<br>לפני שהוא עולה.",
                                           "וממשיכים לבדוק אחרי:<br>סט בדיקה, קו בסיס וניטור.",
                                           "mlaia.com/he/ai-evaluation",
                                           rows(["סט בדיקה מהמקרים שלכם", "קו בסיס שצריך לעבור", "הטעויות שחשובות",
                                                 "השוואת מודלים ופרומפטים", "עוזרים, סוכנים ומודלים", "ניטור אחרי ההשקה"]))

def render(name, page):
    out = os.path.join(ROOT, "assets", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={W},{H}", "--virtual-time-budget=8000", f"--screenshot={out}", "file://" + f.name],
                   check=True, capture_output=True)
    os.unlink(f.name)
    print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    only = set(sys.argv[1:])
    for name, page in CARDS.items():
        if not only or name in only:
            render(name, page)
