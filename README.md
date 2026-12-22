China has cut its nitrogen fertilizer use by about a fifth since 2014, from 31 million tonnes a year to an estimated 25 million. India used about half as much as China then. Now it uses 22 million tonnes, nine-tenths as much. This dataset gives the nitrogen, phosphate and potash used in farming in 201 countries and territories since 1961, from the UN Food and Agriculture Organization (FAO).

The world used 115 million tonnes of nitrogen in 2024, ten times as much as in 1961.

## What stands out

- **India uses almost twice as much nitrogen as the United States.** It used a twelfth as much in 1961 and has been ahead every year since 2004.
- **Africa has a fifth of the world's cropland and uses 4% of its fertilizer.** That is 26 kg per hectare, against a world average of 124. Egypt and South Africa, with 5% of Africa's cropland, use 42% of its total.
- **South America went from 8 kg per hectare in 1961 to 190 in 2024.** Africa started at 4 kg.
- **World use fell by a sixth between 1988 and 1993.** The Soviet Union and the 15 countries that replaced it account for three quarters of the drop.

## Data

`fertilizer-use.csv` has one row per area and year: tonnes and kilograms per hectare for each nutrient, cropland area, and whether each tonnage is official or an estimate.

Tonnes are the weight of the nutrient, not of the bag: a tonne of urea counts as 460 kg of nitrogen. Manure is not included.

## Caveats

- **Many recent figures are estimates, and some just repeat the year before.** Only 38 of 199 countries have an official nitrogen figure for 2024. China's last official figure is for 2018, when use was already 9% below the peak; [China's own yearbook](https://www.stats.gov.cn/sj/ndsj/2025/html/C12-05.jpg) shows all fertilizer down 17% between 2014 and 2024. For 47 countries, including the US and Pakistan, 2024 is the same as 2023.
- **Don't use this to measure Sri Lanka's [2021 ban on fertilizer imports](https://www.aljazeera.com/news/2021/10/20/sri-lanka-organic-farming-tea-export-suffers).** FAO has one imputed figure, repeated for 2021, 2022 and 2023.
- **China** here means mainland China. FAO's China total, which adds Hong Kong, Macao and Taiwan, is marked as a `region`, like the continents. Filter on `area_type` to avoid double counting.
- **Per-hectare figures leave out grassland for countries but not for regions.** For [21 countries](https://essd.copernicus.org/articles/16/525/2024/) FAO assumes part of the nitrogen goes on grass: a fifth in the US, over 90% in New Zealand.
- **Leave out tiny farm sectors when ranking per hectare.** Kuwait comes top, with 14,000 hectares of cropland. Among countries with at least a million, Egypt leads with an estimated 460 kg.
- **Our 2024 rates for regions differ from FAO's.** We divide FAO's tonnes by its cropland, which gives 124 kg per hectare for the world and 26 for Africa. FAO publishes 122 and 24, which do not match its own tonnes and cropland.
- **Former countries** such as the USSR stop when they split up.

## Source and licence

FAO. 2026. FAOSTAT: [Fertilizers by Nutrient](https://www.fao.org/faostat/en/#data/RFN) and [Land Use](https://www.fao.org/faostat/en/#data/RL). Accessed on 22 December 2026. Licence: CC-BY-4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en) add that the data must not be used to promote a company or product, or to suggest FAO's endorsement. DataHub reshaped the tables, added ISO codes and totals, and calculated the per-hectare figures for regions.

## Upkeep

Updated annually. FAO last updated the fertilizer data on 30 July 2026, with figures to 2024. A job checks monthly and publishes if the data check passes.
