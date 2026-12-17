const $ = id => document.getElementById(id)
const objects = [
  ['03',571621,'98.4.60',500,[[33,42],[76,75]]],
  ['02',549719,'27.3.205',548,[[67,30],[59,68]]],
  ['01',543863,'12.183.8',387,[[46,34],[68,60]]]
]
const synth = window.speechSynthesis
let lang, t, item = 0, spot = 0, voice, reading
function stop(){
  if(reading) synth.cancel()
  reading = null
  $('voice').textContent = '▷ '+t[10]
}
function voices(){
  const code = lang.split('-')[0]
  const local = synth?.getVoices().filter(v=>v.localService && v.lang.split(/[-_]/)[0]===code) || []
  voice = code==='zh' ? local.find(v=> (lang==='zh-Hant'?/TW|HK|Hant/:/CN|SG|Hans/).test(v.lang)) : local[0]
  $('voice').hidden = !voice
}
if(synth) synth.addEventListener('voiceschanged',voices)
$('voice').onclick = ()=>{
  if(reading) return stop()
  reading = new SpeechSynthesisUtterance($('title').textContent+'。 '+$('details').querySelector('p').textContent)
  reading.voice = voice
  reading.lang = voice.lang
  const active = reading
  reading.onend = reading.onerror = ()=>{if(active===reading) stop()}
  $('voice').textContent = '◼ '+t[11]
  synth.speak(reading)
}
function show(n,point){
  stop()
  item=n
  spot=point
  const [file,id,num,width,positions]=objects[n]
  const [title,period,...notes]=t.slice(13+6*n,19+6*n)
  $('period').textContent=period
  $('title').textContent=$('art').alt=title
  $('photo').style.setProperty('--width',width+'px')
  $('art').src=file+'.jpg'
  $('met').href='https://www.metmuseum.org/art/collection/search/'+id
  $('met').textContent='The Met · '+num+' ↗'
  $('zoom').setAttribute('aria-label',t[12])
  Array.from($('objects').children).forEach((b,i)=>b.setAttribute('aria-pressed',i===n))
  const focused = document.activeElement.parentNode===$('details')
  $('details').replaceChildren()
  document.querySelectorAll('.pin').forEach((pin,i)=>{
    const b=document.createElement('button')
    const label=(i+1)+' · '+notes[2*i]
    pin.style.left=positions[i][0]+'%'
    pin.style.top=positions[i][1]+'%'
    pin.setAttribute('aria-label',label)
    b.textContent=label
    for(const el of [pin,b]){
      el.onclick=()=>show(n,i)
      el.setAttribute('aria-pressed',point===i)
    }
    $('details').append(b)
    if(point===i){
      const p=document.createElement('p')
      p.textContent=notes[2*i+1]
      $('details').append(p)
      if(focused)b.focus({preventScroll:true})
    }
  })
}
function change(code){
  lang=$('language').value=code
  t=translations[code].split('|')
  document.documentElement.lang=code
  document.documentElement.dir=code==='ar'?'rtl':'ltr'
  document.querySelectorAll('[data-t]').forEach(e=>e.textContent=t[e.dataset.t])
  $('objects').replaceChildren()
  objects.forEach(([file],i)=>{
    const b=document.createElement('button'), img=new Image()
    img.alt=b.title=t[13+i*6]
    img.src=file+'.jpg'
    b.append(img)
    b.onclick=()=>show(i,0)
    $('objects').append(b)
  })
  show(item,spot)
  voices()
}
$('language').onchange=e=>{
  change(e.target.value)
  try{localStorage.setItem('guideLang',lang)}catch{}
}
let preferred
try{preferred=localStorage.getItem('guideLang')}catch{}
change(Object.hasOwn(translations,preferred)?preferred:'en')
const modal=document.querySelector('dialog')
$('zoom').onclick=()=>{
  $('large').src=$('art').src
  modal.setAttribute('aria-label',$('large').alt=$('art').alt)
  modal.showModal()
  modal.scrollTo(0,0)
}
modal.onclick=()=>modal.close()
window.addEventListener('pagehide',stop)
