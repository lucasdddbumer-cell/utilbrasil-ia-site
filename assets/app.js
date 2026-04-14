function moeda(v) {
  return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(v);
}

function calcJuros() {
  const p = Number(document.getElementById('jcPrincipal').value || 0);
  const m = Number(document.getElementById('jcMonthly').value || 0);
  const r = Number(document.getElementById('jcRate').value || 0) / 100;
  const n = Number(document.getElementById('jcMonths').value || 0);

  let total = p;
  for (let i = 0; i < n; i += 1) {
    total = (total + m) * (1 + r);
  }
  const aportado = p + (m * n);
  const juros = total - aportado;

  document.getElementById('jcResult').innerHTML = `
    <strong>Montante final:</strong> ${moeda(total)}<br>
    <strong>Total aportado:</strong> ${moeda(aportado)}<br>
    <strong>Rendimento estimado:</strong> ${moeda(juros)}
  `;
}

function calcMargem() {
  const custo = Number(document.getElementById('mlCost').value || 0);
  const venda = Number(document.getElementById('mlPrice').value || 0);
  if (venda <= 0) {
    document.getElementById('mlResult').innerHTML = 'Informe um preço de venda maior que zero.';
    return;
  }
  const lucro = venda - custo;
  const margem = (lucro / venda) * 100;

  document.getElementById('mlResult').innerHTML = `
    <strong>Lucro bruto:</strong> ${moeda(lucro)}<br>
    <strong>Margem:</strong> ${margem.toFixed(2)}%
  `;
}

function calcDesconto() {
  const original = Number(document.getElementById('dcOriginal').value || 0);
  const percent = Number(document.getElementById('dcPercent').value || 0);
  const valorDesconto = original * (percent / 100);
  const final = original - valorDesconto;

  document.getElementById('dcResult').innerHTML = `
    <strong>Você economiza:</strong> ${moeda(valorDesconto)}<br>
    <strong>Preço final:</strong> ${moeda(final)}
  `;
}

async function loadDailyPosts() {
  const container = document.getElementById('dailyPosts');
  try {
    const response = await fetch('data/daily-content.json');
    const posts = await response.json();

    container.innerHTML = posts.map(post => `
      <article class="card post-card">
        <div class="post-meta">
          <span class="tag">${post.categoria}</span>
          <span>${post.data}</span>
        </div>
        <h3>${post.titulo}</h3>
        <p>${post.resumo}</p>
        <a class="btn btn-secondary" href="posts/${post.slug}.html">Ler página</a>
      </article>
    `).join('');
  } catch (error) {
    container.innerHTML = '<div class="card">Não foi possível carregar o conteúdo automático.</div>';
  }
}

calcJuros();
calcMargem();
calcDesconto();
loadDailyPosts();
