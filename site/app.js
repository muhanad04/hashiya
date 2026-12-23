// Copy buttons. The label changes in place and a status line tells screen readers.
const status = Object.assign(document.createElement('p'), { role: 'status', className: 'skip' })
document.body.append(status)

for (const button of document.querySelectorAll('.copy')) {
  let timer
  button.addEventListener('click', async () => {
    try {
      const file = button.dataset.copyFrom
      const text = file
        ? await fetch(file, { signal: AbortSignal.timeout(8000) }).then(r => r.ok ? r.text() : Promise.reject(r.status))
        : document.getElementById(button.dataset.copy).textContent
      await navigator.clipboard.writeText(text)
      button.classList.add('done')
      status.textContent = 'Copied'
      clearTimeout(timer)
      timer = setTimeout(() => { button.classList.remove('done'); status.textContent = '' }, 2000)
    } catch {
      status.textContent = 'Could not copy. Select the text and copy it yourself.'
      status.className = 'copy-error'
      button.after(status)
    }
  })
}

// The list of files is already on the page. Searching only hides what does not match.
const box = document.getElementById('q')
if (box) {
  const count = document.getElementById('count')
  const fold = text => text.toLowerCase().normalize('NFKD').replace(/\p{M}/gu, '')
  const files = [...document.querySelectorAll('.file')].map(item => ({
    item,
    text: fold(item.querySelector('.name').textContent + ' ' + item.querySelector('p').textContent),
    rules: [...item.querySelectorAll('.hits li')].map(rule => ({ rule, text: fold(rule.textContent) })),
  }))

  const search = () => {
    const words = fold(box.value).split(/\s+/).filter(Boolean)
    let found = 0, inFiles = 0
    for (const { item, text, rules } of files) {
      let hits = 0
      for (const { rule, text: own } of rules) {
        rule.hidden = !words.length || !words.every(w => own.includes(w))
        if (!rule.hidden) hits++
      }
      item.hidden = words.length > 0 && !hits && !words.every(w => text.includes(w))
      found += hits
      if (!item.hidden) inFiles++
    }
    for (const group of document.querySelectorAll('.group')) group.hidden = !group.querySelector('.file:not([hidden])')
    count.textContent = !words.length ? ''
      : inFiles ? `${found} ${found === 1 ? 'rule' : 'rules'}, ${inFiles} ${inFiles === 1 ? 'file' : 'files'}`
      : `Nothing matches “${box.value.trim()}”. Try one shorter word.`
    history.replaceState(null, '', words.length ? `?q=${encodeURIComponent(box.value.trim())}${location.hash}` : location.pathname + location.hash)
  }

  box.value = new URLSearchParams(location.search).get('q') ?? ''
  if (box.value) search()
  box.addEventListener('input', search)
}

// On a phone the list of files starts closed.
const all = document.querySelector('.files details')
if (all && matchMedia('(max-width: 61.99rem)').matches) all.open = false

// A note and the line it corrects light up together.
for (const el of document.querySelectorAll('.sheet [data-note]')) {
  const pair = document.querySelectorAll(`.sheet [data-note="${el.dataset.note}"]`)
  const light = on => () => pair.forEach(p => p.classList.toggle('lit', on))
  el.addEventListener('pointerenter', light(true))
  el.addEventListener('pointerleave', light(false))
  el.addEventListener('focusin', light(true))
  el.addEventListener('focusout', light(false))
}
