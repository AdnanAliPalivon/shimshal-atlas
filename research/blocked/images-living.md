# Blocked pages — images-living agent (2026-12-14)

No page needed a login, paywall or bot check. One service limited this agent's requests instead.

| URL | What it likely holds | Why blocked |
|---|---|---|
| https://commons.wikimedia.org/w/api.php (all `action=query` calls) | File lists, licences and metadata for taxon categories | Rate limit (HTTP 429 "too many requests") for long stretches of the run, probably shared with other agents using the same User-Agent. Handled by slow retries; not bypassed. Because of this, entries that already had a picture and late-added common species (birds, butterflies, domestic animals) were not searched on Commons — only on iNaturalist. A later Commons pass could add more second images. |
| https://api.gbif.org/v1/image/cache/fit-in/300x/occurrence/6919675610/media/7d067062914569371845fe498ebacc02 | Thumbnail of the Kew specimen picked for SA-PLA-0145 (Oxytropis pauciflora) | HTTP 504 (gateway timeout) during the visual check, so the atlas did not see this one image. Check it by hand; the 1280 px `file_url` uses the same cache. |
