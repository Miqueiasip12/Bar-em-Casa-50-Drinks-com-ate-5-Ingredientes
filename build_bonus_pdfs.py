from pathlib import Path

OUT_DIR = Path(r"D:\PRODUTOS\Bar em Casa — 50+ Drinks com até 5 Ingredientes\03-pack-anfitriao-pro-vip")
BONUSES_DIR = OUT_DIR / "bonus-pdfs"
BONUSES_DIR.mkdir(parents=True, exist_ok=True)

COMMON_CSS = """
  :root {
    --bg: #050505; --surface: #111111; --surface-light: #181818;
    --accent: #FF4500; --warm-cream: #ffe0e0; --text: #f4f4f5; --muted: #a1a1aa;
    --border: rgba(255,255,255,0.12);
  }
  @page { size: A4 portrait; margin: 11mm 13mm 12mm 13mm; background: #050505; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: #050505; color: var(--text); font-family: 'Inter', sans-serif; font-size: 8.6pt; line-height: 1.44; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  h1, h2, h3, h4 { font-family: 'Playfair Display', serif; color: #fff; }
  .mono { font-family: 'JetBrains Mono', monospace; }
  .accent { color: var(--accent); }
  .page { min-height: 272mm; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; }
  .page:last-child { page-break-after: avoid; }
  .doc-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1.5px solid var(--accent); padding-bottom: 2.5mm; margin-bottom: 4mm; }
  .doc-header-title { font-family: 'JetBrains Mono', monospace; font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.1em; color: var(--warm-cream); }
  .doc-header-badge { font-family: 'JetBrains Mono', monospace; font-size: 7pt; font-weight: 700; color: var(--accent); }
  .page-foot { border-top: 1px solid var(--border); padding-top: 2mm; margin-top: 3mm; text-align: right; font-family: 'JetBrains Mono', monospace; font-size: 7pt; color: var(--muted); }
  .hero-box { display: grid; grid-template-columns: 64mm 1fr; gap: 4mm; background: var(--surface); border: 1px solid rgba(255,69,0,0.4); border-radius: 10px; overflow: hidden; margin-bottom: 4mm; align-items: center; }
  .hero-box img { width: 100%; height: 38mm; object-fit: cover; display: block; }
  .hero-box-txt { padding: 3mm 4mm 3mm 0; }
  .badge-orange { display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 6.8pt; font-weight: 700; color: var(--accent); background: rgba(255,69,0,0.14); border: 1px solid rgba(255,69,0,0.35); padding: 2px 8px; border-radius: 999px; margin-bottom: 1.5mm; }
  .hero-box-txt h1 { font-size: 16pt; line-height: 1.15; margin-bottom: 1.5mm; }
  .hero-box-txt p { font-size: 8pt; color: #d4d4d8; }
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 3.5mm 4.5mm; margin-bottom: 3.5mm; }
  .two-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm; }
  table.data-table { width: 100%; border-collapse: collapse; font-size: 8pt; background: var(--surface); }
  table.data-table th { background: var(--surface-light); color: var(--warm-cream); text-align: left; padding: 5px 7px; border-bottom: 1.5px solid var(--accent); font-family: 'JetBrains Mono', monospace; font-size: 7pt; text-transform: uppercase; }
  table.data-table td { padding: 4.5px 7px; border-bottom: 1px solid var(--border); color: #e4e4e7; }
  .tip-box { background: rgba(255,69,0,0.09); border: 1px solid rgba(255,69,0,0.35); border-left: 4px solid var(--accent); border-radius: 8px; padding: 3mm 4mm; font-size: 8pt; color: var(--warm-cream); }
"""

