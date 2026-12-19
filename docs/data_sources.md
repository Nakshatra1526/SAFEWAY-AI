# Data sources and provenance

## Actual pilot source
- Publisher: National Highways Authority of India (NHAI).
- Document: *Final Detailed Project Report, Volume I (Main Report), Mahulia–Baharagora–JH/WB border at Chichra (NH-33 & NH-6)*, September 2015.
- URL: https://nhai.gov.in/nhai/Doc/21oct15/feasibility%20report.pdf
- Relevant sections: Table 7.5 (ADT counts, field survey October 2014); Tables 7.31–7.32 (speed-delay); Table 7.33 (pedestrian/vehicle hourly observations, survey schedule May 2010); pavement-condition chainage bands around report pages 55–58.
- Data used: chainage-based NH-33 pavement condition; traffic counts at km 332.5 and km 281; pedestrian counts at Dhalbhumgarh km 300.5 and Baharagora km 333.5; peak/off-peak speed-delay observations for km 333–300.
- Transformations: chainage bands intersecting the selected Dhalbhumgarh–Baharagora corridor were represented as three rows; 332.8–333.5 report band was clipped at the NHAI project corridor end chainage 332.99 for the NH-33 project stretch. The underlying source range and this clipping are documented in the CSV notes. ADT total is the sum of vehicle classes printed in Table 7.5.
- Limitations: report is historical (2015 publication, surveys in 2010 and 2014); it is not a current inspection. Posted speed, GPS polyline, current road width, curve geometry, weather, current traffic, and crash coordinates are not supplied in these extracted tables. Do not fill these fields by guesswork.

## Official accident context (not corridor-level)
- Publisher: Ministry of Road Transport and Highways, Government of India.
- Document: *Road Accidents in India 2023*.
- URL: https://morth.gov.in/backend/documents/uploaded/Road-Accident-in-India-2023-Publications.pdf
- Jharkhand fatal road accidents in 2023: 2,856 rural and 943 urban (3,799 total). These are state-level counts, not NH-33/Dhalbhumgarh–Baharagora counts.

## Other sources to extend the pilot
- OpenStreetMap: https://www.openstreetmap.org/ and https://www.openstreetmap.org/copyright. Use for road geometry and mapped attributes after downloading the exact corridor extract; attribute contributors and comply with ODbL. The present release does not claim an OSM extract has been ingested.
- PMGSY GeoSadak open data: https://geosadak-pmgsy.nic.in/opendata. Use for rural roads and mapped facilities where coverage applies. Not yet ingested in this release.
- IMD: https://api.imd.gov.in/public/ and https://dsp.imdpune.gov.in/home_freedataaccess.php. Weather observations are not yet ingested.
- East Singhbhum district iRAD context: https://informatics.nic.in/files/websites/october-2024/east-singhbhum.php. iRAD is described as collecting accident data from police, transport and health departments; the page is not a downloadable corridor crash dataset.

## Data files
- `actual_pilot_segments.csv`: historical pavement condition by chainage band.
- `traffic_observations.csv`: historical classified ADT counts.
- `pedestrian_observations.csv`: historical hourly pedestrian/vehicle counts.
- `speed_delay_observations.csv`: historical speed-delay results.
- `official_context.json`: state-level MoRTH context.
- `data_sources.csv`: compact provenance register.

No accident records have been fabricated or geocoded.
