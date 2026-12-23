// The home page: a pen that writes the sheet and the name, and four rules shown in motion.
// Everything here is finished in the HTML already. This file hides it and plays it back.
import { animate, createTimeline } from './vendor/anime-timeline.js'

const still = matchMedia('(prefers-reduced-motion: reduce)')
const clamp = (value, low, high) => Math.min(Math.max(value, low), high)

/** Call once, the first time enough of the element is on screen. */
function whenSeen(element, share, act) {
  const observer = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return
    observer.disconnect()
    act()
  }, { threshold: share })
  observer.observe(element)
}

// --- a pen and its path ----------------------------------------------------

/**
 * Collects strokes and the travel between them on one timeline. The pen's place is worked
 * out from the time alone, so any moment can be shown: playing, dragging or going back.
 */
class Script {
  constructor(pen, tilt) {
    Object.assign(this, { pen, tilt, moves: [], time: 0 })
    this.timeline = createTimeline({ autoplay: false, defaults: { ease: 'linear' } })
  }

  /** Lift the pen and carry it to a point { x, y, turn }. */
  travel(to, wait = 0) {
    const from = this.at ?? { ...to, x: to.x + 160, y: to.y + 120 }
    const far = Math.hypot(to.x - from.x, to.y - from.y)
    const time = clamp(60 + far * .42, 70, 250)
    this.moves.push({ start: this.time, end: this.time + time, point: u => {
      const eased = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2
      const mix = key => from[key] + (to[key] - from[key]) * eased
      return { x: mix('x'), y: mix('y') - Math.sin(Math.PI * u) * Math.min(26, far * .22), turn: mix('turn') }
    } })
    this.time += time + wait
    this.at = to
  }

  /** Draw a stroke. point(u) says where the nib is after the share u of it. */
  stroke(time, point, colour) {
    this.moves.push({ start: this.time, end: this.time + time, point, colour })
    this.time += time
    this.at = point(1)
  }

  show(time, rest) {
    this.timeline.seek(time)
    const now = this.moves.findLast(move => move.start <= time)
    const drawing = now && time > 0 && time !== rest && time < this.moves.at(-1).end
    this.pen.style.visibility = drawing ? 'visible' : 'hidden'
    if (!drawing) return
    const { x, y, turn } = now.point(clamp((time - now.start) / (now.end - now.start), 0, 1))
    this.pen.style.transform = `translate(${x}px, ${y}px) rotate(${this.tilt + turn * .5}deg)`
    if (now.colour) this.pen.style.setProperty('--wet', now.colour)
  }
}

// --- the sheet -------------------------------------------------------------

const sheet = document.getElementById('sheet')

/** Place a point given inside an element on the sheet, through the slant of a note. */
function onSheet(element, x, y) {
  let turn = 0
  for (let el = element; el !== sheet; el = el.offsetParent) {
    const slant = parseFloat(getComputedStyle(el).rotate) || 0
    if (slant) { // notes turn around their lower start corner
      const angle = slant * Math.PI / 180, down = y - el.offsetHeight
      ;[x, y] = [x * Math.cos(angle) - down * Math.sin(angle), el.offsetHeight + x * Math.sin(angle) + down * Math.cos(angle)]
      turn += slant
    }
    x += el.offsetLeft + el.clientLeft
    y += el.offsetTop + el.clientTop
  }
  return { x, y, turn }
}