def wrap_html(title, body):
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Playfair+Display:wght@600;700;800&display=swap" rel="stylesheet">
<style>{COMMON_CSS}</style></head><body>{body}</body></html>"""

# BÔNUS 1
b1_body = """
<div class="page">
  <div>
    <div class="doc-header">
      <span class="doc-header-title">Bônus VIP 01 • Pack Anfitrião Pro</span>
      <span class="doc-header-badge">MEDIDAS CASEIRAS SEM DOSADOR</span>
    </div>
    <div class="hero-box">
      <img src="../img/bonus_01_medidas_caseiras.webp" alt="Guia de Medidas Caseiras">
      <div class="hero-box-txt">
        <span class="badge-orange">BÔNUS 01 • GUIA VISUAL DE BANCADA</span>
        <h1>Guia de Medidas Caseiras Sem Dosador</h1>
        <p>Converta instantaneamente qualquer receita de bar (ml ou onças/oz) para colher de sopa, copo americano (190 ml) e xícara de cozinha.</p>
      </div>
    </div>

    <div class="card">
      <h3 style="font-size:11.5pt;margin-bottom:2mm">📏 Tabela Mestre de Conversão (ML ↔ Cozinha Brasileira)</h3>
      <table class="data-table">
        <thead><tr><th>Volume (ml)</th><th>Onças (oz)</th><th>Colher de Sopa / Chá</th><th>Copo Americano (190 ml)</th><th>Xícara de Chá (240 ml)</th></tr></thead>
        <tbody>
          <tr><td class="mono accent">5 ml</td><td class="mono">~1/6 oz</td><td><strong>1 colher de chá</strong></td><td>—</td><td>—</td></tr>
          <tr><td class="mono accent">15 ml</td><td class="mono">1/2 oz</td><td><strong>1 colher de sopa</strong></td><td>1 dedo fino (fundo)</td><td>—</td></tr>
          <tr><td class="mono accent">25 ml</td><td class="mono">3/4 oz</td><td><strong>1,5 colher de sopa</strong></td><td>~1/8 de copo</td><td>—</td></tr>
          <tr><td class="mono accent">30 ml</td><td class="mono">1 oz</td><td><strong>2 colheres de sopa</strong></td><td>1 dedo largo</td><td>1/8 de xícara</td></tr>
          <tr><td class="mono accent">50 ml</td><td class="mono">~1,7 oz</td><td><strong>3,5 colheres de sopa</strong></td><td><strong>1/4 de copo americano</strong></td><td>~1/5 de xícara</td></tr>
          <tr><td class="mono accent">60 ml</td><td class="mono">2 oz</td><td><strong>4 colheres de sopa</strong></td><td><strong>1/3 de copo americano</strong></td><td>1/4 de xícara</td></tr>
          <tr><td class="mono accent">100 ml</td><td class="mono">3,3 oz</td><td><strong>6,5 colheres de sopa</strong></td><td><strong>1/2 copo americano</strong></td><td>~2/5 de xícara</td></tr>
          <tr><td class="mono accent">150 ml</td><td class="mono">5 oz</td><td>10 colheres de sopa</td><td><strong>3/4 de copo americano</strong></td><td>2/3 de xícara</td></tr>
          <tr><td class="mono accent">200 ml</td><td class="mono">6,7 oz</td><td>—</td><td><strong>1 copo americano cheio</strong></td><td>5/6 de xícara</td></tr>
        </tbody>
      </table>
    </div>

    <div class="two-cols">
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">⏱️ Regra da Contagem sem Medidor ("Free Pour")</h3>
        <p style="font-size:8pt;color:#d4d4d8;margin-bottom:2mm">Se a garrafa tiver bico dosador ou você despejar em fio contínuo constante, conte mentalmente no ritmo de segundos:</p>
        <ul style="list-style:none;font-size:8pt;color:#e4e4e7;line-height:1.55">
          <li>• <strong>"1-e-2" (1,5s):</strong> ~25 ml (1/2 dose)</li>
          <li>• <strong>"1-e-2-e-3-e-4" (3s):</strong> ~50 ml (1 dose padrão)</li>
          <li>• <strong>Tampinha de garrafa PET comum:</strong> comporta exatamente <strong>5 ml</strong> (1 colher de chá)!</li>
          <li>• <strong>Copo de Shot (Cachaça):</strong> comporta <strong>50 a 60 ml</strong> (1 dose completa).</li>
        </ul>
      </div>
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">🍋 Rendimento Médio das Frutas</h3>
        <ul style="list-style:none;font-size:8pt;color:#e4e4e7;line-height:1.55">
          <li>• <strong>1 Limão Taiti médio:</strong> 25 a 30 ml de suco (~2 col. sopa)</li>
          <li>• <strong>1 Limão Siciliano médio:</strong> 35 a 45 ml de suco (~2,5 col. sopa)</li>
          <li>• <strong>1 Laranja Bahia ou Pera:</strong> 80 a 100 ml de suco (~1/2 copo)</li>
          <li>• <strong>1 Maracujá médio:</strong> 50 a 60 g de polpa com sementes (~3 col. sopa)</li>
        </ul>
      </div>
    </div>

    <div class="tip-box">
      <strong>💡 Dica para Nunca Errar:</strong> Para espremer o máximo de suco do limão sem fazer força, role o limão pressionando contra a bancada da pia por 5 segundos antes de cortar ao meio.
    </div>
  </div>
  <div class="page-foot">App Bar de Bolso VIP • Bônus 01: Guia de Medidas Caseiras Sem Dosador</div>
