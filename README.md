The share of each country's GDP that goes to workers as pay (including the self-employed's labour income), every year since 2004, ILO estimates for 189 countries and territories (coverage varies) and world regions. In the US it fell from 62% in 2004 to 55% in 2024; worldwide from 54% to 52.5%. From the International Labour Organization, updated annually.

## What stands out

- **American workers' share has shrunk.** The US labour income share fell from 62.0% of GDP in 2004 to 55.5% in 2024. Germany's was 62% in both years and France's 60%.
- **Worldwide, a slow slide.** The global labour share was 54.0% in 2004 and 52.5% in 2024; in high-income countries it fell from 57.4% to 54.3%.
- **Low-income countries are lowest.** The labour share was 38% of GDP in low-income countries in 2024.

## Data

### data/labour-income-share.csv

One row per country or region and year, 2004 to 2026 (6,329 rows; 189 countries and 87 ILO regions and income groups): the labour income share as a percent of GDP and the ILO's status flag for each value (imputed, model-based extrapolation, or empty where the ILO gives no flag).

## Caveats

- **Estimates, not national accounts.** These are ILO modelled estimates: the labour income of the self-employed is estimated, and many values are imputed. Recent years lean heavily on these: in 2024 only 26 of the 184 countries and territories reported carry no imputation or extrapolation flag (the US figure is imputed), and for 2025-2026, 93 of 184 country values are model-based extrapolations.
- **Compare within a country over time** rather than ranking countries: estimates for some countries are much less reliable than others.

## Source and licence

Source: International Labour Organization, ILOSTAT, "Labour income share as a percent of GDP -- ILO modelled estimates" (LAP_2GDP_NOC_RT_A), from the ILOSTAT API (https://rplumber.ilo.org/), downloaded 19 December 2026.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as ILOSTAT data are published. Please credit the ILO.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks ILOSTAT each month and rebuilds the CSV whenever the ILO changes its estimates (the series is revised about every one to two years), and commits it after the data gate passes.
