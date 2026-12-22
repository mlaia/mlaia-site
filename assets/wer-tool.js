/* Hebrew WER calculator: word and character error rate between a reference and a
   model transcript, computed entirely in the browser. Nothing is sent anywhere. */
(() => {
  const root = document.querySelector('[data-wer-tool]');
  if (!root) return;
  const he = document.documentElement.lang === 'he';
  const T = he ? {
    words: 'מילים', empty: 'הדביקו תמליל ייחוס ותמליל של המודל.', tooLong: 'הטקסט ארוך מדי לחישוב בדפדפן. עד {n} מילים בכל צד.',
    noRef: 'בתמליל הייחוס אין מילים אחרי הנרמול.', ok: 'מתוך {n} מילים בתמליל הייחוס.',
    sub: 'החלפה', del: 'השמטה', ins: 'הוספה'
  } : {
    words: 'words', empty: 'Paste a reference transcript and a model transcript.', tooLong: 'The text is too long to compute in the browser. Up to {n} words on each side.',
    noRef: 'The reference has no words after normalisation.', ok: 'Out of {n} reference words.',
    sub: 'substitution', del: 'deletion', ins: 'insertion'
  };
  const MAX_WORDS = 2500;
  const $ = (s) => root.querySelector(s);
  const ref = $('#wer-ref'), hyp = $('#wer-hyp');
  const opt = (id) => { const el = $('#' + id); return !!(el && el.checked); };

  const FINALS = { 'ך': 'כ', 'ם': 'מ', 'ן': 'נ', 'ף': 'פ', 'ץ': 'צ' };
  function normalise(text) {
    let s = text.normalize('NFC');
    if (opt('wer-niqqud')) s = s.replace(/[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g, '');
    if (opt('wer-punct')) {
      s = s.replace(/[\u05BE\-–—]/g, ' ');            // maqaf and dashes split words
      s = s.replace(/[\u05F3\u05F4'"`״׳]/g, '');       // geresh, gershayim, quotes
      s = s.replace(/[.,;:!?()[\]{}«»“”„‘’…\/\\]/g, ' ');
    }
    if (opt('wer-case')) s = s.toLowerCase();
    let words = s.split(/\s+/).filter(Boolean);
    if (opt('wer-finals')) words = words.map((w) => w.replace(/[ךםןףץ]/g, (c) => FINALS[c]));
    if (opt('wer-matres')) words = words.map((w) => w.length > 2 ? w[0] + w.slice(1, -1).replace(/[וי]/g, '') + w[w.length - 1] : w);
    return words;
  }

  // Levenshtein alignment over tokens; returns counts and the aligned pairs.
  function align(a, b, keepPath) {
    const n = a.length, m = b.length;
    if (!keepPath) {
      let prev = new Uint32Array(m + 1), cur = new Uint32Array(m + 1);
      for (let j = 0; j <= m; j++) prev[j] = j;
      for (let i = 1; i <= n; i++) {
        cur[0] = i;
        for (let j = 1; j <= m; j++) {
          const c = prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1);
          cur[j] = Math.min(c, prev[j] + 1, cur[j - 1] + 1);
        }
        [prev, cur] = [cur, prev];
      }
      return { dist: prev[m] };
    }
    const W = m + 1, D = new Uint32Array((n + 1) * W), op = new Uint8Array((n + 1) * W);
    for (let j = 0; j <= m; j++) { D[j] = j; op[j] = 3; }
    for (let i = 1; i <= n; i++) {
      D[i * W] = i; op[i * W] = 2;
      for (let j = 1; j <= m; j++) {
        const same = a[i - 1] === b[j - 1];
        let best = D[(i - 1) * W + j - 1] + (same ? 0 : 1), o = same ? 0 : 1;
        const del = D[(i - 1) * W + j] + 1, ins = D[i * W + j - 1] + 1;
        if (del < best) { best = del; o = 2; }
        if (ins < best) { best = ins; o = 3; }
        D[i * W + j] = best; op[i * W + j] = o;
      }
    }
    const path = []; let i = n, j = m, S = 0, Dl = 0, I = 0;
    while (i > 0 || j > 0) {
      const o = op[i * W + j];
      if (i > 0 && j > 0 && o <= 1) { path.push([o, a[i - 1], b[j - 1]]); if (o) S++; i--; j--; }
      else if (i > 0 && (o === 2 || j === 0)) { path.push([2, a[i - 1], '']); Dl++; i--; }
      else { path.push([3, '', b[j - 1]]); I++; j--; }
    }
    path.reverse();
    return { dist: D[n * W + m], S, D: Dl, I, path };
  }

  const pct = (x) => (x * 100).toLocaleString(he ? 'he-IL' : 'en-GB', { maximumFractionDigits: 1, minimumFractionDigits: 1 }) + '%';
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  function run() {
    const status = $('#wer-status'), out = $('#wer-align');
    const a = normalise(ref.value), b = normalise(hyp.value);
    const set = (id, v) => { $('#' + id).textContent = v; };
    ['wer-wer', 'wer-cer', 'wer-s', 'wer-d', 'wer-i', 'wer-n'].forEach((id) => set(id, '—'));
    out.innerHTML = '';
    if (!ref.value.trim() || !hyp.value.trim()) { status.textContent = T.empty; return; }
    if (!a.length) { status.textContent = T.noRef; return; }
    if (a.length > MAX_WORDS || b.length > MAX_WORDS) { status.textContent = T.tooLong.replace('{n}', MAX_WORDS.toLocaleString()); return; }
    const r = align(a, b, true);
    const ca = Array.from(a.join(' ')), cb = Array.from(b.join(' '));
    const c = align(ca, cb, false);
    set('wer-wer', pct(r.dist / a.length));
    set('wer-cer', pct(c.dist / Math.max(ca.length, 1)));
    set('wer-s', r.S); set('wer-d', r.D); set('wer-i', r.I); set('wer-n', a.length);
    status.textContent = T.ok.replace('{n}', a.length.toLocaleString());
    const cls = ['ok', 'sub', 'del', 'ins'], lab = ['', T.sub, T.del, T.ins];
    out.innerHTML = r.path.map(([o, x, y]) => {
      const t = lab[o] ? ` title="${lab[o]}"` : '';
      return `<span class="wer-pair wer-${cls[o]}"${t}><span>${esc(x) || '∅'}</span><span>${esc(y) || '∅'}</span></span>`;
    }).join(' ');
  }

  let timer;
  const later = () => { clearTimeout(timer); timer = setTimeout(run, 250); };
  root.addEventListener('input', later);
  root.addEventListener('change', run);
  const sample = $('#wer-sample');
  if (sample) sample.addEventListener('click', () => {
    ref.value = sample.dataset.ref; hyp.value = sample.dataset.hyp; run();
    if (window.gtag) window.gtag('event', 'tool_use', { tool: 'hebrew_wer', action: 'sample' });
  });
  const clear = $('#wer-clear');
  if (clear) clear.addEventListener('click', () => { ref.value = ''; hyp.value = ''; run(); ref.focus(); });
  let sent = false;
  root.addEventListener('input', () => {
    if (!sent && ref.value.trim() && hyp.value.trim() && window.gtag) { sent = true; window.gtag('event', 'tool_use', { tool: 'hebrew_wer', action: 'own_text' }); }
  });
  run();
})();
