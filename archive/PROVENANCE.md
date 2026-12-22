# Provenance

Downloaded on 22 December 2026 from FAO's FAOSTAT bulk download server. FAO's catalogue (https://bulks-faostat.fao.org/production/datasets_E.json) gives the last data update as 30 July 2026 for Fertilizers by Nutrient and 2 October 2026 for Land Use.

The two zips feed the build. They are not in git (5 MB together); the build downloads them again.

| File | URL | Bytes | SHA-256 | In git |
|---|---|---|---|---|
| Inputs_FertilizersNutrient_E_All_Data_(Normalized).zip | https://bulks-faostat.fao.org/production/Inputs_FertilizersNutrient_E_All_Data_(Normalized).zip | 2030532 | 6cf684dd5366d96fd8554b626dd3a60d57f8ac5c8a7775394334d52ec3a498ae | no |
| Inputs_LandUse_E_All_Data_(Normalized).zip | https://bulks-faostat.fao.org/production/Inputs_LandUse_E_All_Data_(Normalized).zip | 2970716 | 39b739fbfb694971207a2efa572c41e8de2386fc5cb33caaf2a188e9c9a6ca3f | no |

From Fertilizers by Nutrient the build reads elements 5157 (Agricultural Use, t) and 5159 (Use per area of cropland, kg/ha) for items 3102 (N), 3103 (P2O5) and 3104 (K2O). From Land Use it reads item 6620 (Cropland), element Area (1000 ha).

## What we did to the figures

- Totals of the three nutrients are added up by DataHub, and only where all three are present.
- FAO gives 0 kg per hectare for some early years where it gives no tonnes. Those zeros are left out.
- Countries' kilograms per hectare are FAO's. They equal tonnes x share used on cropland / cropland area. The share is 1 for most countries; for nitrogen it is below 1 for 21, such as the US (0.8), the UK (0.8) and New Zealand (0.07 to 0.09). Source of the shares: Ludemann et al. 2024, https://essd.copernicus.org/articles/16/525/2024/.
- FAO's regional kilograms per hectare use all the tonnes, with no grassland share taken off. In the July 2026 file the 2024 regional figures also stop matching FAO's own tonnes and cropland (South-eastern Asia nitrogen is 22% low, Africa 6%, the world 2%). So for regions DataHub divides FAO's tonnes by FAO's cropland for every year. The build checks that this gives FAO's own world figure for 1961 to 2023, within 0.5%.
- FAO's status flags: A official, P provisional, E estimated, I imputed, X from an external organization.

## Country codes

`scripts/m49-iso3.csv` maps UN M49 codes, which FAO gives for every area, to ISO 3166-1 alpha-3 codes. It comes from the UN Statistics Division's M49 table (https://unstats.un.org/unsd/methodology/m49/overview/, retrieved 22 December 2026). That table has no entry for Taiwan (M49 158 in FAO's files); TWN was added by hand from ISO 3166-1.

## Terms

FAO Statistical Database Terms of Use (https://www.fao.org/contact-us/terms/db-terms-of-use/en, read 22 December 2026): "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0) available here as complemented by the Terms of Use outlined below."

The additional terms: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s), and/or in any way that suggests that FAO endorses any specific company, products or services." Attribution format: "FAO. [YYYY (year of last update)]. [Name of database: Name of dataset OR Name of database]. [Accessed on [DD Month YYYY]]. [URL] Licence: CC-BY-4.0."

FAO's methodological note for this dataset (https://files-faostat.fao.org/production/RFN/RFN_EN_README.pdf, July 2025 release) says "License: CC-BY-4.0" in its citation. Its last page is garbled: "Creative Commons Attribution-NonCommercial-ShareAlike CC-BY-4.0 license (CC-BY-4.0; https://creativecommons.org/licenses/by-nc-sa/4.0/)". We read it as CC BY 4.0, which is what the terms page and the citation both say.
