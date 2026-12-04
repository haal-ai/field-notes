'use strict';
(() => {
  const search = document.getElementById('training-search');
  const level = document.getElementById('training-level');
  if (search && level) {
    const cards = [...document.querySelectorAll('.training-card')];
    const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const filter = () => {
      const query = normalize(search.value.trim());
      let n = 0;
      cards.forEach(card => {
        const show = (level.value === 'all' || card.dataset.level === level.value) && normalize(card.textContent).includes(query);
        card.hidden = !show;
        if (show) n++;
      });
      document.getElementById('training-count').textContent = `${n} formation${n === 1 ? '' : 's'}`;
      document.getElementById('training-empty').hidden = n !== 0;
    };
    search.addEventListener('input', filter);
    level.addEventListener('change', filter);
    filter();
  }
  const target = document.getElementById('training-target');
  const data = document.getElementById('training-nodes');
  if (target && data) {
    const nodes = JSON.parse(data.textContent);
    const byId = new Map(nodes.map(node => [node.number, node]));
    const select = () => {
      const route = [], seen = new Set();
      const visit = number => {
        if (seen.has(number)) return;
        seen.add(number);
        byId.get(number).prerequisites.forEach(visit);
        route.push(byId.get(number));
      };
      visit(Number(target.value));
      const list = document.createElement('ol');
      route.forEach(node => {
        const item = document.createElement('li'), link = document.createElement('a');
        link.href = node.reader;
        link.textContent = `${node.number} — ${node.title}`;
        item.appendChild(link);
        list.appendChild(item);
      });
      document.getElementById('training-route').replaceChildren(list);
      document.querySelectorAll('[data-map-number]').forEach(item => item.classList.toggle('on-route', seen.has(Number(item.dataset.mapNumber))));
    };
    const initial = new URLSearchParams(location.search).get('formation');
    if (initial && byId.has(Number(initial))) target.value = initial;
    target.addEventListener('change', select);
    select();
  }
})();
