# 07 · Replicate the study for a new market

The pipeline was built so that phase 2 (the Cambodian border market next to Tay Ninh) and any later market reuse the same method and code, and give comparable numbers.

## Steps

1. **Copy the configuration.** Copy `config/survey.toml` and edit it:
   - `[survey]`: name, snapshot date, language and country (for example `hl=km`, `gl=kh` for Cambodia, or `vi` / `vn` for Vietnamese-speaking border buyers).
   - `[[areas]]`: the place names buyers append to queries, their display labels, and the Google Trends geo codes. Cambodian provinces use `KH-xx` codes.
   - `[places]`: district or town names; add known false matches.
   - `[[industries]]`: keep the five industries for comparability and adjust the seeds and services to local vocabulary. Order matters for keyword classification: the broadest rule goes last.
   - `[serp.platforms]`: add the local directories, marketplaces and news sites.
2. **Replace the border rule.** In `pipeline/process_maps.py` the `located()` function encodes the Tay Ninh / Long An border. Write the equivalent for the new areas, either latitude/longitude cut-offs or point-in-polygon on province boundaries. This is the only market-specific code.
3. **Collect the browser sources** using the protocol in [03_methodology.md](03_methodology.md#collection-protocol-browser-sources):
   - Keyword Planner for the new locations;
   - Google Maps and Google Search for every `<service> <area>` query.

   Save them to `data/raw/` with the same JSON shape.
4. **Collect prices.** Add rows to `data/raw/price_observations.csv`, each with a source URL.
5. **Run:**

       python run_pipeline.py --collect   # re-collects Autocomplete and Trends, then rebuilds everything
       python -m unittest discover tests  # acceptance checks

6. **Point the Tableau workbook** at the new `tableau/*.csv` files. Column names are unchanged, so every sheet works without edits.

## What stays comparable across markets

- The demand index, supply gap, visibility score and priority rule are computed the same way. Their thresholds live in the config, and the demand threshold is the market's own median.
- Industry names are the same, so the two markets can be stacked in one dashboard with an extra `Market` field.