function writeSheet() {
  const script = new Script(sheet.querySelector('.pen'), 44)
  const { timeline } = script
  const matn = sheet.querySelector('.matn')
  const frame = matn.querySelectorAll('.frame rect')
  const lines = [...matn.querySelectorAll('.line')]

  const write = (ink, pace, colour) => {
    const wide = ink.offsetWidth, base = ink.offsetHeight * (colour ? .8 : .69)
    const place = u => {
      const nib = onSheet(ink, wide * u, base)
      nib.y -= Math.abs(Math.sin(u * ink.textContent.length * 1.9)) * 4 // up and down, letter by letter
      return nib
    }
    const indent = ink.textContent.search(/\S/) / ink.textContent.length
    script.travel(onSheet(ink, wide * indent, base))
    const time = clamp(ink.textContent.trim().length * pace, 50, 400)
    timeline.add(ink, { '--w': [`${wide * indent}px`, `${wide + 40}px`], duration: time * (wide * (1 - indent) + 40) / (wide * (1 - indent)) }, script.time)
    script.stroke(time, u => place(indent + (1 - indent) * u), colour ?? 'var(--ink)')
  }

  // 1. All lines are pressed into the paper at once, as a ruling board did it.
  timeline.add(matn, { '--ruled': [0, 1], duration: 420, ease: 'out(3)' }, 0)
  script.time = 260

  // 2. The text, in black.
  for (const line of lines) write(line.querySelector('.old .ink, .same .ink'), 9)

  // 3. The frame, while the pen moves on.
  timeline.add(frame[0], { '--d': [1, 0], duration: 1000, ease: 'inOut(2)' }, script.time - 200)
  timeline.add(frame[1], { '--d': [1, 0], duration: 1000, ease: 'inOut(2)' }, script.time)

  // 4. For each flaw a red number at the line, then the note in the margin.
  for (const note of sheet.querySelectorAll('.notes li')) {
    const number = matn.querySelector(`.old sup[data-of="${note.dataset.note}"]`)
    script.travel(onSheet(number, 4, number.offsetHeight * .8))
    timeline.add(number, { opacity: [0, 1], scale: [.3, 1], duration: 160, ease: 'out(3)' }, script.time)
    script.stroke(110, u => onSheet(number, 4 + 5 * u, number.offsetHeight * (.35 + .45 * u)), 'var(--rubric)')
    timeline.add(note, { '--n': [0, 1], duration: 120 }, script.time + 120)
    for (const ink of note.querySelectorAll('.ink')) write(ink, 11, ink.matches('.ink:first-child') ? 'var(--rubric)' : 'var(--ink)')
  }
  script.travel({ x: script.at.x + 220, y: script.at.y + 60, turn: 0 }, 60)
  const written = script.time

  // 5. The notes are applied: strike out, then write the better line.
  script.at = { x: matn.offsetLeft + matn.offsetWidth + 60, y: matn.offsetTop + 30, turn: 0 }
  for (const line of lines.filter(line => line.querySelector('.new'))) {
    const old = line.querySelector('.old'), better = line.querySelector('.new')
    const ink = old.firstElementChild, wide = ink.offsetWidth, middle = old.offsetHeight * .52
    const indent = ink.textContent.search(/\S/) / ink.textContent.length
    old.style.setProperty('--indent', `${wide * indent}px`)
    script.travel(onSheet(old, wide * indent, middle))
    timeline.add(old, { '--strike': [0, 1], duration: 110 }, script.time)
    script.stroke(110, u => onSheet(old, wide * (indent + (1 - indent) * u), middle), 'var(--rubric)')
    timeline.add(old, { opacity: [1, 0], duration: 110 }, script.time)
    write(better.querySelector('.ink'), 9, 'var(--rubric)')
    const number = better.querySelector('sup')
    if (number) timeline.add(number, { opacity: [0, 1], duration: 90 }, script.time)
  }
  script.travel({ x: script.at.x + 220, y: script.at.y + 60, turn: 0 }, 120)
  return { script, written, whole: script.time }
}

