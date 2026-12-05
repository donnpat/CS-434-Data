# Daily flow and weather for 30 Oregon rivers (Lab 2)

- **Name in loaders:** `oregon-rivers`
- **Source:** USGS stream gauge records (USGS Water Data APIs) and ERA5 reanalysis via Open-Meteo, as gathered by the Soundbendor lab's River Forecasting app
- **License:** USGS data: public domain (U.S. Government work). ERA5: CC BY 4.0 (Copernicus Climate Change Service)
- **Cite:** U.S. Geological Survey, National Water Information System, https://waterdata.usgs.gov. Hersbach, H. et al. (2020). The ERA5 global reanalysis. Quarterly Journal of the Royal Meteorological Society, 146, 1999-2049. https://doi.org/10.1002/qj.3803 (contains modified Copernicus Climate Change Service information)
- **Used by:** Lab 2
- **Built:** 2026-12-03 by `lab/lab2/make_data.py` in the course repo (a derived subset; see below)

`lab2-train.csv`: 36,000 random river-days (seed 434) from 2021-02-01 to 2024-12-31 for 30 Oregon gauges (tier A, at least 98% of hours present, spread over basin sizes from 11 to 7,600 square miles). Flow is the mean of the hourly values on each Pacific calendar day (at least 20 hours); weather is ERA5 averaged over each basin's sites (weighted by basin share). Columns: river, date, basin_mi2, flow, flow_lag1, flow_lag2, flow_7d, precip_mm, precip_3d, precip_7d, precip_30d, precip_forecast_mm (the day t+1 total, standing in for a perfect next-day forecast), temp_c, temp_max_c, snow_m, snow_change_m, radiation_wm2, soil_moisture, doy, and the targets flow_tomorrow and surge (flow_tomorrow >= 1.2 x flow). 8,000 river-days from 2025-2026 are kept back for grading and are not in this repo.

| File | Bytes | SHA-256 |
|---|---|---|
| `lab2-train.csv` | 6089569 | `e199da772644e1df5efe13617e4ab33f00a85914e66dba2604eccfb4be11e315` |
