/* node check_page.js <page.html> [width=1280]
   Opens the page in a light and in a dark viewer. Measures every text against what lies behind it, finds sideways
   scrolling, and says how much of each section is empty. Needs Playwright with Chromium.
   Exit code 1 means weak text, a script error or sideways scrolling. Empty space is a report, not a failure. */
const path = require('path')
const { chromium } = require('playwright')

const [file, width = '1280'] = process.argv.slice(2)
if (!file) { console.error('Usage: node check_page.js <page.html> [width]'); process.exit(2) }

function measure() {
  const nums = s => (s.match(/[\d.]+/g) || [0, 0, 0, 0]).map(Number)
  const alpha = c => (c[3] === undefined ? 1 : c[3])
  const lum = c => {
    const [r, g, b] = c.slice(0, 3).map(v => (v / 255 <= 0.03928 ? v / 255 / 12.92 : ((v / 255 + 0.055) / 1.055) ** 2.4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
  }
  const typed = e => e.matches('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color]),textarea')
  const weak = new Set()
  let texts = 0, onPictures = 0
  for (const e of document.body.querySelectorAll('*')) {
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || (typed(e) && (e.value || e.placeholder))
    if (!own || !e.getClientRects().length || e.closest('script,style,svg,noscript')) continue
    const s = getComputedStyle(e)
    if (s.visibility === 'hidden' || +s.opacity < 0.5 || e.disabled) continue
    let ground = null, picture = false
    for (let a = e; a && !ground && !picture; a = a.parentElement) {
      for (const part of [null, '::before', '::after']) {
        const k = getComputedStyle(a, part)
        if (part) {
          const covers = parseFloat(k.width) >= a.clientWidth * 0.8 && parseFloat(k.height) >= a.clientHeight * 0.8
          if (k.content === 'none' || k.position !== 'absolute' || +k.zIndex >= 0 || !covers) continue
        }
        const solid = alpha(nums(k.backgroundColor)) > 0.9
        const texture = solid && /^url\(/.test(k.backgroundImage) && /^repeat/.test(k.backgroundRepeat) && k.backgroundSize !== 'cover'
        if (k.backgroundImage !== 'none' && !texture) picture = true
        else if (solid) ground = nums(k.backgroundColor)
      }
    }
    if (picture) { onPictures++; continue }
    texts++
    const color = nums(typed(e) && !e.value ? getComputedStyle(e, '::placeholder').color : s.color)
    const [a, b] = [lum(color), lum(ground || [255, 255, 255])]
    const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)
    const size = parseFloat(s.fontSize), big = size >= 24 || (size >= 18.6 && +s.fontWeight >= 700)
    if (ratio < (big ? 3 : 4.5)) weak.add(`${ratio.toFixed(1)} "${(e.value || e.placeholder || e.textContent).trim().slice(0, 40)}"`)
  }
  const sections = [...document.querySelectorAll('section')].filter(s => !s.parentElement.closest('section') && s.offsetHeight > 150).map(s => {
    const box = s.getBoundingClientRect(), cell = 16
    const cols = Math.ceil(box.width / cell), rows = Math.ceil(box.height / cell), hit = new Uint8Array(cols * rows)
    const fill = r => {
      for (let y = Math.max(0, Math.floor((r.top - box.top) / cell)); y < Math.min(rows, (r.bottom - box.top) / cell); y++)
        for (let x = Math.max(0, Math.floor((r.left - box.left) / cell)); x < Math.min(cols, (r.right - box.left) / cell); x++) hit[y * cols + x] = 1
    }
    for (const e of s.querySelectorAll('img,video,canvas,svg,button,input,textarea,select')) fill(e.getBoundingClientRect())
    const walk = document.createTreeWalker(s, NodeFilter.SHOW_TEXT)
    while (walk.nextNode()) if (walk.currentNode.textContent.trim()) {
      const range = document.createRange(); range.selectNodeContents(walk.currentNode)
      for (const r of range.getClientRects()) fill(r)
    }
    const name = s.id || (s.querySelector('h1,h2,h3') || s).textContent.trim().slice(0, 30)
    return { name, height: Math.round(box.height), empty: Math.round(100 * (1 - hit.reduce((a, b) => a + b, 0) / hit.length)) }
  })
  return { texts, onPictures, weak: [...weak], sections, wide: document.documentElement.scrollWidth, height: document.body.scrollHeight }
}

;(async () => {
  const browser = await chromium.launch()
  let failed = false
  for (const viewer of ['light', 'dark']) {
    const page = await browser.newPage({ viewport: { width: +width, height: 900 }, colorScheme: viewer })
    page.on('pageerror', e => { failed = true; console.log('script error:', e.message) })
    await page.goto('file://' + path.resolve(file))
    await page.evaluate(v => { document.documentElement.dataset.theme = v }, viewer)
    await page.waitForTimeout(900)
    const r = await page.evaluate(measure)
    console.log(`${viewer} viewer, ${width}px: ${r.texts} texts measured, ${r.weak.length} too weak, ${r.onPictures} on pictures or gradients (look at those yourself)`)
    r.weak.slice(0, 25).forEach(w => console.log('   weak', w))
    if (r.wide > +width) console.log(`   scrolls sideways: the page is ${r.wide}px wide`)
    if (viewer === 'light') {
      console.log(`   page height ${r.height}px; share of each section that holds nothing:`)
      r.sections.forEach(s => console.log(`   ${String(s.empty).padStart(3)}% empty  ${s.height}px  ${s.name}`))
    }
    failed = failed || r.weak.length > 0 || r.wide > +width
  }
  await browser.close()
  process.exit(failed ? 1 : 0)
})()