async function startSheet() {
  await Promise.race([document.fonts.ready, new Promise(done => setTimeout(done, 1500))])
  const controls = sheet.querySelector('.controls')
  const play = controls.querySelector('.play'), apply = controls.querySelector('.apply'), moment = controls.querySelector('input')
  let scene, running
  const head = { time: 0 }

  function show(time) {
    head.time = time
    scene.script.show(time, scene.written)
    const corrected = time > scene.written
    sheet.classList.toggle('corrected', corrected)
    apply.textContent = corrected ? 'Take them back' : 'Apply the notes'
    moment.value = Math.round(time / scene.whole * 1000)
    moment.setAttribute('aria-valuetext', `${(time / 1000).toFixed(1)} of ${(scene.whole / 1000).toFixed(1)} seconds`)
  }
  function halt() {
    running?.pause()
    running = null
    play.textContent = head.time >= scene.written ? 'Write it again' : 'Go on'
  }
  /** Run from this moment to another one, in either direction. A new call takes over from here. */
  function run(to, speed = 1) {
    running?.pause()
    if (still.matches) { show(to); return halt() }
    play.textContent = 'Pause'
    running = animate(head, { time: to, duration: Math.max(1, Math.abs(to - head.time) / speed), ease: 'linear', onUpdate: () => show(head.time), onComplete: halt })
  }
  function build() {
    const share = scene ? head.time / scene.whole : 0
    scene?.script.timeline.revert()
    scene = writeSheet()
    show(share * scene.whole)
  }

  sheet.classList.add('live')
  build()
  controls.hidden = false
  play.addEventListener('click', () => {
    if (running) return halt()
    if (head.time >= scene.written) show(0)
    run(scene.written)
  })
  apply.addEventListener('click', () => {
    if (head.time > scene.written) return run(scene.written, 3)
    if (head.time < scene.written) show(scene.written)
    run(scene.whole)
  })
  moment.addEventListener('input', () => { halt(); show(moment.value / 1000 * scene.whole); halt() })
  // Pressing the sheet itself finishes the writing at once.
  sheet.addEventListener('click', event => {
    if (running && head.time < scene.written && !event.target.closest('.controls')) { show(scene.written); halt() }
  })

  const choose = () => { play.hidden = moment.hidden = still.matches }
  choose()
  let wide = sheet.clientWidth
  new ResizeObserver(() => {
    if (sheet.clientWidth === wide) return
    wide = sheet.clientWidth
    const was = running && (head.time > scene.written ? 'whole' : 'written')
    running?.pause()
    build()
    was ? run(scene[was]) : halt()
  }).observe(sheet)

  sheet.classList.remove('blank')
  const back = performance.getEntriesByType('navigation')[0]?.type === 'back_forward'
  if (still.matches || back) { show(scene.written); halt() }
  else whenSeen(sheet, .3, () => { if (!running && head.time === 0) run(scene.written) })
  still.addEventListener('change', () => { choose(); show(scene.written); halt() })
  sheet.show = share => { halt(); show(share * scene.whole); halt() } // for looking at one moment: sheet.show(.4)
}

// --- the name --------------------------------------------------------------

function startName() {
  const box = document.querySelector('.written'), word = box.querySelector('.word'), again = document.querySelector('.origin .act')
  if (still.matches) return
  const letters = word.querySelector('.word > path')
  let running

  function run() {
    running?.pause()
    const scale = word.clientWidth / word.viewBox.baseVal.width, from = word.viewBox.baseVal
    const script = new Script(box.querySelector('.pen'), 52)
    for (const path of word.querySelectorAll('mask path')) {
      const long = path.getTotalLength()
      const place = u => {
        const point = path.getPointAtLength(long * u)
        return { x: word.offsetLeft + (point.x - from.x) * scale, y: word.offsetTop + (point.y - from.y) * scale, turn: 0 }
      }
      script.travel(place(0))
      const time = clamp(long * .85, 70, 1200)
      script.timeline.add(path, { '--d': [1, 0], duration: time, ease: 'linear' }, script.time)
      script.stroke(time, place, 'var(--rubric)')
    }
    script.travel({ x: script.at.x - 40, y: script.at.y + 200, turn: 0 })
    letters.setAttribute('mask', 'url(#pen-path)')
    script.show(0)
    const head = { time: 0 }
    running = animate(head, { time: script.time, duration: script.time, ease: 'linear', onUpdate: () => script.show(head.time), onComplete: () => letters.removeAttribute('mask') })
  }
  again.hidden = false
  again.addEventListener('click', run)
  whenSeen(word, .6, run)
}

// --- four rules ------------------------------------------------------------

const demo = name => {
  const root = document.querySelector(`[data-demo=${name}]`)
  return { root, button: root.querySelector('.act'), stages: [...root.querySelectorAll('.stage')] }
}
/** Press the button by itself at these times, once, when the pair comes into view. */
function start({ root, button }, press, times) {
  button.hidden = false
  let played = []
  button.addEventListener('click', () => { played.forEach(clearTimeout); played = []; press() })
  if (!still.matches) whenSeen(root.querySelector('.pair'), .7, () => { played = times.map(time => setTimeout(press, time)) })
}

