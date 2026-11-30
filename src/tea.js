// ================================================================ Khay pha trà (Vi 30/11): pick the tea, add honey / lime, see the cup change, then brew
const tst = document.createElement('style');
tst.textContent = `#teacup { position: absolute; left: 50%; bottom: 29.5%; width: 46%; aspect-ratio: 1.04; z-index: 8; pointer-events: none; opacity: 0; transform: translate(-50%, 12%) scale(.9); transition: opacity .3s, transform .35s cubic-bezier(.2,.8,.2,1); display: flex; align-items: center; justify-content: center; }
  #teacup.show { opacity: 1; transform: translate(-50%, 0); }
  #teacup::before { content: ''; position: absolute; inset: -14% -20%; border-radius: 50%; background: radial-gradient(closest-side, rgba(255,247,228,.85), rgba(255,247,228,.55) 60%, rgba(255,247,228,0)); }
  #teacup > img { position: relative; max-width: 100%; max-height: 100%; width: 100%; height: 100%; object-fit: contain; filter: drop-shadow(0 8px 10px rgba(60,35,20,.35)); transition: filter 1.2s; }
  #teacup > img.pop { animation: teapop .35s cubic-bezier(.2,1.5,.5,1); }
  @keyframes teapop { from { transform: scale(.86); } to { transform: none; } }
  #teacup i { position: absolute; width: 36%; bottom: -5%; opacity: 0; transform: scale(.5); transition: opacity .25s, transform .3s cubic-bezier(.2,1.5,.5,1); }
  #teacup i.on { opacity: 1; transform: none; } #teacup i img { width: 100%; display: block; filter: drop-shadow(0 4px 5px rgba(60,35,20,.35)); }
  #teacup i.honey { left: -22%; } #teacup i.lime { right: -19%; width: 30%; }
  #teaui .di { display: grid; grid-template-columns: repeat(5, 1fr); grid-auto-rows: 1fr; gap: .4em; overflow: hidden; }
  #teaui .di button { width: auto; min-width: 0; min-height: 0; padding: .2em; overflow: hidden; } #teaui .di img { height: 100%; }
  #teaui .di button.lock { opacity: .55; } #teaui .di button.lock img { filter: grayscale(1) opacity(.55); }
  #teaui .di button { position: relative; } #teaui .di button.lock::after { content: '🔒'; position: absolute; right: 4%; bottom: 3%; font-size: .75em; }
  #teaui .dh b.hint { font-weight: 600; opacity: .75; white-space: normal; line-height: 1.2; font-size: .92em; }
  #teaui .dt { align-items: center; gap: .6em; justify-content: center; min-height: 3em; }
  #teaui .dt > span { opacity: .7; font-size: .85em; }
  #teaui .dt button { flex: 0 1 auto; flex-direction: row; gap: .45em; padding: .3em .9em; opacity: 1; box-shadow: inset 0 0 0 1px rgba(120,90,60,.2); border-radius: 999px; }
  #teaui .dt button.on { box-shadow: inset 0 0 0 2px #d9a55a; }
  #teaui .dt.off { visibility: hidden; }`;
document.head.append(tst);
const tui = document.createElement('div'); tui.id = 'teaui'; tui.setAttribute('role', 'dialog'); tui.setAttribute('aria-label', 'Pha trà');
const tcup = document.createElement('div'); tcup.id = 'teacup'; tcup.innerHTML = `<img alt=""><i class="honey"><img src="${TEA_ADD.honey.img}" alt=""></i><i class="lime"><img src="${TEA_ADD.lime.img}" alt=""></i>`;
dcatch.after(tcup, tui);
let tPick = 'daisy', tAdds = [], tHint = '';
const teaPlain = k => k === 'sam' || k === 'cocoa';
function teaPreview(pop) {
  const im = tcup.firstElementChild, src = TEA_KINDS[tPick].top, plain = teaPlain(tPick);
  if (im.dataset.k !== tPick) { im.dataset.k = tPick; im.src = src; }
  im.style.filter = tPick === 'bpea' && tAdds.includes('lime') ? 'hue-rotate(55deg) saturate(1.2) drop-shadow(0 8px 10px rgba(60,35,20,.35))' : '';   // lime turns butterfly pea violet
  if (pop) { im.classList.remove('pop'); void im.offsetWidth; im.classList.add('pop'); }
  for (const a of ['honey', 'lime']) tcup.querySelector('i.' + a).classList.toggle('on', !plain && tAdds.includes(a));
}
function drawTea() {
  const keys = Object.keys(TEA_KINDS).filter(k => !TEA_KINDS[k].xmas || window.xmasView), T = TEA_KINDS[tPick];
  if (window.xmasView) keys.unshift(keys.pop());   // cocoa first at Christmas
  keys.sort((a, b) => !teaOpen(a) - !teaOpen(b));
  tui.innerHTML = `<div class="dh"><b class="${tHint ? 'hint' : ''}">${tHint || T.name}</b><button class="dx">${'Pha trà'}</button></div>
    <div class="di">${keys.map(k => `<button class="${k === tPick ? 'on' : ''}${teaOpen(k) ? '' : ' lock'}" data-k="${k}" aria-label="${TEA_KINDS[k].name}" title="${TEA_KINDS[k].name}"><img src="${TEA_KINDS[k].top}" alt=""></button>`).join('')}</div>
    <div class="dt${teaPlain(tPick) ? ' off' : ''}"><span>${'Thêm'}</span>${Object.entries(TEA_ADD).map(([a, x]) => `<button class="${tAdds.includes(a) ? 'on' : ''}" data-add="${a}"><img src="${x.img}" alt=""><span>${x.name}</span></button>`).join('')}</div>`;
  const row = tui.querySelector('.di');
  row.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    const k = b.dataset.k; if (!teaOpen(k)) { tHint = TEA_KINDS[k].hint; SFX.click(); drawTea(); return; }
    tHint = ''; tPick = k; SFX.water(); teaPreview(true); drawTea();
  }));
  tui.querySelectorAll('[data-add]').forEach(b => b.addEventListener('click', () => {
    const a = b.dataset.add; tAdds = tAdds.includes(a) ? tAdds.filter(x => x !== a) : [...tAdds, a];
    tHint = ''; SFX.click(); if (a === 'lime' && tPick === 'bpea' && tAdds.includes('lime')) { SFX.sparkle(); tHint = 'Vắt chút chanh, trà đậu biếc chuyển sang tím 💜'; } teaPreview(); drawTea();
  }));
  tui.querySelector('.dx').addEventListener('click', () => { closeTea(true); brewTea(tPick, teaPlain(tPick) ? [] : tAdds.slice()); });
}
function openTea() {
  tPick = teaKind(); if (!teaOpen(tPick)) tPick = 'daisy'; tAdds = teaAdds(tPick); tHint = '';
  teaPreview(); drawTea();
  [tui, tcup, dcatch].forEach(el => el.classList.add('show')); stage.classList.add('decoing'); SFX.paper();
}
function closeTea(quiet) {
  if (!tui.classList.contains('show')) return;
  [tui, tcup, dcatch].forEach(el => el.classList.remove('show')); stage.classList.remove('decoing'); if (quiet !== true) SFX.paper();
}
tui.addEventListener('click', e => e.stopPropagation());
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeTea(); });
const _outsideOpenT = outsideOpen; outsideOpen = function () { return _outsideOpenT() || tui.classList.contains('show'); };
applyTea();
