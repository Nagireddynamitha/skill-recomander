let items = []

async function loadItems() {
  const res = await fetch('/api/items')
  items = await res.json()
  const container = document.getElementById('items')
  container.innerHTML = ''
  items.forEach(it => {
    const div = document.createElement('div')
    const cb = document.createElement('input')
    cb.type = 'checkbox'
    cb.id = 'item-' + it.id
    cb.dataset.id = it.id
    const label = document.createElement('label')
    label.htmlFor = cb.id
    label.textContent = `${it.title} (id: ${it.id})`
    div.appendChild(cb)
    div.appendChild(label)
    container.appendChild(div)
  })
}

async function getRecommendations() {
  const checked = Array.from(document.querySelectorAll('#items input:checked'))
    .map(n => parseInt(n.dataset.id))
  if (checked.length === 0) {
    alert('Select at least one liked item')
    return
  }
  const res = await fetch('/api/recommend', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({liked_item_ids: checked, n: 3})
  })
  if (!res.ok) {
    const err = await res.json()
    alert(err.error || 'Recommendation failed')
    return
  }
  const data = await res.json()
  const container = document.getElementById('recs')
  container.innerHTML = ''
  data.recommendations.forEach(it => {
    const div = document.createElement('div')
    div.textContent = `${it.title} (id: ${it.id})`
    container.appendChild(div)
  })
}

document.getElementById('recommend').addEventListener('click', getRecommendations)
window.addEventListener('load', loadItems)
