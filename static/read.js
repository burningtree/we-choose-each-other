const $ = selector => document.querySelector(selector)
const menu = $('details'), bar = $('header'), dialog = $('dialog')
const anchors = [...document.querySelectorAll('main [id]')]
function update() {
  const y = Math.max(0, window.scrollY)
  bar.classList.toggle('scrolled', y > 35)
  $('.progress').style.transform = 'scaleX(' + y/(document.documentElement.scrollHeight - innerHeight) + ')'
}
addEventListener('scroll', update, {passive:true})
addEventListener('resize', update)
update()
menu.addEventListener('toggle', () => {
  if (!menu.open) return
  const current = anchors.filter(el => el.getBoundingClientRect().top < innerHeight*.43).pop()
  menu.querySelectorAll('a').forEach(el => el.hash = current && current.id !== 'cover' ? current.id : '')
})
document.addEventListener('click',e=>{ if(!menu.contains(e.target)) menu.open=false })
document.addEventListener('keydown',e=>{
  if(e.key==='Escape' && menu.open){ menu.open=false; $('summary').focus() }
})
document.addEventListener('focusin',e=>{ if(!menu.contains(e.target)) menu.open=false })
const url = location.href.split(/[?#]/)[0]
const offline = location.protocol === 'file:'
$('#link').hidden = offline
function manifesto() {
  return [document.title, $('.coverText p').innerText.replaceAll('\n',' '), ...Array.from(document.querySelectorAll('article p, article h2, blockquote'), el=>el.textContent)].join('\n\n')
}
$('#email').href='mailto:?subject='+encodeURIComponent(document.title)+'&body='+encodeURIComponent(offline ? manifesto() : $('meta[name=description]').content+'\n\n'+url)
document.querySelectorAll('.shareBtn').forEach(el=>el.addEventListener('click',()=>{
  $('dialog label').hidden=true
  dialog.showModal()
}))
$('.close').onclick=()=>dialog.close()
dialog.addEventListener('click', e=>{
  const r=dialog.getBoundingClientRect()
  if(e.target===dialog && (e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom))dialog.close()
})
$('#paper').onclick=()=>{dialog.close();window.print()}
for(const b of [$('#link'),$('#text')]){
  const label=b.querySelector('span'), base=label.innerText
  let timer
  b.onclick=async()=>{
    const content=b.id==='link'?url:manifesto()
    $('dialog label').hidden=true
    try{
      await navigator.clipboard.writeText(content)
      label.innerText=b.dataset.done
      $('[role=status]').textContent=b.dataset.done
      clearTimeout(timer)
      timer=setTimeout(()=>{label.innerText=base;$('[role=status]').textContent=''},2200)
    }catch{
      $('dialog label').hidden=false
      $('textarea').value=content
      $('textarea').select()
    }
  }
}
