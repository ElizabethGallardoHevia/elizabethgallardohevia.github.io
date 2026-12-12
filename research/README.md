# Rebuild the field notes

Use Python 3.12 in a private working directory. Copy this research folder and the website into sibling directories named research and site. Put one original ZIP per prefix (Spotify Account, Spotify Extended, exportSportData) inside upload. Run from their parent.

    python -m pip install fitdecode==0.11.0 pandas==2.2.3 numpy==2.3.5
    python research/read.py
    python research/analyze.py
    python research/build.py

Use a fresh private directory each time. Only load pickle files you generated yourself. Keep upload, private and logs outside the website. Review text, photo credits, figures and outliers before any new release. Editorial observations and the Keys100 date are specific to the December 2026 edition. The build only rewrites index.html and figures. The CSS and four metadata-stripped WebP derivatives are static.

## Audit for the first edition

All 696 FIT files decoded. 651 running, 17 generic, 14 floor climbing, 12 cycling, two snowboarding. Fifteen running files failed basic eligibility. Four duplicate starts were collapsed by distance. The FIT parser issued field-size warnings on some definitions. Before duplicate removal there were 2,920,101 samples in eligible sessions, 2,913,278 one-second intervals, 2,685,287 heart rate values, 2,697,203 cadence values and 2,338,321 power values. Missing readings are excluded from sensor windows.

All 25 account JSON files were inventoried. The shorter music history contains 25,224 rows and was excluded to avoid overlap. The 30 extended JSON files span February 2013 to November 2026. Of 225,077 events, 374 repeated the selected fields and 168,157 survived deduplication and music filters. An absent play is unknown listening status. Comparison windows can include undocumented runs and other exercise. Short skips can bridge repeated plays. See site methods for selection and inference.

## Private runs.csv dictionary

Each row is a unique UTC start t. mi is miles, sec timer seconds, elapsed wall seconds, pace timer seconds per mile, n sample count. songs counts eligible plays, minutes sums their duration, loop is the longest streak by URI and title identifies the track. a through d estimate quarter paces in seconds per mile. change is percent change from first to fourth. hr, cad and w are late minus early medians in bpm, raw FIT cadence units and watts. during and other are adjacent-repeat percentages for matched sessions and controls. Empty cells denote unavailable results.
