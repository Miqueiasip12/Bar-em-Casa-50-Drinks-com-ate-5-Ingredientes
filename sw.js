// Service Worker - App Bar de Bolso VIP Offline Caching (v3)
const CACHE_NAME = 'bar-de-bolso-vip-v3';

const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './manifest.json',
  './img/app_icon_192.png',
  './img/app_icon_512.png',
  './img/app_icon.webp',
  './img/capa_completo.webp',
  './img/cat_01_classicos_bar.webp',
  './img/cat_02_gin_refrescante.webp',
  './img/cat_03_vodka_rum_tequila.webp',
  './img/cat_04_cremosos_sobremesa.webp',
  './img/cat_05_mocktails_sem_alcool.webp',
  './img/cat_06_jarrao_clericot.webp',
  './img/feat_01_filtro_geladeira.webp',
  './img/feat_02_filtro_ocasiao.webp',
  './img/feat_03_receitas_5_ingredientes.webp',
  './img/feat_04_comparativo_custo.webp',
  './img/feat_05_lista_compras.webp',
  './img/feat_06_modo_preparo_rapido.webp',
  './img/bonus_01_medidas_caseiras.webp',
  './img/bonus_02_substituicoes.webp',
  './img/bonus_03_checklist_anfitriao.webp',
  './img/drink_caipirinha_rapadura.webp',
  './img/drink_negroni_aperol.webp',
  './img/drink_pacoca_morango_cremoso.webp',
  ...Array.from({ length: 54 }, (_, i) => `./img/drinks/drink_${String(i + 1).padStart(2, '0')}.webp`)
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE).catch(() => {})).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(
      keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
    )).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) return cached;
      return fetch(event.request).then((resp) => {
        if (resp && resp.status === 200 && resp.type === 'basic') {
          const clone = resp.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return resp;
      }).catch(() => {
        if (event.request.mode === 'navigate') return caches.match('./index.html');
      });
    })
  );
});
