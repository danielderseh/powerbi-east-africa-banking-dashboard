# Power BI: Banking and Macro Indicators, East Africa

Sample project on public World Bank data. Not client work.

A Power BI Desktop dashboard that compares Ethiopia, Kenya, Rwanda, Tanzania and Uganda from 2010 to 2024 on four indicators: inflation, GDP growth, private credit (% of GDP) and bank non-performing loans.

## GDP growth and inflation

![GDP growth and inflation by country](images/powerbi_trends.png)

## Private credit and non-performing loans

![Private credit and non-performing loans by country](images/powerbi_banking.png)

## Files

| File | What it is |
|---|---|
| `WorldBank_Banking.pbix` | The dashboard (open with Power BI Desktop) |
| `WorldBank_Banking.pdf` | All pages as a PDF, including the About page |
| `fetch_worldbank.py` | Script that gets the data from the World Bank Indicators API |
| `worldbank_data.csv` | The data used by the dashboard |
| `banking_theme.json` | Custom report theme |

## Data and honest limits

- Source: World Bank, World Development Indicators, retrieved on 12 October 2026. [Terms of use](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets). This project is not endorsed by or affiliated with the World Bank.
- Ethiopia has no private credit series in this dataset, and its non-performing loans cover only 2017 to 2021. Gaps are shown as missing, not as zero.
- Power BI Desktop only: not published to the Power BI cloud service, and no live database connection.
