# Who claims the surplus? Incentives, costs and the multifunctional mandate of the Polish State Forests in European comparison

Article 1 (target: *Forest Policy and Economics*). Marek Giergiczny, Faculty of Economic Sciences, University of Warsaw.
Status: full draft (December 2026), ~29 pages; open items listed below.

## What the paper does

Compares PGL Lasy Państwowe (PL) with eight European state forest organisations (AT, CZ, DE-BY, FI, LT, LV, SE, SK) on staffing, costs and the use of surplus, 2015–2023/24, and adds a long PGL LP series 2008–2025 from the published financial reports. Framework: statutory multifunctional mandate → incentives (managerial discretion, retention in the forest fund, ratchet, market dominance, multitask) → economic evidence → implications for non-market forest functions.

Key results (see paper for details and caveats):
* PL employs 3.3 workers per 1000 ha (median of others 1.4); salaries are 26% of revenue (13%); EBIT 3.0 EUR/m³ (16.5).
* Panel FE: PL's EBIT responds to revenue much less than in the other organisations (γ = −0.35). Inference with one treated unit and nine clusters is weak (permutation rank, wild bootstrap p = 0.26).
* Long difference: of PL's revenue increase (+128 EUR/ha), 4.5% reached EBIT.
* Within PGL LP: 2020→22 revenue +6.3 bn PLN, KOZ +1.6 bn, forest fund 0.7→3.2 bn PLN; 2022→25 revenue −2.5 bn, KOZ still +0.3 bn (ratchet).
* Scale/market position: Spearman 0.80 between share of national forest managed and staffing (exact permutation p = 0.01, n = 9) – reported descriptively only, confounded with post-socialist history and governance.

## Repository layout

| Path | Contents |
|---|---|
| `main.tex`, `main.pdf` | Article (elsarticle, natbib/elsarticle-harv). Compile: pdflatex → bibtex → pdflatex ×2. |
| `theory.bib`, `sources.bib`, `seliga.bib`, `lit.bib`, `europa.bib` | Bibliography (theory; annual reports of the organisations; Seliga's comparisons; literature; report chapter sources). |
| `tab_means.tex` | Table of means (contents are also inlined in `main.tex`). |
| `fig/` | Figures 1–5 (PDF used by the paper, PNG previews). |
| `scripts/build_panel.py` | Builds the comparative panel from Seliga's comparison tables: `python scripts/build_panel.py data/seliga_xlsx data/panel.csv`. |
| `scripts/analysis.py` | Means by organisation (`data/means.csv`) and revenue slopes (`data/slopes.csv`). |
| `scripts/robust.py` | FE regressions with PL interaction, permutation inference (`data/fe_results.csv`), long differences (`data/longdiff.csv`). |
| `scripts/figs.py`, `scripts/fig_lp_long.py` | Figures 1–4 and Figure 5. |
| `scripts/sfg/` | Extraction of PGL LP financial-report data: `dec.py` (decodes font-shifted PDFs 2021–2025, +29 character shift), `blk.py` (revenue/cost block of the SFG reports → `blk.json`), `parse.py` (profit-and-loss statements → `rzis.json`). |
| `data/seliga_xlsx/` | A. Seliga's comparison tables with data sources (published in *Las Polski* / *Lesnická práce*, 2015–2024), shared by the author (permission to redistribute to be confirmed before making the repository public). |
| `data/sfg_extracts/` | Text extracted from the PGL LP *Sprawozdanie finansowo-gospodarcze* 2005–2025 and RZiS 2019–2025 (pdftotext / tesseract OCR for 2009, 2012, 2024), and the parsed JSON (`blk.json`, `rzis.json`, `odpis.json`), `lp_long.csv`. |
| `data/*.csv` | Analysis data: `panel.csv`, `panel_lc.csv` (local currency), `means.csv`, `slopes.csv`, `fe_results.csv`, `longdiff.csv`, `ratchet.csv`, `lp_long_public.csv` (PGL LP 2008–2025: revenue, KOZ, COGS, odpis, EBIT, forest fund, employment, wages), `market_share.csv` (share of national forest and private forest share by country), `sources_raw.txt` (source list from Seliga's tables). |

## Replication

```
pip install pandas numpy openpyxl statsmodels matplotlib
python scripts/build_panel.py data/seliga_xlsx data/panel.csv
python scripts/analysis.py
python scripts/robust.py
python scripts/figs.py
python scripts/fig_lp_long.py
```
Run from the repository root. The SFG extraction scripts in `scripts/sfg/` expect the original PDFs (public, from bip.lasy.gov.pl; ~150 MB, not included) and are kept for documentation; their outputs are in `data/sfg_extracts/`. `lp_long_public.csv` and `market_share.csv` were compiled from these extracts, PGL LP reports, GUS and national forest statistics (sources in the paper's Appendix A); no separate script.

## Data not used

Internal PGL LP data on forest-fund flows by district (`Przychody - v2.xlsb`) are confidential and were **not** used in any analysis in this paper or repository.

## Open items before submission

* Co-authors, e-mail, funding, competing interests (LP contract for the ecosystem-services report).
* Permission to cite results of the LP report (raportLP2026) and full reference details.
* Forest Act consolidated text (Dz.U.), Sejm 2006 bulletin number/date, NIK P/24/078 Polish title, Siry & Newman and Jiang bibliographic details.
* Consider A. Seliga as co-author; data-use acknowledgement.
* Optional: Forest Service headcount in 1990.
