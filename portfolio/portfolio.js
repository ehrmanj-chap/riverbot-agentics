const grid = document.querySelector('.catalog-grid');
const tiles = [...grid.children];
const sorter = document.querySelector('#sort');
const choices = [...sorter.options].map(option => option.value);
const status = document.querySelector('#sort-status');

function sortProjects() {
  const requested = new URL(location.href).searchParams.get('sort');
  const sort = choices.includes(requested) ? requested : 'featured';
  sorter.value = sort;
  grid.dataset.sort = sort;
  const byDate = (a, b) => a.dataset.date.localeCompare(b.dataset.date);
  const count = tile => tile.dataset.citations === '' ? -1 : Number(tile.dataset.citations);
  const comparisons = {
    oldest: byDate,
    recent: (a, b) => byDate(b, a),
    cited: (a, b) => count(b) - count(a) || byDate(b, a),
  };
  const ordered = sort === 'featured' ? tiles : [...tiles].sort(comparisons[sort]);
  for (const tile of ordered) {
    const suffix = sort === 'featured' ? '' : '?sort=' + sort;
    tile.querySelector('a').href = tile.id + '/' + suffix;
    grid.append(tile);
  }
  status.textContent = sorter.selectedOptions[0].textContent + '. ' + tiles.length + ' projects.';
}

sorter.addEventListener('change', () => {
  const url = new URL(location.href);
  url.hash = '';
  if (sorter.value === 'featured') url.searchParams.delete('sort');
  else url.searchParams.set('sort', sorter.value);
  history.replaceState(null, '', url);
  sortProjects();
});
window.addEventListener('pageshow', sortProjects);
sortProjects();
sorter.closest('label').hidden = false;
