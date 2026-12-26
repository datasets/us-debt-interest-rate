In November 2026 the US government paid an average of 3.6% on its debt, more than double the 1.6% it paid in January 2022 and the most since early 2009. This dataset gives the average interest rate on US Treasury debt at the end of every month since January 2001: the Treasury's overall average, and the rate on bills, notes, bonds and every other type of federal security.

## What stands out

- **The bill for cheap money is still arriving.** Rates jumped in 2022, but the average moves slowly, because old low-rate debt is replaced only when it falls due. It has risen every year since 2021.
- **Bills now cost more than the bonds already on the books.** Bills cost almost nothing in mid-2021 (0.05%) and 5.4% by the end of 2023. In November 2026 they still cost more than the average outstanding 20 or 30-year bond, 4.1% against 3.5%, as many of those bonds were sold when rates were lower. New borrowing is the other way round: on 30 November 2026 the yield was 5.3% on 30-year bonds and 4.3% on three-month bills. Bills first overtook bonds in November 2022.
- **Old bonds kept getting cheaper for 20 years.** The average rate on long bonds fell from 8.5% in 2001 to 3.0% in 2022, as debt sold in the 1980s was paid off.

## Data

- `data/average-rates.csv`: one row per month, with the overall average, bills, notes, bonds, inflation-protected securities, floating rate notes, marketable debt and non-marketable debt.
- `data/average-rates-by-security.csv`: one row per month and type of security, including savings bonds and the special securities held by government trust funds.

Rates are percent a year.

## Caveats

The overall rate and the totals follow the Treasury's definition, which leaves out inflation-protected securities and floating rate notes, about 7% of the debt. These are averages over debt already outstanding, not the rate on new borrowing. For what the Treasury pays on new debt today, see the [Treasury yield curve](https://datahub.io/core/us-treasury-yield-curve). Rates on inflation-protected securities leave out the inflation adjustment, so they understate what that debt costs. The total for marketable debt is missing at the source for December 2004.

## Source and licence

US Treasury, Bureau of the Fiscal Service, [Average Interest Rates on U.S. Treasury Securities](https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/average-interest-rates-on-u-s-treasury-securities), through the Fiscal Data API, retrieved 22 December 2026. A work of the US federal government, in the public domain in the United States. We merged two spellings of the marketable total, relabelled the overall total and dropped rows the source lists without a rate. Before October 2004 inflation-protected securities appear under their old names, Treasury Inflation-Indexed Notes and Bonds.

## Upkeep

Updated monthly. A GitHub Actions job rebuilds the files with `python3 scripts/build.py` after the Treasury posts the month-end rates, checks them and commits. The figures quoted above are to November 2026.