</div>
"""

# BÔNUS 2
b2_body = """
<div class="page">
  <div>
    <div class="doc-header">
      <span class="doc-header-title">Bônus VIP 02 • Pack Anfitrião Pro</span>
      <span class="doc-header-badge">SUBSTITUIÇÕES INTELIGENTES</span>
    </div>
    <div class="hero-box">
      <img src="../img/bonus_02_substituicoes.webp" alt="Guia Rápido de Substituições Inteligentes">
      <div class="hero-box-txt">
        <span class="badge-orange">BÔNUS 02 • SALVA-DRINKS DE MERCADO</span>
        <h1>Guia Rápido de Substituições Inteligentes</h1>
        <p>Faltou um ingrediente no mercado ou na geladeira? Use esta matriz exata para trocar sem perder o equilíbrio entre acidez, dulçor e aroma.</p>
      </div>
    </div>

    <div class="card">
      <h3 style="font-size:11.5pt;margin-bottom:2mm">🔄 Matriz de Trocas Imediatas (Sem Sair de Casa)</h3>
      <table class="data-table">
        <thead><tr><th>Se Faltar na Receita...</th><th>Substitua na Hora Por...</th><th>Proporção &amp; Observação</th></tr></thead>
        <tbody>
          <tr><td><strong>Limão Siciliano</strong></td><td>Limão Taiti + casca de laranja</td><td>Use <strong>20% menos</strong> Taiti (ele é mais ácido) + 1 tira de casca de laranja para dar o perfume floral.</td></tr>
          <tr><td><strong>Água Tônica</strong></td><td>Água com gás + gotas de limão + (1 col. chá Campari se quiser amargor)</td><td>Para versões sem álcool, água com gás + limão + uma lasca de casca de limão mantém o frescor.</td></tr>
          <tr><td><strong>Xarope Simples</strong></td><td>Açúcar refinado ou Mel (2:1 em água)</td><td>15 ml xarope = 1 colher de sopa rasa de açúcar mexida antes no suco cítrico.</td></tr>
          <tr><td><strong>Angostura / Bitter</strong></td><td>Campari ou Cravo + Canela</td><td>1 colher de chá de Campari ou 1 pitada de cravo moído dá a mesma camada herbal amarga.</td></tr>
          <tr><td><strong>Licor Cointreau / Triple Sec</strong></td><td>Suco de laranja + casca de laranja</td><td>Troque 20 ml de licor por 25 ml de suco de laranja natural + casca torcida no copo.</td></tr>
          <tr><td><strong>Groselha / Grenadine</strong></td><td>Geleia de morango ou suco de cranberry</td><td>1 colher de sopa de geleia batida com 1 colher de água substitui o xarope vermelho com sabor natural.</td></tr>
          <tr><td><strong>Ginger Beer / Ginger Ale</strong></td><td>Gengibre ralado + mel + água com gás</td><td>1 col. chá gengibre + 1 col. sopa mel + 100 ml água com gás supera refrigerantes prontos.</td></tr>
          <tr><td><strong>Espumante Brut</strong></td><td>Vinho branco seco + água com gás</td><td>Use 70% vinho branco gelado + 30% água com gás bem gelada.</td></tr>
          <tr><td><strong>Creme de Leite Fresco</strong></td><td>Creme de leite de caixinha (20% gordura)</td><td>Deixe a caixinha 30 min no congelador (sem congelar) antes de agitar no pote para dar corpo.</td></tr>
        </tbody>
      </table>
    </div>

    <div class="two-cols">
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">🍸 Troca Entre Destilados</h3>
        <ul style="list-style:none;font-size:7.9pt;color:#e4e4e7;line-height:1.5">
          <li>• <strong>Sem Rum Branco?</strong> Use Cachaça Prata (fica mais aromática) ou Vodka (fica mais neutra).</li>
          <li>• <strong>Sem Vodka?</strong> Use Gin para drinks cítricos ou Saquê para caipiroskas suaves.</li>
          <li>• <strong>Sem Tequila?</strong> Use Cachaça branca ou Gin em drinks como Paloma e Margarita (com limão e sal).</li>
        </ul>
      </div>
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">🌿 Troca de Ervas &amp; Aromáticos</h3>
        <ul style="list-style:none;font-size:7.9pt;color:#e4e4e7;line-height:1.5">
          <li>• <strong>Sem Hortelã?</strong> Use Manjericão (combina com morango, limão e maracujá).</li>
          <li>• <strong>Sem Alecrim?</strong> Use Tomilho fresco ou casca de limão siciliano.</li>
          <li>• <strong>Sem Fruta Fresca?</strong> Frutas congeladas de supermercado (morango, uva, manga) gelam o drink sem diluir!</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="page-foot">App Bar de Bolso VIP • Bônus 02: Guia Rápido de Substituições Inteligentes</div>
