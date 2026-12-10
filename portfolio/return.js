const sort = new URL(location.href).searchParams.get('sort');
if (['oldest', 'recent', 'cited'].includes(sort)) {
  const back = document.querySelector('[data-return]');
  const url = new URL(back.href);
  url.searchParams.set('sort', sort);
  back.href = url;
  const portfolio = document.querySelector('nav [aria-current]');
  const index = new URL(portfolio.href);
  index.searchParams.set('sort', sort);
  portfolio.href = index;
}
