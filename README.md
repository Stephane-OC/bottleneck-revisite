**English (US)** • [Français](README.fr.md) • [Portfolio](https://portfolio.stephane-dev.com/projets/bottleneck-revisite)

![BottleNeck • Fine wine spirit • Vineyard and sales data](assets/bottleneck.png)

# BottleNeck • Online sales and catalog quality

A €9.90 bottle sold 36 units. Its price looked ordinary, yet its sales volume stood out among similarly priced wines. That makes it a good candidate for a closer look. Was there a promotion, a large order, or a recording issue?

This project reconciles a wine retailer’s product catalog with its online sales. It gives the catalog team a list of records to fix and the sales team a separate list of unusual products to investigate.

[Business report](https://stephane-oc.github.io/bottleneck-revisite/rapport_ventes_bottleneck.html) • [Report with Python code](https://stephane-oc.github.io/bottleneck-revisite/) • [Download the Excel results](outputs/analyse_revisee.xlsx?raw=true) • [Notebook](analyse_ventes_bottleneck.ipynb) • [Methods and tests](documentation_bottleneck.pdf)

The reports, notebook, and supporting documents are in French. To view either report offline, download the repository and open [the technical report](docs/index.html) or [the business report](docs/rapport_ventes_bottleneck.html) in a browser.

## What the data shows

| Finding | What it means for the team |
| --- | --- |
| **714 of 825** products matched | 91 products had no web ID and 20 had an ID with no matching listing. Keep those 111 records visible. Their sales are unknown. |
| **5,751 units** • **€143,680.10** | This estimate uses catalog prices. Reconcile it with invoices, discounts, and returns before using it as booked revenue. |
| **435 products** account for 80% of estimated revenue | The original count was 590. Sorting by descending revenue and including the first product that crosses 80% corrected the calculation. |
| **24 products** warrant a first review | They represent €12,203.30 in estimated sales. Keep them in the totals while checking orders and promotions. |

## How the review list was built

**Python 3.12 • pandas • Pandera • scikit-learn • Matplotlib**

1. **Check the source data.** Pandera flagged nine rule violations across seven rows. Two web records each failed two rules. The distinction matters when assigning corrections.
2. **Prevent double counting.** Compare explicit duplicate checks with one-to-one validation in pandas. Both approaches passed the same eight scenarios. The join now enforces the relationship, and the explicit check helps locate the offending key.
3. **Look beyond price.** Compare the original IQR and Z-score rules with Isolation Forest and Local Outlier Factor (LOF). The models use price and units sold, scaled by the median and interquartile range. Revenue would repeat information already present in those two features.

![Price versus units sold for 714 products, grouped by detection method](outputs/03_profils.png)

At 20 neighbors, LOF flagged 30 products, all of which Isolation Forest also flagged. Repeating LOF with 10 and 30 neighbors left **24 products in common across all three settings**. The other six stay on a secondary review list. This test measures stability. Evaluating precision would require confirmed errors.

[16 join test results](outputs/tests_variantes.csv) • [6 validation test results](outputs/tests_pandera.csv) • [Project tracking](suivi/pilotage.csv) • [Experiment log](suivi/journal_ia.csv)

## Run the project

### Reproduce the analysis with three workbooks

You can read both reports and the saved notebook without Excel files. To rerun the analysis, place authorized copies of the three original BottleNeck exports in the `data/` folder at the project root. Use the same snapshot in its original row order. The source files are kept locally.

| Local file | Contents |
| --- | --- |
| `data/erp.xlsx` | Catalog, prices, purchase costs, and stock |
| `data/liaison.xlsx` | Mapping between ERP and web IDs |
| `data/web.xlsx` | Product listings and units sold |

The notebook reproduces the original P6 calculations and checks the result against a SHA-256 digest computed from the original table. The check covers column headers and values in their original order, with numbers normalized to eight decimal places. A new snapshot requires an independently validated baseline.

The revised workbook is included in this repository. To find the 24 products to review first, filter `revue_prioritaire` to `TRUE`. Each full run generates two workbooks.

| Generated file | Purpose |
| --- | --- |
| `outputs/df_final_analyse.xlsx` | Reconstructed P6 baseline with 714 rows and 23 columns |
| `outputs/analyse_revisee.xlsx` | Revised analysis with 714 rows and 31 columns, including flags and review priorities |

### Windows • PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Open `analyse_ventes_bottleneck.ipynb` in VS Code or Jupyter, select the virtual environment, and run all cells from the project root. With only the two tracking CSVs, you can run sections 8 and 9 independently of the sales analysis. Each completed task has equal weight in the progress bar.

### Build the reports

Save the executed notebook, then run the following command.

```powershell
python exporter_pages.py
```

The script converts saved outputs without running the analysis. It creates two linked pages in `docs/`. Both contain the same results. Only `index.html` displays Python code. The pages stay unchanged until you export them again.

**Stephane-OC** • [Portfolio](https://portfolio.stephane-dev.com/) • [Technology watch](https://portfolio.stephane-dev.com/veille)