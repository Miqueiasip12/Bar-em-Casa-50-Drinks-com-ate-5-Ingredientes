import asyncio
import shutil
import sys
from pathlib import Path
from playwright.async_api import async_playwright

sys.path.insert(0, r"D:\PRODUTOS\Bar em Casa — 50+ Drinks com até 5 Ingredientes\00-dados-mestres")
from pdf_render_helper import render_html_to_pdf

DIR = Path(r"D:\PRODUTOS\Bar em Casa — 50+ Drinks com até 5 Ingredientes\03-pack-anfitriao-pro-vip")
BONUSES_DIR = DIR / "bonus-pdfs"
PREVIEWS_DIR = DIR / "previews"

TARGETS = [
    (BONUSES_DIR / "Bonus_01_Medidas_Caseiras_Sem_Dosador.html", BONUSES_DIR / "Bonus_01_Medidas_Caseiras_Sem_Dosador.pdf", "bonus_01_p"),
    (BONUSES_DIR / "Bonus_02_Substituicoes_Inteligentes.html", BONUSES_DIR / "Bonus_02_Substituicoes_Inteligentes.pdf", "bonus_02_p"),
    (BONUSES_DIR / "Bonus_03_Checklist_Anfitriao_Express.html", BONUSES_DIR / "Bonus_03_Checklist_Anfitriao_Express.pdf", "bonus_03_p"),
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        for html_p, pdf_p, tag in TARGETS:
            await render_html_to_pdf(browser, html_p, pdf_p, PREVIEWS_DIR, tag)
        await browser.close()

    src_pdf = Path(r"D:\PRODUTOS\Bar em Casa — 50+ Drinks com até 5 Ingredientes\02-plano-digital-guia-completo-54-drinks\Guia_Completo_54_Drinks.pdf")
    if src_pdf.exists():
        dst_pdf = DIR / "Guia_Completo_54_Drinks_Backup_VIP.pdf"
        shutil.copy2(src_pdf, dst_pdf)
        print(f"Copied Backup PDF -> {dst_pdf.name} ({dst_pdf.stat().st_size / 1024:.1f} KB)")

if __name__ == "__main__":
    asyncio.run(main())