</div>
"""

# BÔNUS 3
b3_body = """
<div class="page">
  <div>
    <div class="doc-header">
      <span class="doc-header-title">Bônus VIP 03 • Pack Anfitrião Pro</span>
      <span class="doc-header-badge">CHECKLIST DO ANFITRIÃO EXPRESS</span>
    </div>
    <div class="hero-box">
      <img src="../img/bonus_03_checklist_anfitriao.webp" alt="Checklist do Anfitrião Express">
      <div class="hero-box-txt">
        <span class="badge-orange">BÔNUS 03 • PLANEJAMENTO SEM DESPERDÍCIO</span>
        <h1>Checklist do Anfitrião Express (2, 6 ou 12 Pessoas)</h1>
        <p>Contas exatas de gelo, garrafas, mixers e copos para receber sem faltar nada no meio da noite e sem gastar dinheiro à toa.</p>
      </div>
    </div>

    <div class="card">
      <h3 style="font-size:11.5pt;margin-bottom:2mm">📊 Tabela Pronta de Quantidades (Média de 3 a 4 Drinks por Pessoa)</h3>
      <table class="data-table">
        <thead><tr><th>Item da Lista</th><th>Encontro a 2 (6–8 drinks)</th><th>Reunião / 6 Amigos (20–24 drinks)</th><th>Festa / 12 Amigos (40–48 drinks)</th></tr></thead>
        <tbody>
          <tr><td><strong>Gelo em Cubos</strong></td><td class="mono">1 saco 2kg (ou 3 formas)</td><td class="mono"><strong>1 saco de 5 kg</strong> (+ 1 p/ balde)</td><td class="mono accent"><strong>2 a 3 sacos de 5 kg</strong></td></tr>
          <tr><td><strong>Destilado Base (750ml–1L)</strong></td><td class="mono">1 garrafa (sobra 60%)</td><td class="mono"><strong>2 garrafas</strong> (ex: 1 Gin + 1 Vodka)</td><td class="mono accent"><strong>3 a 4 garrafas</strong> variadas</td></tr>
          <tr><td><strong>Água Tônica / Com Gás</strong></td><td class="mono">3 latas / 1 garrafa 500ml</td><td class="mono"><strong>12 latas</strong> + 2L água com gás</td><td class="mono accent"><strong>24 latas</strong> + 4L água com gás</td></tr>
          <tr><td><strong>Limões (Taiti / Siciliano)</strong></td><td class="mono">4 unidades</td><td class="mono"><strong>12 a 15 unidades</strong></td><td class="mono accent"><strong>25 a 30 unidades</strong></td></tr>
          <tr><td><strong>Frutas Extras (Morango/Maracujá/Laranja)</strong></td><td class="mono">1 tipo (ex: 1 cxa morango)</td><td class="mono"><strong>2 tipos</strong> (ex: 2 cx morango + 3 maracujás)</td><td class="mono accent"><strong>3 tipos</strong> + 4 laranjas p/ rodelas</td></tr>
          <tr><td><strong>Copos Limpos na Bancada</strong></td><td class="mono">4 copos</td><td class="mono"><strong>10 a 12 copos</strong></td><td class="mono accent"><strong>20 copos</strong> (ou 2 copos/convidado)</td></tr>
        </tbody>
      </table>
    </div>

    <div class="two-cols">
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">⏱️ Cronograma Express (15 Min Antes de Chegarem)</h3>
        <ul style="list-style:none;font-size:8pt;color:#e4e4e7;line-height:1.55">
          <li>☐ <strong>15 min antes:</strong> Coloque tônica, água com gás, sucos e espumantes no fundo mais frio da geladeira.</li>
          <li>☐ <strong>10 min antes:</strong> Corte os limões e laranjas em rodelas e guarde num pote tampado na geladeira (não resseca).</li>
          <li>☐ <strong>5 min antes:</strong> Separe 1 colher de sopa, 1 pote com tampa, 1 pano de prato e açúcar/mel na bancada.</li>
          <li>☐ <strong>Na chegada:</strong> Faça o primeiro brinde com uma jarra da Categoria 6 se houver 6+ convidados!</li>
        </ul>
      </div>
      <div class="card">
        <h3 style="font-size:10.5pt;margin-bottom:1.5mm">🧠 Regra da Economia Inteligente</h3>
        <p style="font-size:8pt;color:#d4d4d8;line-height:1.5">
          <strong>Não compre 5 bebidas diferentes para uma festa de 6 pessoas.</strong> Escolha apenas <strong>2 bases</strong> (ex: Gin + Vodka ou Cachaça + Vinho Branco) e varie as frutas e mixers. Com 2 garrafas você prepara até <strong>18 combinações diferentes</strong> do App Bar de Bolso gastando metade do orçamento.
        </p>
      </div>
    </div>
  </div>
  <div class="page-foot">App Bar de Bolso VIP • Bônus 03: Checklist do Anfitrião Express</div>
</div>
"""

(BONUSES_DIR / "Bonus_01_Medidas_Caseiras_Sem_Dosador.html").write_text(wrap_html("Bônus 01 - Medidas Caseiras", b1_body), encoding="utf-8")
(BONUSES_DIR / "Bonus_02_Substituicoes_Inteligentes.html").write_text(wrap_html("Bônus 02 - Substituições Inteligentes", b2_body), encoding="utf-8")
(BONUSES_DIR / "Bonus_03_Checklist_Anfitriao_Express.html").write_text(wrap_html("Bônus 03 - Checklist Anfitrião Express", b3_body), encoding="utf-8")
print("HTMLs dos 3 Bônus gerados com sucesso!")
