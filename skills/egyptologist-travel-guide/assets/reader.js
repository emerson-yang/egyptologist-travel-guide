(() => {
  const reports = JSON.parse(document.getElementById('translations').textContent);
  const one = (selector, parent = document) => parent.querySelector(selector);
  const all = (selector, parent = document) => [...parent.querySelectorAll(selector)];
  const put = (selector, value, parent) => { one(selector, parent).textContent = value; };
  const select = one('#language'), note = one('#speech-status');
  const synth = window.speechSynthesis;
  let current = reports[0], active;
  function stop() {
    if (active && synth) synth.cancel();
    active = null;
    note.textContent = '';
  }
  function speak() {
    stop();
    const {tag, ui} = current;
    const key = tag.toLowerCase();
    const voices = synth ? synth.getVoices().filter(v => v.localService) : [];
    const voice = voices.find(v => v.lang.toLowerCase() === key) ||
      voices.find(v => v.lang.toLowerCase().split('-')[0] === key.split('-')[0]);
    if (!voice || !window.SpeechSynthesisUtterance) {
      note.textContent = ui.unavailable;
      return;
    }
    const region = all('article').find(item => '#' + item.id === location.hash);
    const words = region ? ['h2','b','.pair p'].map(q => one(q, region).textContent)
                         : ['header h1','header p','header p.muted'].map(q => one(q).textContent);
    const utterance = new SpeechSynthesisUtterance(words.join('. '));
    utterance.lang = voice.lang;
    utterance.voice = voice;
    utterance.onerror = () => { if (active === utterance) note.textContent = ui.unavailable; };
    active = utterance;
    synth.speak(utterance);
  }
  const updateLinks = (el, items) => all('a', el).forEach((link, i) => {
    link.textContent = items[i].title;
  });
  function switchTo(n) {
    stop();
    current = reports[n];
    const {tag, ui, data, dir} = current;
    document.documentElement.lang = tag;
    document.documentElement.dir = dir;
    document.title = data.title;
    put('header small', ui.brand);
    put('h1', data.title);
    put('header b', data.version);
    all('header p').forEach((p,i) => p.textContent = [data.summary, data.limits, ui.hint][i]);
    for (const key of ['plus','minus','reset','labels','prev','next','speak','stop']) {
      put('#'+key, ui[key]);
    }
    one('#choose').setAttribute('aria-label', ui.choose);
    select.setAttribute('aria-label', ui.language);
    put('main > p.muted', ui.guide);
    one('#canvas img').alt = ui.photo;
    const [index, context] = all('section.note');
    put('h2', ui.coverage, index);
    put('p', ui.caution, index);
    put('h2', ui.sources, context);
    put('p', data.background || '', context);
    updateLinks(context, data.sources || []);
    put('footer', ui.date + ' · ' + data.date + ' · ' + ui.sound);
    const nav = all('nav a'), hotspots = all('.hot');
    all('article').forEach((el,i) => {
      const r = data.regions[i];
      one('h2',el).lastChild.textContent = ' · ' + r.title;
      put('b', r.status, el);
      one('img',el).alt = ui.crop + ' · ' + r.title;
      put('.pair p', r.text, el);
      put('.pair .muted', r.direction || ui.direction, el);
      put('summary', ui.details, el);
      put('details p', r.evidence || ui.evidence, el);
      updateLinks(one('details',el), r.sources || []);
      nav[i].lastChild.textContent = ' ' + r.title + ' · ' + r.status;
      hotspots[i].setAttribute('aria-label', r.title);
    });
  }
  reports.forEach((r, i) => select.add(new Option(r.ui.languageName || r.tag, i)));
  select.hidden = reports.length === 1;
  select.onchange = () => switchTo(select.selectedIndex);
  one('#speak').onclick = speak;
  one('#stop').onclick = stop;
  window.addEventListener('hashchange', stop);
  window.addEventListener('pagehide', stop);
  one('#reader').hidden = false;
})();