function interrupt() {
  if (still.matches) return
  const pair = demo('interrupt')
  const sides = pair.stages.map(stage => ({ drawer: stage.querySelector('.drawer'), rail: stage.querySelector('.rail'), line: stage.querySelector('polyline'), points: [] }))
  let open = false, began = 0, drawing = false, last = 0

  function record(now) {
    const time = now - began
    for (const { drawer, rail, line, points } of sides) {
      const at = (drawer.getBoundingClientRect().left - rail.getBoundingClientRect().left) / (rail.clientWidth - drawer.offsetWidth)
      points.push([time, 84 - 78 * at])
      const wide = Math.max(2600, time)
      line.setAttribute('points', points.map(([t, y]) => `${(t / wide * 300).toFixed(1)},${y.toFixed(1)}`).join(' '))
    }
    drawing = now - last < 1100
    if (drawing) requestAnimationFrame(record)
  }
  start(pair, () => {
    open = !open
    last = performance.now()
    if (!drawing) { began = last; drawing = true; sides.forEach(side => { side.points = [] }); requestAnimationFrame(record) }
    for (const { drawer } of sides) { drawer.classList.toggle('open', open); drawer.classList.add('moved') }
  }, [100, 520, 880, 1300])
}

function latest() {
  if (still.matches) return
  const pair = demo('latest')
  const LEFT = 320, FIRST_BACK = 2100, SECOND_BACK = 1300 // milliseconds, three times slower than life
  const head = { time: 0 }
  let running
  function show(time) {
    pair.stages.forEach((stage, kept) => {
      const [first, second] = stage.querySelectorAll('.lane i')
      first.style.scale = `${clamp(time / FIRST_BACK, 0, kept ? LEFT / FIRST_BACK : 1)} 1`
      second.style.scale = `${clamp((time - LEFT) / (SECOND_BACK - LEFT), 0, 1)} 1`
      stage.querySelector('.ask').textContent = time < LEFT ? 'mus' : 'muscat'
      const late = !kept && time >= FIRST_BACK
      stage.querySelector('.answer').textContent = late ? 'Musandam, Muscat, Mussanah' : time >= SECOND_BACK ? 'Muscat' : '…'
      stage.classList.toggle('late', late)
    })
  }
  start(pair, () => {
    running?.pause()
    head.time = 0
    running = animate(head, { time: FIRST_BACK, duration: FIRST_BACK, ease: 'linear', onUpdate: () => show(head.time), onComplete: () => show(FIRST_BACK) })
  }, [200])
}

function bold() {
  const pair = demo('bold')
  const rows = pair.stages.map(stage => stage.querySelector('.row'))
  let chosen = 0
  document.fonts.ready.then(() => rows.forEach(row => { // red marks where each label stands when none is bold
    const tabs = [...row.children]
    tabs[0].classList.remove('on')
    const marks = tabs.map(tab => tab.offsetLeft)
    tabs[0].classList.add('on')
    marks.forEach(left => { const mark = document.createElement('i'); mark.style.left = `${left}px`; row.append(mark) })
  }))
  start(pair, () => {
    chosen = (chosen + 1) % 3
    for (const row of rows) row.querySelectorAll('span').forEach((tab, i) => tab.classList.toggle('on', i === chosen))
  }, [500, 1300, 2100])
}

function mirror() {
  const pair = demo('mirror')
  start(pair, () => pair.stages.forEach(stage => stage.querySelector('.side').classList.toggle('open')), [400, 1700])
}

// --- the test: each point travels from the score without to the score with ---

function results() {
  if (still.matches) return
  const table = document.querySelector('.results table')
  const rows = [...table.querySelectorAll('.plot')]
  whenSeen(table, .5, () => rows.forEach((row, i) => {
    const time = { duration: 700, delay: i * 70, easing: 'cubic-bezier(.2, 0, .38, .9)', fill: 'backwards' }
    row.querySelector('.with').animate({ insetInlineStart: [row.style.getPropertyValue('--from'), row.style.getPropertyValue('--to')] }, time)
    row.querySelector('.gain').animate({ scale: ['0 1', '1 1'] }, time)
  }))
}

startSheet()
startName()
interrupt()
latest()
bold()
mirror()
results()
