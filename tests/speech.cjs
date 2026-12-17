// Exercise the real offline page with a controlled voice inventory, without playing audio.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_PATH});
  try {
    const page = await browser.newPage({offline:true});
    await page.addInitScript(() => {
      window.events = [];
      window.SpeechSynthesisUtterance = class { constructor(text) {this.text = text;} };
      Object.defineProperty(window,'speechSynthesis',{value:{
        getVoices:()=>[{localService:false,lang:'fr'}, {localService:true,lang:'en-US'}],
        speak: u=>window.events.push(u.text), cancel:()=>window.events.push('cancel')
      }});
    });
    await page.goto(pathToFileURL('dist/demo/multilingual.html').href);
    await page.click('#speak');
    assert.match(await page.evaluate(()=>window.events[0]),/Interactive guide/);
    await page.click('#stop');
    assert.equal(await page.evaluate(()=>window.events[1]),'cancel');
    await page.click('nav a[href="#B"]');
    await page.click('#speak');
    assert.match(await page.evaluate(()=>window.events.at(-1)),/Green triangle/);
    await page.selectOption('#language',{label:'Français'});
    const count = await page.evaluate(()=>window.events.length);
    await page.click('#speak');
    assert.match(await page.textContent('#speech-status'),/Aucune voix locale/);
    assert.equal(await page.evaluate(()=>window.events.length),count);
    console.log('Local voice routing, stop, selection, remote-only fallback passed.');
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode=1; });
