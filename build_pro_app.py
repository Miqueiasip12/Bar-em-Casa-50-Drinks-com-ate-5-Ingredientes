import json
from pathlib import Path

BASE_DIR = Path(r"D:\PRODUTOS\Bar em Casa — 50+ Drinks com até 5 Ingredientes")
DATA_PATH = BASE_DIR / "00-dados-mestres" / "receitas_54.json"
OUT_PATH = BASE_DIR / "03-pack-anfitriao-pro-vip" / "index.html"

data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
receitas_json = json.dumps(data, ensure_ascii=False)

html = r"""<!DOCTYPE html>
<html lang="pt-BR" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>App Bar de Bolso VIP — 54 Drinks em Casa</title>

  <!-- PWA Manifest & Meta -->
  <link rel="manifest" href="manifest.json" />
  <meta name="theme-color" content="#FF4500" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="Bar de Bolso" />
  <link rel="apple-touch-icon" href="img/app_icon_192.png" />
  <link rel="icon" type="image/png" href="img/app_icon_192.png" />

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            obsidian: '#050505',
            surface: '#111111',
            surfaceLight: '#181818',
            accent: '#FF4500',
            accentHover: '#e03d00',
            warmCream: '#ffe0e0',
          },
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
            serif: ['Playfair Display', 'serif'],
            mono: ['JetBrains Mono', 'monospace'],
          }
        }
      }
    }
  </script>

  <!-- Iconify Icons -->
  <script src="https://code.iconify.design/iconify-icon/1.0.7/iconify-icon.min.js"></script>

  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Playfair+Display:wght@600;700;800&display=swap" rel="stylesheet" />

  <style>
    body {
      background-color: #050505;
      color: #ffffff;
      font-family: 'Inter', sans-serif;
      -webkit-tap-highlight-color: transparent;
    }
    h1, h2, h3, h4 { font-family: 'Playfair Display', serif; }
    .no-scrollbar::-webkit-scrollbar { display: none; }
    .no-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
    .tab-pill.active {
      background-color: #FF4500;
      color: #ffffff;
      border-color: #FF4500;
      box-shadow: 0 4px 20px rgba(255, 69, 0, 0.35);
    }
    .bnav-item.active {
      color: #FF4500;
      font-weight: 700;
    }
    .chip-active {
      background-color: #FF4500 !important;
      color: #ffffff !important;
      border-color: #FF4500 !important;
    }
    @keyframes pulseGlow {
      0%, 100% { box-shadow: 0 0 30px rgba(255, 69, 0, 0.35); transform: scale(1); }
      50% { box-shadow: 0 0 55px rgba(255, 69, 0, 0.65); transform: scale(1.03); }
    }
    .intro-glow { animation: pulseGlow 2.4s infinite ease-in-out; }
  </style>
</head>
<body class="min-h-screen pb-24 lg:pb-12 flex flex-col bg-obsidian text-white">

  <!-- ======================================================== -->
  <!-- SPLASH SCREEN NATIVO DARK LUXURY                         -->
  <!-- ======================================================== -->
  <div id="app-intro-splash" class="fixed inset-0 z-[100] bg-gradient-to-b from-[#050505] via-[#110805] to-[#050505] flex flex-col justify-between items-center px-6 py-10 select-none transition-all duration-500 cursor-pointer" onclick="closeAppIntro()">
    <div class="pt-4 flex items-center gap-2">
      <span class="w-2 h-2 rounded-full bg-[#FF4500] animate-ping"></span>
      <span class="text-[10px] font-mono font-bold tracking-widest uppercase text-[#ffe0e0] bg-white/5 border border-[#FF4500]/30 px-3 py-1 rounded-full">
        PACK ANFITRIÃO PRO VIP · EDIÇÃO 2026
      </span>
    </div>

    <div class="flex flex-col items-center text-center max-w-sm my-auto">
      <div class="relative mb-6">
        <div class="absolute -inset-3 bg-[#FF4500]/30 rounded-3xl blur-xl animate-pulse"></div>
        <div class="relative w-28 h-28 rounded-3xl p-1 bg-gradient-to-tr from-[#FF4500] via-[#181818] to-[#ffe0e0] intro-glow">
          <img src="img/app_icon_192.png" onerror="this.src='img/cat_01_classicos_bar.webp'" alt="App Bar de Bolso" class="w-full h-full rounded-[22px] object-cover bg-[#050505]" />
        </div>
      </div>
      <h2 class="font-serif text-3xl font-bold text-white tracking-tight">App Bar de Bolso</h2>
      <div class="mt-2 inline-flex items-center gap-1.5 bg-[#FF4500]/15 border border-[#FF4500]/40 px-3 py-1 rounded-full text-xs font-mono text-[#ffe0e0]">
        <iconify-icon icon="lucide:sparkles" class="text-[#FF4500]"></iconify-icon>
        <span>54 DRINKS · ZERO COQUETELEIRA</span>
      </div>
      <p class="text-xs text-gray-400 mt-3 leading-relaxed">
        Drinks de R$ 45 em casa por R$ 5 a R$ 10 usando o que você já tem no mercado.
      </p>
    </div>

    <div class="w-full max-w-xs space-y-2 pb-4">
      <div class="w-full bg-white/10 h-2 rounded-full overflow-hidden p-0.5 border border-white/10">
        <div id="intro-progress-bar" class="h-full bg-gradient-to-r from-[#FF4500] to-[#ffe0e0] rounded-full transition-all duration-300" style="width:20%"></div>
      </div>
      <div class="flex justify-between text-[11px] font-mono text-gray-400">
        <span id="intro-status-text">Preparando gelo &amp; medidas...</span>
        <span id="intro-pct-text" class="text-white font-bold">20%</span>
      </div>
      <button onclick="closeAppIntro(); event.stopPropagation();" class="w-full text-center text-[10px] font-mono uppercase tracking-widest text-gray-500 hover:text-white pt-1">
        Tocar para entrar ✕
      </button>
    </div>
  </div>

  <!-- ======================================================== -->
  <!-- TOP APP BAR STICKY                                       -->
  <!-- ======================================================== -->
  <header class="sticky top-0 z-40 bg-[#050505]/95 backdrop-blur-md border-b border-white/10 px-4 py-3">
    <div class="max-w-6xl mx-auto flex items-center justify-between gap-2">
      <div class="flex items-center gap-3">
        <img src="img/app_icon_192.png" onerror="this.src='img/cat_01_classicos_bar.webp'" alt="Bar de Bolso" class="w-10 h-10 rounded-xl border border-[#FF4500]/40 object-cover bg-[#111111]" />
        <div>
          <h1 class="font-serif text-base sm:text-lg font-bold text-white leading-tight flex items-center gap-1.5">
            Bar de Bolso <span class="bg-[#FF4500] text-white text-[9px] font-mono px-1.5 py-0.5 rounded uppercase">VIP</span>
          </h1>
          <p class="text-[11px] text-gray-400 -mt-0.5">54 Drinks • Até 5 Itens • ≤ 3 Min</p>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <button id="pwa-install-btn" class="bg-[#FF4500] hover:bg-[#e03d00] text-white text-xs font-semibold px-3 py-2 rounded-xl flex items-center gap-1.5 shadow-lg shadow-[#FF4500]/25 active:scale-95 transition-all">
          <iconify-icon icon="lucide:download" class="text-sm"></iconify-icon>
          <span class="hidden sm:inline">Instalar App</span>
          <span class="sm:hidden">Instalar</span>
        </button>
        <button onclick="switchTab('tab-lista')" class="relative bg-[#111111] border border-white/15 hover:border-[#FF4500] text-white text-xs font-semibold px-3 py-2 rounded-xl flex items-center gap-1.5">
          <iconify-icon icon="lucide:shopping-bag" class="text-sm text-[#FF4500]"></iconify-icon>
          <span class="font-mono" id="header-list-count">0</span>
        </button>
      </div>
    </div>

    <!-- Barra Escala de Copos -->
    <div class="max-w-6xl mx-auto mt-2.5 pt-2 border-t border-white/10 flex flex-wrap items-center justify-between gap-2 text-xs">
      <span class="text-[11px] text-gray-400 font-mono flex items-center gap-1.5">
        <iconify-icon icon="lucide:users" class="text-[#FF4500]"></iconify-icon>
        Multiplicar Medidas:
      </span>
      <div class="flex items-center gap-1 bg-[#111111] p-0.5 rounded-lg border border-white/10">
        <button onclick="setScale(1)" id="scale-btn-1" class="scale-btn px-2.5 py-1 rounded-md font-mono font-bold text-[11px] bg-[#FF4500] text-white">1x</button>
        <button onclick="setScale(2)" id="scale-btn-2" class="scale-btn px-2.5 py-1 rounded-md font-mono font-bold text-[11px] text-gray-300">2x</button>
        <button onclick="setScale(4)" id="scale-btn-4" class="scale-btn px-2.5 py-1 rounded-md font-mono font-bold text-[11px] text-gray-300">4x</button>
        <button onclick="setScale(8)" id="scale-btn-8" class="scale-btn px-2.5 py-1 rounded-md font-mono font-bold text-[11px] text-gray-300">8x</button>
      </div>
    </div>
  </header>

  <!-- ======================================================== -->
  <!-- TOP NAVIGATION PILLS (DESKTOP + TABLET + MOBILE)         -->
  <!-- ======================================================== -->
  <nav class="max-w-6xl mx-auto px-4 py-3 w-full">
    <div class="flex items-center gap-2 overflow-x-auto no-scrollbar py-1">
      <button onclick="switchTab('tab-drinks')" class="tab-pill active px-3.5 py-2 rounded-xl text-xs font-semibold border border-white/15 bg-[#111111] text-gray-200 whitespace-nowrap flex items-center gap-1.5">
        <iconify-icon icon="lucide:glass-water"></iconify-icon>
        <span>54 Drinks &amp; Geladeira</span>
      </button>
      <button onclick="switchTab('tab-lista')" class="tab-pill px-3.5 py-2 rounded-xl text-xs font-semibold border border-white/15 bg-[#111111] text-gray-200 whitespace-nowrap flex items-center gap-1.5">
        <iconify-icon icon="lucide:list-checks"></iconify-icon>
        <span>Lista Automática &amp; Economia</span>
      </button>
      <button onclick="switchTab('tab-bonus')" class="tab-pill px-3.5 py-2 rounded-xl text-xs font-semibold border border-white/15 bg-[#111111] text-gray-200 whitespace-nowrap flex items-center gap-1.5">
        <iconify-icon icon="lucide:gift"></iconify-icon>
        <span>3 Bônus Interativos</span>
      </button>
      <button onclick="switchTab('tab-cardapio')" class="tab-pill px-3.5 py-2 rounded-xl text-xs font-semibold border border-white/15 bg-[#111111] text-gray-200 whitespace-nowrap flex items-center gap-1.5">
        <iconify-icon icon="lucide:sparkles"></iconify-icon>
        <span>Cardápio da Casa</span>
      </button>
      <button onclick="switchTab('tab-pdfs')" class="tab-pill px-3.5 py-2 rounded-xl text-xs font-semibold border border-white/15 bg-[#111111] text-gray-200 whitespace-nowrap flex items-center gap-1.5">
        <iconify-icon icon="lucide:file-text"></iconify-icon>
        <span>PDF Backup &amp; Bônus</span>
      </button>
    </div>
  </nav>

  <!-- ======================================================== -->
  <!-- MAIN CONTENT                                             -->
  <!-- ======================================================== -->
  <main class="max-w-6xl mx-auto px-4 w-full flex-1 space-y-6">

    <!-- ==================== TAB 1: DRINKS & FILTROS ==================== -->
    <section id="tab-drinks" class="tab-panel space-y-5">

      <!-- Painel de Busca + Filtro Geladeira + Ocasião -->
      <div class="bg-[#111111] border border-white/10 rounded-2xl p-4 sm:p-5 space-y-4">
        <div class="flex flex-col sm:flex-row gap-3">
          <div class="relative flex-1">
            <iconify-icon icon="lucide:search" class="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400 text-base"></iconify-icon>
            <input id="search-input" type="text" oninput="applyFilters()" placeholder="Buscar drink ou ingrediente (ex: Moscow Mule, Gin, Maracujá)..." class="w-full bg-[#181818] border border-white/15 focus:border-[#FF4500] rounded-xl pl-10 pr-4 py-2.5 text-xs sm:text-sm text-white placeholder-gray-500 outline-none" />
          </div>
          <button onclick="toggleOnlyFavs()" id="btn-only-favs" class="px-4 py-2.5 rounded-xl border border-white/15 bg-[#181818] text-xs font-semibold text-gray-300 flex items-center justify-center gap-1.5 whitespace-nowrap">
            <iconify-icon icon="lucide:star" class="text-[#FF4500]"></iconify-icon>
            <span>Favoritos (<span id="fav-count">0</span>)</span>
          </button>
        </div>

        <!-- Filtro por Ocasião -->
        <div>
          <div class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500] mb-2">01 · Filtrar por Ocasião / Clima</div>
          <div class="flex flex-wrap gap-1.5" id="occasion-chips"></div>
        </div>

        <!-- Filtro por Categoria -->
        <div>
          <div class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500] mb-2">02 · Filtrar por Categoria (6 Categorias)</div>
          <div class="flex gap-1.5 overflow-x-auto no-scrollbar pb-1" id="category-chips"></div>
        </div>

        <!-- Filtro O que eu tenho na geladeira -->
        <div class="pt-3 border-t border-white/10">
          <div class="flex items-center justify-between gap-2 mb-2">
            <div>
              <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500] block">03 · "O Que Eu Tenho na Geladeira"</span>
              <span class="text-xs text-gray-400">Toque nos itens que você já tem em casa para ver os drinks possíveis agora:</span>
            </div>
            <button onclick="clearFridge()" id="btn-clear-fridge" class="hidden text-[11px] font-mono text-[#ffe0e0] underline flex-shrink-0">Limpar (<span id="fridge-selected-count">0</span>)</button>
          </div>
          <div class="flex flex-wrap gap-1.5" id="fridge-chips"></div>
        </div>
      </div>

      <!-- Status Bar Resultados -->
      <div class="flex items-center justify-between text-xs text-gray-400 px-1">
        <span>Exibindo <strong class="text-white font-mono" id="results-count">54</strong> receitas padronizadas</span>
        <span class="font-mono text-[11px] text-[#ffe0e0]" id="scale-status-label">Escala: 1x (Porção Individual)</span>
      </div>

      <!-- Grid de Receitas -->
      <div id="recipes-grid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>

    </section>

    <!-- ==================== TAB 2: LISTA AUTOMÁTICA & ECONOMIA ==================== -->
    <section id="tab-lista" class="tab-panel hidden space-y-6">

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
        <!-- Lista de Compras Automática -->
        <div class="bg-[#111111] border border-white/10 rounded-2xl p-5 space-y-4">
          <div class="flex items-start justify-between gap-3">
            <div>
              <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500]">1 TOQUE · SEM ESQUECER NADA</span>
              <h2 class="font-serif text-xl font-bold text-white">Lista de Compras Automática</h2>
              <p class="text-xs text-gray-400 mt-0.5">Adicione drinks no catálogo para montar sua lista organizada por corredor.</p>
            </div>
            <button onclick="clearShoppingList()" class="text-[11px] font-mono text-gray-400 hover:text-white border border-white/15 px-2.5 py-1.5 rounded-lg">Limpar</button>
          </div>

          <div id="selected-drinks-pills" class="flex flex-wrap gap-1.5"></div>

          <div id="shopping-list-container" class="space-y-3"></div>

          <button onclick="copyShoppingList()" class="w-full py-3 px-4 rounded-xl bg-[#FF4500] hover:bg-[#e03d00] text-white font-semibold text-xs sm:text-sm flex items-center justify-center gap-2 shadow-lg shadow-[#FF4500]/20 active:scale-95 transition-all">
            <iconify-icon icon="lucide:copy" class="text-base"></iconify-icon>
            <span id="copy-list-label">Copiar Lista Completa para WhatsApp</span>
          </button>
        </div>

        <!-- Calculadora de Economia Bar vs. Casa -->
        <div class="bg-[#111111] border border-white/10 rounded-2xl p-5 space-y-5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500]">RAIO-X DO SEU BOLSO</span>
            <h2 class="font-serif text-xl font-bold text-white">Calculadora de Economia Real</h2>
            <p class="text-xs text-gray-400 mt-0.5">Compare quanto você economiza preparando em casa vs. pedindo no bar.</p>
          </div>

          <div class="space-y-4 text-xs">
            <div>
              <div class="flex justify-between mb-1.5">
                <label class="font-semibold text-gray-200">Quantos drinks você/amigos tomam por semana?</label>
                <span class="font-mono font-bold text-[#FF4500]" id="calc-val-qtd">6 drinks</span>
              </div>
              <input type="range" id="calc-qtd" min="2" max="30" value="6" oninput="updateEconomyCalc()" class="w-full accent-[#FF4500]" />
            </div>

            <div>
              <div class="flex justify-between mb-1.5">
                <label class="font-semibold text-gray-200">Preço médio do drink no bar da sua cidade:</label>
                <span class="font-mono font-bold text-white" id="calc-val-bar">R$ 42</span>
              </div>
              <input type="range" id="calc-bar" min="28" max="65" value="42" oninput="updateEconomyCalc()" class="w-full accent-[#FF4500]" />
            </div>

            <div>
              <div class="flex justify-between mb-1.5">
                <label class="font-semibold text-gray-200">Custo médio por copo em casa (App Bar de Bolso):</label>
                <span class="font-mono font-bold text-emerald-400" id="calc-val-casa">R$ 7,00</span>
              </div>
              <input type="range" id="calc-casa" min="4" max="12" step="0.5" value="7" oninput="updateEconomyCalc()" class="w-full accent-[#FF4500]" />
            </div>
          </div>

          <div class="grid grid-cols-2 gap-3 pt-2 border-t border-white/10">
            <div class="bg-[#181818] border border-red-500/25 rounded-xl p-3 text-center">
              <span class="text-[10px] font-mono uppercase text-red-400 block">Gasto Mensal no Bar</span>
              <strong class="font-mono text-lg text-white" id="res-bar-mes">R$ 1.008</strong>
            </div>
            <div class="bg-[#181818] border border-emerald-500/25 rounded-xl p-3 text-center">
              <span class="text-[10px] font-mono uppercase text-emerald-400 block">Gasto Mensal em Casa</span>
              <strong class="font-mono text-lg text-emerald-400" id="res-casa-mes">R$ 168</strong>
            </div>
          </div>

          <div class="bg-gradient-to-r from-[#FF4500] to-[#d63800] rounded-2xl p-4 text-center space-y-1 shadow-xl">
            <span class="text-[11px] font-mono uppercase tracking-wider text-white/90">Economia Líquida no Mês</span>
            <div class="font-serif text-3xl font-bold text-white" id="res-eco-mes">R$ 840</div>
            <div class="text-xs font-mono text-[#ffe0e0]" id="res-eco-ano">Equivale a R$ 10.080 economizados por ano</div>
          </div>
        </div>
      </div>

    </section>

    <!-- ==================== TAB 3: 3 BÔNUS INTERATIVOS ==================== -->
    <section id="tab-bonus" class="tab-panel hidden space-y-5">

      <div>
        <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500]">INCLUSO NO PACK VIP</span>
        <h2 class="font-serif text-2xl font-bold text-white">Seus 3 Bônus Práticos Interativos</h2>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <!-- BÔNUS 1: CONVERSOR DE MEDIDAS CASEIRAS -->
        <div class="bg-[#111111] border border-white/10 rounded-2xl overflow-hidden flex flex-col">
          <img src="img/bonus_01_medidas_caseiras.webp" alt="Medidas Caseiras" class="w-full h-40 object-cover" />
          <div class="p-5 space-y-4 flex-1">
            <div>
              <span class="text-[10px] font-mono text-[#FF4500] uppercase">BÔNUS 01 · SEM DOSADOR</span>
              <h3 class="font-serif text-lg font-bold text-white">Conversor ML ↔ Cozinha</h3>
            </div>
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-400">Volume da receita:</span>
                <strong class="font-mono text-[#FF4500]" id="conv-ml-label">50 ml</strong>
              </div>
              <input type="range" id="conv-ml" min="5" max="200" step="5" value="50" oninput="updateMeasureConv()" class="w-full accent-[#FF4500]" />
            </div>
            <div class="bg-[#181818] border border-white/10 rounded-xl p-3 space-y-2 text-xs">
              <div class="flex justify-between"><span class="text-gray-400">Colher de sopa (15 ml):</span><strong class="font-mono text-white" id="conv-colher">3,3 colheres</strong></div>
              <div class="flex justify-between"><span class="text-gray-400">Copo americano (190 ml):</span><strong class="font-mono text-[#ffe0e0]" id="conv-copo">~1/4 de copo</strong></div>
              <div class="flex justify-between"><span class="text-gray-400">Colher de chá (5 ml):</span><strong class="font-mono text-white" id="conv-cha">10 colheres</strong></div>
            </div>
          </div>
        </div>

        <!-- BÔNUS 2: BUSCADOR DE SUBSTITUIÇÕES INTELIGENTES -->
        <div class="bg-[#111111] border border-white/10 rounded-2xl overflow-hidden flex flex-col">
          <img src="img/bonus_02_substituicoes.webp" alt="Substituições Inteligentes" class="w-full h-40 object-cover" />
          <div class="p-5 space-y-3 flex-1">
            <div>
              <span class="text-[10px] font-mono text-[#FF4500] uppercase">BÔNUS 02 · SALVA-NOITE</span>
              <h3 class="font-serif text-lg font-bold text-white">Substituições Inteligentes</h3>
            </div>
            <select id="sub-select" onchange="showSubstitution()" class="w-full bg-[#181818] border border-white/15 rounded-xl px-3 py-2.5 text-xs text-white outline-none">
              <option value="siciliano">Faltou Limão Siciliano</option>
              <option value="tonica">Faltou Água Tônica</option>
              <option value="xarope">Faltou Xarope Simples</option>
              <option value="bitter">Faltou Bitter / Angostura</option>
              <option value="cointreau">Faltou Licor de Laranja / Triple Sec</option>
              <option value="groselha">Faltou Groselha / Grenadine</option>
              <option value="ginger">Faltou Ginger Ale / Ginger Beer</option>
              <option value="espumante">Faltou Espumante Brut</option>
              <option value="hortela">Faltou Hortelã Fresca</option>
            </select>
            <div id="sub-result" class="bg-[#181818] border border-[#FF4500]/30 rounded-xl p-3.5 text-xs space-y-1.5"></div>
          </div>
        </div>

        <!-- BÔNUS 3: CHECKLIST DO ANFITRIÃO EXPRESS -->
        <div class="bg-[#111111] border border-white/10 rounded-2xl overflow-hidden flex flex-col">
          <img src="img/bonus_03_checklist_anfitriao.webp" alt="Checklist do Anfitrião" class="w-full h-40 object-cover" />
          <div class="p-5 space-y-3 flex-1">
            <div>
              <span class="text-[10px] font-mono text-[#FF4500] uppercase">BÔNUS 03 · PLANEJAMENTO</span>
              <h3 class="font-serif text-lg font-bold text-white">Checklist do Anfitrião</h3>
            </div>
            <div class="grid grid-cols-3 gap-1.5">
              <button onclick="setHostSize(2)" id="host-btn-2" class="host-btn py-1.5 rounded-lg text-[11px] font-mono font-bold bg-[#FF4500] text-white">2 Pessoas</button>
              <button onclick="setHostSize(6)" id="host-btn-6" class="host-btn py-1.5 rounded-lg text-[11px] font-mono font-bold bg-[#181818] text-gray-300 border border-white/10">6 Amigos</button>
              <button onclick="setHostSize(12)" id="host-btn-12" class="host-btn py-1.5 rounded-lg text-[11px] font-mono font-bold bg-[#181818] text-gray-300 border border-white/10">12 Amigos</button>
            </div>
            <div id="host-quantities" class="bg-[#181818] border border-white/10 rounded-xl p-3 text-xs space-y-1"></div>
            <div id="host-checklist" class="space-y-1.5 text-xs pt-1"></div>
          </div>
        </div>
      </div>

    </section>

    <!-- ==================== TAB 4: CARDÁPIO DA CASA (OVER-DELIVERY) ==================== -->
    <section id="tab-cardapio" class="tab-panel hidden space-y-5">
      <div class="bg-[#111111] border border-[#FF4500]/35 rounded-2xl p-5 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500]">BÔNUS EXTRA NO APP VIP</span>
            <h2 class="font-serif text-2xl font-bold text-white">Cardápio da Casa (Para Seus Convidados)</h2>
            <p class="text-xs text-gray-400">Selecione até 6 drinks com o que você tem em casa e mostre esta tela bonita na mesa para seus convidados escolherem o pedido.</p>
          </div>
          <button onclick="openGuestMenuFullscreen()" class="bg-[#FF4500] hover:bg-[#e03d00] text-white text-xs font-semibold px-4 py-2.5 rounded-xl flex items-center gap-2 whitespace-nowrap">
            <iconify-icon icon="lucide:maximize-2"></iconify-icon>
            <span>Abrir Modo Cardápio</span>
          </button>
        </div>

        <div id="guest-menu-preview" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3"></div>
      </div>
    </section>

    <!-- ==================== TAB 5: PDFs & BACKUP ==================== -->
    <section id="tab-pdfs" class="tab-panel hidden space-y-5">
      <div>
        <span class="text-[10px] font-mono uppercase tracking-widest text-[#FF4500]">ARQUIVOS OFFLINE PARA IMPRESSÃO</span>
        <h2 class="font-serif text-2xl font-bold text-white">Backup Completo + 3 Bônus em PDF</h2>
        <p class="text-xs text-gray-400 mt-1">Baixe os guias completos para consultar mesmo sem internet ou imprimir para a cozinha.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="bg-[#111111] border border-[#FF4500]/40 rounded-2xl p-5 flex items-center gap-4">
          <img src="img/capa_completo.webp" onerror="this.src='img/cat_01_classicos_bar.webp'" alt="Backup 54 Drinks" class="w-20 h-28 object-cover rounded-xl border border-white/15 flex-shrink-0" />
          <div class="space-y-2">
            <span class="text-[10px] font-mono bg-[#FF4500]/20 text-[#FF4500] px-2 py-0.5 rounded">BACKUP COMPLETO VIP</span>
            <h3 class="font-serif text-base font-bold text-white">Guia Completo: 54 Drinks (PDF)</h3>
            <p class="text-[11px] text-gray-400">Todas as 54 receitas, tabela de medidas e comparativo Bar vs. Casa.</p>
            <a href="https://api.pkata.online/download/deliverables/1796925468941_BarDeBolso_Guia_Completo_54_Drinks_Backup_VIP.pdf" target="_blank" rel="noopener noreferrer" download class="inline-flex items-center gap-1.5 bg-[#FF4500] hover:bg-[#e03d00] text-white text-xs font-semibold px-3.5 py-2 rounded-xl">
              <iconify-icon icon="lucide:download"></iconify-icon> Baixar PDF (54 Drinks)
            </a>
          </div>
        </div>

        <div class="bg-[#111111] border border-white/10 rounded-2xl p-5 space-y-3">
          <span class="text-[10px] font-mono text-[#ffe0e0]">OS 3 BÔNUS EM PDF INDIVIDUAL</span>
          <div class="space-y-2 text-xs">
            <a href="https://api.pkata.online/download/deliverables/1796925470842_BarDeBolso_Bonus_01_Medidas_Caseiras_Sem_Dosador.pdf" target="_blank" rel="noopener noreferrer" download class="flex items-center justify-between p-3 rounded-xl bg-[#181818] border border-white/10 hover:border-[#FF4500] transition-colors">
              <span><strong>Bônus 01:</strong> Medidas Caseiras Sem Dosador</span>
              <iconify-icon icon="lucide:download" class="text-[#FF4500] text-base"></iconify-icon>
            </a>
            <a href="https://api.pkata.online/download/deliverables/1796925482084_BarDeBolso_Bonus_02_Substituicoes_Inteligentes.pdf" target="_blank" rel="noopener noreferrer" download class="flex items-center justify-between p-3 rounded-xl bg-[#181818] border border-white/10 hover:border-[#FF4500] transition-colors">
              <span><strong>Bônus 02:</strong> Substituições Inteligentes</span>
              <iconify-icon icon="lucide:download" class="text-[#FF4500] text-base"></iconify-icon>
            </a>
            <a href="https://api.pkata.online/download/deliverables/1796925485501_BarDeBolso_Bonus_03_Checklist_Anfitriao_Express.pdf" target="_blank" rel="noopener noreferrer" download class="flex items-center justify-between p-3 rounded-xl bg-[#181818] border border-white/10 hover:border-[#FF4500] transition-colors">
              <span><strong>Bônus 03:</strong> Checklist do Anfitrião Express</span>
              <iconify-icon icon="lucide:download" class="text-[#FF4500] text-base"></iconify-icon>
            </a>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- ======================================================== -->
  <!-- MODAL: MODO PREPARO RÁPIDO (TELA LIMPA NA COZINHA)       -->
  <!-- ======================================================== -->
  <div id="quick-prep-modal" class="fixed inset-0 z-[80] bg-[#050505] hidden flex-col overflow-y-auto">
    <div class="sticky top-0 z-10 bg-[#050505]/95 backdrop-blur-md border-b border-white/15 px-4 py-3 flex items-center justify-between">
      <div class="flex items-center gap-2">
        <span class="bg-[#FF4500] text-white text-[10px] font-mono font-bold px-2.5 py-1 rounded-full">⚡ MODO PREPARO RÁPIDO</span>
        <span class="text-xs font-mono text-gray-400" id="qp-scale-badge">1x</span>
      </div>
      <button onclick="closeQuickPrep()" class="bg-[#181818] border border-white/20 text-white px-3.5 py-1.5 rounded-xl text-xs font-semibold flex items-center gap-1">
        <span>Fechar</span>
        <iconify-icon icon="lucide:x"></iconify-icon>
      </button>
    </div>

    <div class="max-w-2xl mx-auto w-full p-5 sm:p-8 space-y-6 flex-1">
      <div class="space-y-2">
        <div class="text-xs font-mono text-[#FF4500]" id="qp-cat"></div>
        <h2 class="font-serif text-3xl sm:text-4xl font-bold text-white leading-tight" id="qp-title"></h2>
        <div class="flex flex-wrap gap-3 pt-1 text-xs font-mono text-[#ffe0e0]">
          <span class="bg-[#111111] border border-white/10 px-3 py-1 rounded-lg" id="qp-copo"></span>
          <span class="bg-[#111111] border border-white/10 px-3 py-1 rounded-lg" id="qp-utensilio"></span>
          <span class="bg-emerald-950/60 border border-emerald-500/30 text-emerald-300 px-3 py-1 rounded-lg" id="qp-cost"></span>
        </div>
      </div>

      <!-- Cronômetro 3 Minutos -->
      <div class="bg-[#111111] border border-[#FF4500]/40 rounded-2xl p-4 flex items-center justify-between gap-3">
        <div>
          <span class="text-[10px] font-mono uppercase text-[#FF4500] block">TIMER DE BANCADA (META ≤ 3 MIN)</span>
          <div class="font-mono text-3xl font-bold text-white" id="qp-timer-display">03:00</div>
        </div>
        <div class="flex gap-2">
          <button onclick="toggleQpTimer()" id="qp-timer-btn" class="bg-[#FF4500] hover:bg-[#e03d00] text-white text-xs font-bold px-4 py-2.5 rounded-xl">Iniciar</button>
          <button onclick="resetQpTimer()" class="bg-[#181818] border border-white/15 text-gray-300 text-xs font-semibold px-3 py-2.5 rounded-xl">Zerar</button>
        </div>
      </div>

      <!-- Ingredientes em Fonte Grande -->
      <div class="bg-[#111111] border border-white/15 rounded-2xl p-5 space-y-3">
        <div class="text-xs font-mono uppercase tracking-widest text-[#FF4500]">1. Separe os Ingredientes (Medidas Caseiras)</div>
        <ul id="qp-ingredients" class="space-y-2.5 text-sm sm:text-base"></ul>
      </div>

      <!-- Passo a Passo em 3 Etapas Grandes -->
      <div class="space-y-3">
        <div class="text-xs font-mono uppercase tracking-widest text-[#FF4500]">2. Siga as 3 Etapas (Toque para Marcar)</div>
        <div id="qp-steps" class="space-y-3"></div>
      </div>

      <!-- Dica & Troca -->
      <div class="bg-[#111111] border border-white/10 rounded-2xl p-4 text-xs sm:text-sm space-y-2 text-gray-300">
        <div><strong class="text-[#ffe0e0]">💡 Dica do Anfitrião:</strong> <span id="qp-tip"></span></div>
        <div><strong class="text-[#ffe0e0]">🔄 Sem algum item?</strong> <span id="qp-sub"></span></div>
      </div>
    </div>
  </div>

  <!-- ======================================================== -->
  <!-- MODAL: CARDÁPIO DA CASA FULLSCREEN (PARA CONVIDADOS)     -->
  <!-- ======================================================== -->
  <div id="guest-menu-modal" class="fixed inset-0 z-[85] bg-[#050505] hidden flex-col overflow-y-auto p-6 sm:p-10">
    <div class="max-w-3xl mx-auto w-full space-y-6">
      <div class="flex items-center justify-between border-b border-[#FF4500]/50 pb-4">
        <div>
          <span class="text-[11px] font-mono uppercase tracking-widest text-[#FF4500]">CARTA DA NOITE · BAR DA CASA</span>
          <h2 class="font-serif text-3xl font-bold text-white">Escolha Seu Drink</h2>
        </div>
        <button onclick="document.getElementById('guest-menu-modal').classList.add('hidden')" class="bg-[#181818] border border-white/15 text-white px-4 py-2 rounded-xl text-xs font-semibold">Voltar ao App ✕</button>
      </div>
      <div id="guest-menu-fullscreen-items" class="space-y-4"></div>
    </div>
  </div>

  <!-- ======================================================== -->
  <!-- BOTTOM NAVIGATION BAR (FIXA MOBILE)                      -->
  <!-- ======================================================== -->
  <nav class="fixed bottom-0 left-0 right-0 z-50 bg-[#050505]/95 backdrop-blur-md border-t border-white/15 py-2 px-2 lg:hidden select-none">
    <div class="max-w-md mx-auto flex items-center justify-around text-center">
      <button onclick="switchTab('tab-drinks')" id="bnav-tab-drinks" class="bnav-item active flex flex-col items-center gap-0.5 text-[10px] text-gray-400 w-16">
        <iconify-icon icon="lucide:glass-water" class="text-lg"></iconify-icon>
        <span>Drinks</span>
      </button>
      <button onclick="switchTab('tab-lista')" id="bnav-tab-lista" class="bnav-item flex flex-col items-center gap-0.5 text-[10px] text-gray-400 w-16">
        <iconify-icon icon="lucide:shopping-bag" class="text-lg"></iconify-icon>
        <span>Lista</span>
      </button>
      <button onclick="switchTab('tab-bonus')" id="bnav-tab-bonus" class="bnav-item flex flex-col items-center gap-0.5 text-[10px] text-gray-400 w-16">
        <iconify-icon icon="lucide:gift" class="text-lg"></iconify-icon>
        <span>Bônus</span>
      </button>
      <button onclick="switchTab('tab-cardapio')" id="bnav-tab-cardapio" class="bnav-item flex flex-col items-center gap-0.5 text-[10px] text-gray-400 w-16">
        <iconify-icon icon="lucide:sparkles" class="text-lg"></iconify-icon>
        <span>Cardápio</span>
      </button>
      <button onclick="switchTab('tab-pdfs')" id="bnav-tab-pdfs" class="bnav-item flex flex-col items-center gap-0.5 text-[10px] text-gray-400 w-16">
        <iconify-icon icon="lucide:file-text" class="text-lg"></iconify-icon>
        <span>PDFs</span>
      </button>
    </div>
  </nav>

  <!-- MODAL / GUIA DE INSTALAÇÃO IPHONE (IOS) -->
  <div id="ios-install-modal" class="fixed inset-0 z-[90] bg-black/75 backdrop-blur-sm hidden items-end sm:items-center justify-center p-4">
    <div class="bg-[#111111] border-2 border-[#FF4500] rounded-3xl max-w-sm w-full p-6 text-center space-y-4 shadow-2xl">
      <h3 class="font-serif text-lg font-bold text-white">Instalar no iPhone (Safari)</h3>
      <p class="text-xs text-gray-400">Deixe o App Bar de Bolso na tela inicial para abrir em 1 toque:</p>
      <div class="bg-[#181818] rounded-2xl p-4 text-left text-xs space-y-3 border border-white/10">
        <div>1. Toque no botão <strong>Compartilhar</strong> na barra inferior do Safari.</div>
        <div>2. Role para baixo e toque em <strong>"Adicionar à Tela de Início"</strong>.</div>
      </div>
      <button id="ios-modal-close" class="w-full bg-[#FF4500] text-white font-bold text-xs py-3 rounded-xl">Entendi!</button>
    </div>
  </div>

  <script>
    const DB = __RECEITAS_JSON__;

    let state = {
      scale: 1,
      search: '',
      category: 'all',
      occasion: 'all',
      onlyFavs: false,
      fridge: new Set(),
      favs: new Set(JSON.parse(localStorage.getItem('bdb_favs') || '[]')),
      shoppingDrinks: new Set(JSON.parse(localStorage.getItem('bdb_shop_drinks') || '[]')),
      checkedItems: JSON.parse(localStorage.getItem('bdb_shop_checks') || '{}'),
      hostChecks: JSON.parse(localStorage.getItem('bdb_host_checks') || '{}'),
      menuSelection: new Set(JSON.parse(localStorage.getItem('bdb_menu_sel') || '["drink-01","drink-03","drink-05","drink-12"]'))
    };

    const FRIDGE_ITEMS = [
      'limão taiti', 'limão siciliano', 'gin', 'vodka', 'cachaça', 'rum branco', 'whisky', 'tequila',
      'água tônica', 'água com gás', 'espumante', 'vinho branco', 'vinho tinto', 'aperol', 'campari',
      'maracujá', 'morango', 'laranja', 'melancia', 'abacaxi', 'uva verde', 'hortelã', 'alecrim',
      'manjericão', 'gengibre', 'café', 'leite condensado', 'creme de leite', 'leite de coco',
      'açúcar', 'mel', 'rapadura', 'paçoca', 'suco de laranja', 'suco de abacaxi', 'groselha'
    ];

    const OCCASIONS = ['all', 'Encontro a dois', 'Churrasco', 'Esquenta com amigos', 'Sem álcool', 'Para Galera / Jarrão'];

    function initFiltersUI() {
      // Occasions
      const occEl = document.getElementById('occasion-chips');
      occEl.innerHTML = OCCASIONS.map(o => `
        <button onclick="setOccasion('${o}')" data-occ="${o}" class="occ-chip px-3 py-1.5 rounded-full text-[11px] font-semibold border border-white/15 bg-[#181818] text-gray-300 ${o === 'all' ? 'chip-active' : ''}">
          ${o === 'all' ? 'Todas as Ocasiões' : o}
        </button>
      `).join('');

      // Categories
      const catEl = document.getElementById('category-chips');
      const catButtons = [{ id: 'all', nome: 'Todas (54)' }, ...DB.categorias.map(c => ({ id: c.id, nome: `0${c.numero}. ${c.nome.split(' ')[0]} (${c.numero === 6 ? 'Jarrão' : c.numero === 5 ? 'Zero' : '9'})` }))];
      catEl.innerHTML = [{ id: 'all', label: 'Todas (54)' }, ...DB.categorias.map(c => ({ id: c.id, label: `0${c.numero} · ${c.nome}` }))].map(c => `
        <button onclick="setCategory('${c.id}')" data-cat="${c.id}" class="cat-chip px-3 py-1.5 rounded-xl text-[11px] font-semibold border border-white/15 bg-[#181818] text-gray-300 whitespace-nowrap ${c.id === 'all' ? 'chip-active' : ''}">
          ${c.label}
        </button>
      `).join('');

      // Fridge
      const frEl = document.getElementById('fridge-chips');
      frEl.innerHTML = FRIDGE_ITEMS.map(item => `
        <button onclick="toggleFridge('${item}')" data-fridge="${item}" class="fridge-chip px-2.5 py-1 rounded-lg text-[11px] border border-white/10 bg-[#181818] text-gray-300 hover:border-[#FF4500]/50 capitalize">
          ${item}
        </button>
      `).join('');
    }

    function setOccasion(occ) {
      state.occasion = occ;
      document.querySelectorAll('.occ-chip').forEach(b => b.classList.toggle('chip-active', b.dataset.occ === occ));
      applyFilters();
    }

    function setCategory(cat) {
      state.category = cat;
      document.querySelectorAll('.cat-chip').forEach(b => b.classList.toggle('chip-active', b.dataset.cat === cat));
      applyFilters();
    }

    function toggleOnlyFavs() {
      state.onlyFavs = !state.onlyFavs;
      document.getElementById('btn-only-favs').classList.toggle('chip-active', state.onlyFavs);
      applyFilters();
    }

    function toggleFridge(item) {
      if (state.fridge.has(item)) state.fridge.delete(item);
      else state.fridge.add(item);
      document.querySelectorAll('.fridge-chip').forEach(b => b.classList.toggle('chip-active', state.fridge.has(b.dataset.fridge)));
      const clearBtn = document.getElementById('btn-clear-fridge');
      document.getElementById('fridge-selected-count').textContent = state.fridge.size;
      clearBtn.classList.toggle('hidden', state.fridge.size === 0);
      applyFilters();
    }

    function clearFridge() {
      state.fridge.clear();
      document.querySelectorAll('.fridge-chip').forEach(b => b.classList.remove('chip-active'));
      document.getElementById('btn-clear-fridge').classList.add('hidden');
      applyFilters();
    }

    function setScale(s) {
      state.scale = s;
      document.querySelectorAll('.scale-btn').forEach(b => {
        b.classList.remove('bg-[#FF4500]', 'text-white');
        b.classList.add('text-gray-300');
      });
      const act = document.getElementById(`scale-btn-${s}`);
      if (act) { act.classList.add('bg-[#FF4500]', 'text-white'); act.classList.remove('text-gray-300'); }
      document.getElementById('scale-status-label').textContent = s === 1 ? 'Escala: 1x (Porção Individual)' : `Escala: ${s}x (${s} porções)`;
      applyFilters();
    }

    function formatScaledQty(ing, scale) {
      if (scale === 1) return `${ing.medida_caseira} (${ing.ml_g})`;
      const total = ing.qtd * scale;
      const fmt = Number.isInteger(total) ? total : total.toFixed(1);
      if (ing.un === 'ml' && total >= 100) {
        const copos = (total / 190).toFixed(1).replace('.0', '');
        return `${fmt} ml (~${copos} copo amer.)`;
      }
      return `${fmt} ${ing.un}`;
    }

    function getDrinkImage(r) {
      const num = String(r.numero).padStart(2, '0');
      return `img/drinks/drink_${num}.webp`;
    }
    function getCategoryImage(catId) {
      const cat = DB.categorias.find(c => c.id === catId);
      return cat ? cat.imagem : 'img/cat_01_classicos_bar.webp';
    }

    function applyFilters() {
      const q = (document.getElementById('search-input').value || '').trim().toLowerCase();
      let list = DB.receitas.map(r => {
        // Compute fridge match
        const keys = r.ingredientes.map(i => i.chave).filter(k => k !== 'gelo');
        let matched = 0;
        let missing = [];
        if (state.fridge.size > 0) {
          keys.forEach(k => {
            if (state.fridge.has(k)) matched++;
            else missing.push(k);
          });
        }
        return { ...r, _matched: matched, _totalKeys: keys.length, _missing: missing };
      });

      list = list.filter(r => {
        if (state.category !== 'all' && r.categoria_id !== state.category) return false;
        if (state.occasion !== 'all' && !r.ocasioes.includes(state.occasion)) return false;
        if (state.onlyFavs && !state.favs.has(r.id)) return false;
        if (q) {
          const hay = (r.nome + ' ' + r.subtitulo + ' ' + r.ingredientes.map(i => i.nome).join(' ')).toLowerCase();
          if (!hay.includes(q)) return false;
        }
        if (state.fridge.size > 0 && r._matched === 0) return false;
        return true;
      });

      if (state.fridge.size > 0) {
        list.sort((a, b) => (a._missing.length - b._missing.length) || (b._matched - a._matched));
      }

      document.getElementById('results-count').textContent = list.length;
      document.getElementById('fav-count').textContent = state.favs.size;
      renderRecipes(list);
    }

    function renderRecipes(list) {
      const grid = document.getElementById('recipes-grid');
      if (!list.length) {
        grid.innerHTML = `<div class="col-span-full bg-[#111111] border border-white/10 rounded-2xl p-8 text-center text-sm text-gray-400">Nenhum drink encontrado com esses filtros. Experimente limpar a busca ou selecionar mais itens da geladeira.</div>`;
        return;
      }

      grid.innerHTML = list.map(r => {
        const isFav = state.favs.has(r.id);
        const inList = state.shoppingDrinks.has(r.id);
        const eco = (r.custo_bar - r.custo_casa).toFixed(2);
        let fridgeBadge = '';
        if (state.fridge.size > 0) {
          if (r._missing.length === 0) {
            fridgeBadge = `<span class="inline-block bg-emerald-500/20 border border-emerald-500/40 text-emerald-300 text-[10px] font-mono px-2 py-0.5 rounded-full">✓ VOCÊ JÁ TEM TUDO!</span>`;
          } else {
            fridgeBadge = `<span class="inline-block bg-[#FF4500]/15 border border-[#FF4500]/40 text-[#ffe0e0] text-[10px] font-mono px-2 py-0.5 rounded-full">Falta: ${r._missing.join(', ')}</span>`;
          }
        }

        return `
        <article class="bg-[#111111] border border-white/10 hover:border-[#FF4500]/45 transition-colors rounded-2xl overflow-hidden flex flex-col justify-between">
          <div>
            <div class="relative h-36 bg-black overflow-hidden">
              <img src="${getDrinkImage(r)}" onerror="this.onerror=null;this.src='${getCategoryImage(r.categoria_id)}'" decoding="async" alt="${r.nome}" class="w-full h-full object-cover opacity-85" />
              <div class="absolute inset-0 bg-gradient-to-t from-[#111111] via-[#111111]/30 to-transparent"></div>
              <div class="absolute top-2.5 left-3 right-3 flex items-center justify-between gap-2">
                <span class="font-mono text-[10px] bg-black/75 backdrop-blur-sm text-[#ffe0e0] border border-white/15 px-2.5 py-0.5 rounded-full">
                  #${String(r.numero).padStart(2,'0')} · ${r.tempo_min} MIN · ${r.ingredientes.length} ITENS
                </span>
                <button onclick="toggleFav('${r.id}')" class="w-8 h-8 rounded-full bg-black/70 border border-white/15 flex items-center justify-center ${isFav ? 'text-[#FF4500]' : 'text-gray-400'}">
                  <iconify-icon icon="${isFav ? 'lucide:star' : 'lucide:star'}" class="text-sm"></iconify-icon>
                </button>
              </div>
              <div class="absolute bottom-2.5 left-3 right-3 flex items-end justify-between gap-2">
                <div>
                  <span class="text-[10px] font-mono text-[#FF4500] block">${r.categoria_nome}</span>
                  <h3 class="font-serif text-lg font-bold text-white leading-tight">${r.nome}</h3>
                </div>
                <div class="text-right font-mono bg-black/80 border border-[#FF4500]/40 rounded-lg px-2 py-1 flex-shrink-0">
                  <span class="text-[9px] text-red-400 line-through block">Bar R$ ${r.custo_bar.toFixed(0)}</span>
                  <strong class="text-xs text-emerald-400">R$ ${r.custo_casa.toFixed(2)}</strong>
                </div>
              </div>
            </div>

            <div class="p-4 space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-1.5">
                <span class="text-[11px] text-gray-400">${r.subtitulo}</span>
                ${fridgeBadge}
              </div>

              <div class="bg-[#181818] border border-white/10 rounded-xl p-3 space-y-1.5">
                <div class="flex justify-between items-center text-[10px] font-mono text-[#FF4500] uppercase">
                  <span>Ingredientes (${state.scale}x)</span>
                  <span class="text-gray-400">Economia R$ ${eco}/copo</span>
                </div>
                <ul class="text-xs space-y-1">
                  ${r.ingredientes.map(ing => `
                    <li class="flex justify-between gap-2 border-b border-white/5 pb-1 last:border-0 last:pb-0">
                      <span class="text-gray-200">${ing.nome}</span>
                      <span class="font-mono text-[11px] text-[#ffe0e0] text-right flex-shrink-0">${formatScaledQty(ing, state.scale)}</span>
                    </li>
                  `).join('')}
                </ul>
              </div>

              <div class="text-[11px] text-gray-400 flex flex-wrap gap-x-3 gap-y-1">
                <span>🥃 <strong class="text-gray-200">${r.copo}</strong></span>
                <span>🧰 <strong class="text-gray-200">${r.utensilio}</strong></span>
              </div>
            </div>
          </div>

          <div class="px-4 pb-4 pt-1 flex items-center gap-2">
            <button onclick="openQuickPrep('${r.id}')" class="flex-1 bg-[#FF4500] hover:bg-[#e03d00] text-white text-xs font-semibold py-2.5 px-3 rounded-xl flex items-center justify-center gap-1.5 active:scale-95 transition-all">
              <iconify-icon icon="lucide:zap"></iconify-icon>
              <span>Modo Preparo Rápido</span>
            </button>
            <button onclick="toggleShoppingDrink('${r.id}')" class="px-3 py-2.5 rounded-xl border text-xs font-semibold flex items-center gap-1.5 ${inList ? 'bg-emerald-950/60 border-emerald-500/40 text-emerald-300' : 'bg-[#181818] border-white/15 text-gray-200 hover:border-[#FF4500]'}">
              <iconify-icon icon="${inList ? 'lucide:check' : 'lucide:plus'}"></iconify-icon>
              <span>${inList ? 'Na Lista' : 'Lista'}</span>
            </button>
          </div>
        </article>
        `;
      }).join('');
    }

    function toggleFav(id) {
      if (state.favs.has(id)) state.favs.delete(id); else state.favs.add(id);
      localStorage.setItem('bdb_favs', JSON.stringify([...state.favs]));
      applyFilters();
    }

    function toggleShoppingDrink(id) {
      if (state.shoppingDrinks.has(id)) state.shoppingDrinks.delete(id); else state.shoppingDrinks.add(id);
      localStorage.setItem('bdb_shop_drinks', JSON.stringify([...state.shoppingDrinks]));
      updateShoppingListUI();
      applyFilters();
    }

    function clearShoppingList() {
      state.shoppingDrinks.clear();
      state.checkedItems = {};
      localStorage.setItem('bdb_shop_drinks', '[]');
      localStorage.setItem('bdb_shop_checks', '{}');
      updateShoppingListUI();
      applyFilters();
    }

    function toggleShopCheck(key) {
      state.checkedItems[key] = !state.checkedItems[key];
      localStorage.setItem('bdb_shop_checks', JSON.stringify(state.checkedItems));
      updateShoppingListUI();
    }

    function updateShoppingListUI() {
      document.getElementById('header-list-count').textContent = state.shoppingDrinks.size;
      const pillsEl = document.getElementById('selected-drinks-pills');
      const listEl = document.getElementById('shopping-list-container');

      const selected = DB.receitas.filter(r => state.shoppingDrinks.has(r.id));
      if (!selected.length) {
        pillsEl.innerHTML = '';
        listEl.innerHTML = `<div class="bg-[#181818] border border-white/10 rounded-xl p-5 text-center text-xs text-gray-400">Nenhum drink selecionado ainda. Toque em <strong>"+ Lista"</strong> em qualquer drink para gerar sua lista de mercado automática!</div>`;
        return;
      }

      pillsEl.innerHTML = selected.map(r => `
        <span class="inline-flex items-center gap-1.5 bg-[#181818] border border-[#FF4500]/35 text-[#ffe0e0] text-[11px] px-2.5 py-1 rounded-full">
          ${r.nome}
          <button onclick="toggleShoppingDrink('${r.id}')" class="text-gray-400 hover:text-white">✕</button>
        </span>
      `).join('');

      // Group by aisle
      const groups = {};
      selected.forEach(r => {
        r.ingredientes.forEach(ing => {
          const aisle = ing.corredor || 'Outros';
          if (!groups[aisle]) groups[aisle] = {};
          const k = ing.chave;
          if (!groups[aisle][k]) {
            groups[aisle][k] = { nome: ing.nome, drinks: new Set(), qtdTotal: 0, un: ing.un };
          }
          groups[aisle][k].drinks.add(r.nome);
          groups[aisle][k].qtdTotal += ing.qtd * state.scale;
        });
      });

      listEl.innerHTML = Object.entries(groups).map(([aisle, items]) => `
        <div class="bg-[#181818] border border-white/10 rounded-xl p-3.5 space-y-2">
          <div class="text-[10px] font-mono uppercase tracking-wider text-[#FF4500]">${aisle}</div>
          ${Object.entries(items).map(([k, info]) => {
            const checked = !!state.checkedItems[k];
            const qtdStr = Number.isInteger(info.qtdTotal) ? info.qtdTotal : info.qtdTotal.toFixed(1);
            return `
            <label class="flex items-start gap-2.5 text-xs cursor-pointer py-1 border-b border-white/5 last:border-0">
              <input type="checkbox" ${checked ? 'checked' : ''} onchange="toggleShopCheck('${k}')" class="mt-0.5 accent-[#FF4500] w-4 h-4 rounded" />
              <div class="flex-1 ${checked ? 'line-through text-gray-500' : 'text-gray-200'}">
                <div class="flex justify-between gap-2">
                  <strong class="capitalize">${k}</strong>
                  <span class="font-mono text-[#ffe0e0]">~${qtdStr} ${info.un}</span>
                </div>
                <span class="text-[10px] text-gray-500">Para: ${[...info.drinks].join(', ')}</span>
              </div>
            </label>
            `;
          }).join('')}
        </div>
      `).join('');
    }

    function copyShoppingList() {
      const selected = DB.receitas.filter(r => state.shoppingDrinks.has(r.id));
      if (!selected.length) return;
      let txt = `🍹 *LISTA BAR DE BOLSO (${selected.length} drinks · escala ${state.scale}x)*\n\n`;
      const itemsMap = {};
      selected.forEach(r => r.ingredientes.forEach(ing => {
        if (!itemsMap[ing.chave]) itemsMap[ing.chave] = { qtd: 0, un: ing.un, aisle: ing.corredor };
        itemsMap[ing.chave].qtd += ing.qtd * state.scale;
      }));
      Object.entries(itemsMap).forEach(([k, v]) => {
        txt += `☐ ${k} (${Number.isInteger(v.qtd) ? v.qtd : v.qtd.toFixed(1)} ${v.un})\n`;
      });
      navigator.clipboard?.writeText(txt);
      const lbl = document.getElementById('copy-list-label');
      lbl.textContent = '✓ Lista Copiada!';
      setTimeout(() => lbl.textContent = 'Copiar Lista Completa para WhatsApp', 2000);
    }

    // Modo Preparo Rápido
    let qpInterval = null;
    let qpSeconds = 180;

    function openQuickPrep(id) {
      const r = DB.receitas.find(x => x.id === id);
      if (!r) return;
      document.getElementById('qp-cat').textContent = `DRINK #${String(r.numero).padStart(2,'0')} · ${r.categoria_nome}`;
      document.getElementById('qp-title').textContent = r.nome;
      document.getElementById('qp-copo').textContent = `🥃 ${r.copo}`;
      document.getElementById('qp-utensilio').textContent = `🧰 ${r.utensilio}`;
      document.getElementById('qp-cost').textContent = `R$ ${r.custo_casa.toFixed(2)}/copo (Bar: R$ ${r.custo_bar.toFixed(0)})`;
      document.getElementById('qp-scale-badge').textContent = `${state.scale}x`;
      document.getElementById('qp-tip').textContent = r.dica_anfitriao;
      document.getElementById('qp-sub').textContent = r.substituicao;

      document.getElementById('qp-ingredients').innerHTML = r.ingredientes.map(ing => `
        <li class="flex justify-between items-center gap-3 border-b border-white/10 pb-2 last:border-0 last:pb-0">
          <span class="text-white font-medium">${ing.nome}</span>
          <strong class="font-mono text-[#FF4500] text-right">${formatScaledQty(ing, state.scale)}</strong>
        </li>
      `).join('');

      document.getElementById('qp-steps').innerHTML = r.passos.map((p, idx) => `
        <label class="flex items-start gap-3.5 bg-[#111111] border border-white/15 rounded-2xl p-4 cursor-pointer hover:border-[#FF4500]/50">
          <input type="checkbox" class="mt-1 w-5 h-5 accent-[#FF4500] flex-shrink-0" />
          <div>
            <span class="text-[10px] font-mono uppercase text-[#FF4500] block mb-0.5">Etapa ${idx + 1} de 3</span>
            <p class="text-sm sm:text-base text-white leading-relaxed">${p}</p>
          </div>
        </label>
      `).join('');

      resetQpTimer();
      const modal = document.getElementById('quick-prep-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      if (navigator.wakeLock) navigator.wakeLock.request('screen').catch(() => {});
    }

    function closeQuickPrep() {
      resetQpTimer();
      const modal = document.getElementById('quick-prep-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    function toggleQpTimer() {
      const btn = document.getElementById('qp-timer-btn');
      if (qpInterval) {
        clearInterval(qpInterval); qpInterval = null; btn.textContent = 'Continuar';
        return;
      }
      btn.textContent = 'Pausar';
      qpInterval = setInterval(() => {
        if (qpSeconds <= 0) { clearInterval(qpInterval); qpInterval = null; btn.textContent = 'Pronto!'; return; }
        qpSeconds--;
        const m = String(Math.floor(qpSeconds / 60)).padStart(2, '0');
        const s = String(qpSeconds % 60).padStart(2, '0');
        document.getElementById('qp-timer-display').textContent = `${m}:${s}`;
      }, 1000);
    }

    function resetQpTimer() {
      clearInterval(qpInterval); qpInterval = null; qpSeconds = 180;
      document.getElementById('qp-timer-display').textContent = '03:00';
      document.getElementById('qp-timer-btn').textContent = 'Iniciar';
    }

    // Calculadora de Economia
    function updateEconomyCalc() {
      const q = parseFloat(document.getElementById('calc-qtd').value);
      const b = parseFloat(document.getElementById('calc-bar').value);
      const c = parseFloat(document.getElementById('calc-casa').value);
      document.getElementById('calc-val-qtd').textContent = `${q} drinks`;
      document.getElementById('calc-val-bar').textContent = `R$ ${b}`;
      document.getElementById('calc-val-casa').textContent = `R$ ${c.toFixed(2)}`;
      const barMes = q * b * 4;
      const casaMes = q * c * 4;
      const ecoMes = barMes - casaMes;
      document.getElementById('res-bar-mes').textContent = `R$ ${Math.round(barMes).toLocaleString('pt-BR')}`;
      document.getElementById('res-casa-mes').textContent = `R$ ${Math.round(casaMes).toLocaleString('pt-BR')}`;
      document.getElementById('res-eco-mes').textContent = `R$ ${Math.round(ecoMes).toLocaleString('pt-BR')}`;
      document.getElementById('res-eco-ano').textContent = `Equivale a R$ ${Math.round(ecoMes * 12).toLocaleString('pt-BR')} economizados por ano`;
    }

    // Bônus 1: Conversor
    function updateMeasureConv() {
      const ml = parseFloat(document.getElementById('conv-ml').value);
      document.getElementById('conv-ml-label').textContent = `${ml} ml`;
      document.getElementById('conv-colher').textContent = `${(ml / 15).toFixed(1).replace('.0','')} colheres`;
      document.getElementById('conv-copo').textContent = `${(ml / 190).toFixed(2)} copo`;
      document.getElementById('conv-cha').textContent = `${(ml / 5).toFixed(0)} colheres`;
    }

    // Bônus 2: Substituições
    const SUBS = {
      siciliano: { troca: 'Limão Taiti + casca de laranja', regra: 'Use 20% menos limão Taiti (mais ácido) + 1 tira de casca de laranja para dar aroma floral.' },
      tonica: { troca: 'Água com gás + limão (+ 1 col. chá Campari opcional)', regra: 'Para versão alcoólica seca ou sem álcool refrescante, mantém efervescência e leve amargor.' },
      xarope: { troca: 'Açúcar refinado ou Mel diluído (2:1 em água)', regra: '15 ml xarope = 1 colher de sopa rasa de açúcar mexida antes no suco cítrico.' },
      bitter: { troca: '1 col. chá de Campari ou pitada de cravo/canela', regra: 'Entrega a camada herbal amarga que corta a doçura em drinks como Fitzgerald e Old Fashioned.' },
      cointreau: { troca: 'Suco de laranja fresco + casca torcida', regra: 'Troque 20 ml de licor por 25 ml de suco de laranja + casca torcida sobre o copo.' },
      groselha: { troca: 'Geleia de morango ou suco de cranberry', regra: '1 col. sopa de geleia diluída em 1 col. de água dá cor rubi sem gosto artificial.' },
      ginger: { troca: 'Gengibre ralado + mel + água com gás', regra: '1 col. chá de gengibre ralado + 1 col. sopa mel + 100 ml água com gás.' },
      espumante: { troca: 'Vinho branco seco + água com gás', regra: 'Misture 70% vinho branco gelado com 30% água com gás na hora de servir.' },
      hortela: { troca: 'Manjericão fresco ou Alecrim', regra: 'Manjericão combina com frutas vermelhas/maracujá; alecrim com gin e cítricos.' }
    };
    function showSubstitution() {
      const k = document.getElementById('sub-select').value;
      const s = SUBS[k];
      document.getElementById('sub-result').innerHTML = `
        <div class="text-[#FF4500] font-bold">Substitua por: ${s.troca}</div>
        <p class="text-gray-300 leading-relaxed">${s.regra}</p>
      `;
    }

    // Bônus 3: Checklist Anfitrião
    const HOST_PRESETS = {
      2: { gelo: '1 saco 2 kg (ou 3 formas)', garrafas: '1 garrafa base (sobra 60%)', mixers: '3 latas tônica/água c/ gás', frutas: '4 limões + 1 fruta', copos: '4 copos' },
      6: { gelo: '1 saco de 5 kg + 1 p/ balde', garrafas: '2 garrafas base', mixers: '12 latas tônica + 2L gás', frutas: '12–15 limões + 2 frutas', copos: '12 copos' },
      12: { gelo: '2 a 3 sacos de 5 kg', garrafas: '3 a 4 garrafas base', mixers: '24 latas tônica + 4L gás', frutas: '25–30 limões + 3 frutas', copos: '20 copos' }
    };
    const HOST_ITEMS = [
      'Gelar tônica, água com gás e espumantes 2h antes',
      'Cortar rodelas de limão/laranja em pote fechado',
      'Separar colher de sopa + pote com tampa na bancada',
      'Encher o copo inteiro de gelo antes do líquido'
    ];
    function setHostSize(n) {
      document.querySelectorAll('.host-btn').forEach(b => {
        b.classList.remove('bg-[#FF4500]', 'text-white');
        b.classList.add('bg-[#181818]', 'text-gray-300');
      });
      const act = document.getElementById(`host-btn-${n}`);
      if (act) { act.classList.add('bg-[#FF4500]', 'text-white'); act.classList.remove('bg-[#181818]', 'text-gray-300'); }
      const p = HOST_PRESETS[n];
      document.getElementById('host-quantities').innerHTML = `
        <div class="flex justify-between"><span class="text-gray-400">Gelo:</span><strong class="text-white font-mono">${p.gelo}</strong></div>
        <div class="flex justify-between"><span class="text-gray-400">Destilados:</span><strong class="text-white font-mono">${p.garrafas}</strong></div>
        <div class="flex justify-between"><span class="text-gray-400">Mixers:</span><strong class="text-white font-mono">${p.mixers}</strong></div>
        <div class="flex justify-between"><span class="text-gray-400">Frutas:</span><strong class="text-white font-mono">${p.frutas}</strong></div>
        <div class="flex justify-between"><span class="text-gray-400">Copos:</span><strong class="text-[#ffe0e0] font-mono">${p.copos}</strong></div>
      `;
    }
    function renderHostChecklist() {
      document.getElementById('host-checklist').innerHTML = HOST_ITEMS.map((txt, i) => `
        <label class="flex items-start gap-2 cursor-pointer text-gray-300">
          <input type="checkbox" ${state.hostChecks[i] ? 'checked' : ''} onchange="toggleHostChk(${i})" class="mt-0.5 accent-[#FF4500]" />
          <span>${txt}</span>
        </label>
      `).join('');
    }
    function toggleHostChk(i) {
      state.hostChecks[i] = !state.hostChecks[i];
      localStorage.setItem('bdb_host_checks', JSON.stringify(state.hostChecks));
    }

    // Cardápio da Casa
    function renderGuestMenuSelector() {
      const el = document.getElementById('guest-menu-preview');
      el.innerHTML = DB.receitas.map(r => {
        const sel = state.menuSelection.has(r.id);
        return `
        <button onclick="toggleMenuDrink('${r.id}')" class="text-left p-3 rounded-xl border transition-all ${sel ? 'bg-[#FF4500]/15 border-[#FF4500] text-white' : 'bg-[#181818] border-white/10 text-gray-400'}">
          <div class="flex justify-between items-center text-[10px] font-mono">
            <span class="text-[#FF4500]">#${String(r.numero).padStart(2,'0')}</span>
            <span>${sel ? '✓ NO CARDÁPIO' : '+ INCLUIR'}</span>
          </div>
          <div class="font-serif font-bold text-sm text-white mt-0.5">${r.nome}</div>
        </button>
        `;
      }).join('');
    }
    function toggleMenuDrink(id) {
      if (state.menuSelection.has(id)) state.menuSelection.delete(id);
      else if (state.menuSelection.size < 8) state.menuSelection.add(id);
      localStorage.setItem('bdb_menu_sel', JSON.stringify([...state.menuSelection]));
      renderGuestMenuSelector();
    }
    function openGuestMenuFullscreen() {
      const items = DB.receitas.filter(r => state.menuSelection.has(r.id));
      document.getElementById('guest-menu-fullscreen-items').innerHTML = items.map(r => `
        <div class="bg-[#111111] border border-white/15 rounded-2xl p-5 flex justify-between items-center gap-4">
          <div>
            <span class="text-[10px] font-mono text-[#FF4500] uppercase">${r.categoria_nome}</span>
            <h3 class="font-serif text-xl font-bold text-white">${r.nome}</h3>
            <p class="text-xs text-gray-400 mt-1">${r.ingredientes.map(i => i.chave).join(' · ')}</p>
          </div>
          <button onclick="openQuickPrep('${r.id}')" class="bg-[#FF4500] text-white text-xs font-semibold px-3.5 py-2 rounded-xl flex-shrink-0">Preparar</button>
        </div>
      `).join('');
      document.getElementById('guest-menu-modal').classList.remove('hidden');
    }

    // Tabs
    function switchTab(id) {
      document.querySelectorAll('.tab-panel').forEach(p => p.classList.add('hidden'));
      document.getElementById(id).classList.remove('hidden');
      document.querySelectorAll('.tab-pill').forEach(b => b.classList.toggle('active', (b.getAttribute('onclick') || '').includes(id)));
      document.querySelectorAll('.bnav-item').forEach(b => b.classList.toggle('active', b.id === `bnav-${id}`));
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Splash
    let introClosed = false;
    function closeAppIntro() {
      if (introClosed) return;
      introClosed = true;
      const s = document.getElementById('app-intro-splash');
      if (s) { s.classList.add('opacity-0', 'pointer-events-none'); setTimeout(() => s.classList.add('hidden'), 500); }
    }
    function runIntro() {
      const bar = document.getElementById('intro-progress-bar');
      const pct = document.getElementById('intro-pct-text');
      const txt = document.getElementById('intro-status-text');
      [
        { p: 45, t: 'Carregando 54 receitas...', d: 220 },
        { p: 80, t: 'Calibrando filtro de geladeira...', d: 550 },
        { p: 100, t: 'Bar pronto! 🍸', d: 900 }
      ].forEach(s => setTimeout(() => {
        if (introClosed) return;
        bar.style.width = s.p + '%'; pct.textContent = s.p + '%'; txt.textContent = s.t;
      }, s.d));
      setTimeout(closeAppIntro, 1300);
    }

    // PWA Install
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => navigator.serviceWorker.register('./sw.js').catch(() => {}));
    }
    let deferredPrompt = null;
    window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); deferredPrompt = e; });
    document.getElementById('pwa-install-btn').addEventListener('click', () => {
      const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent);
      if (isIOS) {
        document.getElementById('ios-install-modal').classList.remove('hidden');
        document.getElementById('ios-install-modal').classList.add('flex');
      } else if (deferredPrompt) {
        deferredPrompt.prompt();
      } else {
        alert('No menu do seu navegador (⋮), toque em "Instalar aplicativo" ou "Adicionar à tela inicial".');
      }
    });
    document.getElementById('ios-modal-close').addEventListener('click', () => {
      document.getElementById('ios-install-modal').classList.add('hidden');
    });

    document.addEventListener('DOMContentLoaded', () => {
      initFiltersUI();
      applyFilters();
      updateShoppingListUI();
      updateEconomyCalc();
      updateMeasureConv();
      showSubstitution();
      setHostSize(6);
      renderHostChecklist();
      renderGuestMenuSelector();
      runIntro();
    });
  </script>
</body>
</html>
"""

OUT_PATH.write_text(html.replace("__RECEITAS_JSON__", receitas_json), encoding="utf-8")
print(f"Pack Anfitrião Pro VIP PWA gerado em {OUT_PATH}")
