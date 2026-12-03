# Simi Valley Air Quality During the Mountain Fire

`test.py` graphs daily PM2.5 (fine smoke particles) in Simi Valley for the week before, the first week of, and the week after the Mountain Fire, which started near Somis on Nov 6, 2024, and compares the average for each period.

**Data:** PM2.5 is from the EPA's [AirData daily data](https://www.epa.gov/outdoor-air-quality-data/download-daily-data) for the Simi Valley–Cochran Street monitor (site 06-111-2002), averaged across its two monitors for each day. Daily max temperature and wind speed are from the [Open-Meteo historical weather archive](https://open-meteo.com/en/docs/historical-weather-api). All of it is in `simi_valley_pm25_nov2024.csv`.

**Findings:** PM2.5 only rose a little during the fire (average 4.44 before, 5.40 during, 4.19 after µg/m³). On the first two days the wind was strong (max 28 mph on Nov 6 and 19 mph on Nov 7), and PM2.5 stayed low, falling to 0.3 on Nov 7. That fits with the Santa Ana winds pushing the smoke southwest, away from Simi Valley, since the fire was to the west. Once the wind died down to about 10 mph on Nov 8–10, PM2.5 more than doubled, peaking at 10.9 on Nov 10.

![Line graph of daily PM2.5 with the fire start marked, next to a bar chart of the before, during and after averages](graphs.png)

To run it: `pip install pandas matplotlib`, then `python test.py`.
