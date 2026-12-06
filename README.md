# MMPL · Mix-and-Match Processing Lab

Website of the Mix-and-Match Processing Lab (KRICT). Live at https://sungwoong92.github.io/KRICT/

## Visitor statistics (Management page)
Every page loads GoatCounter (`https://mmpl-krict.goatcounter.com`, no cookies, no personal data).
`.github/workflows/visitors.yml` runs every 3 hours: `_build/visitors.py` pulls daily visitors and locations (country, Korean province)
from the GoatCounter API, encrypts them with the Management password and force-pushes `visitors.enc.json` to the `stats` branch.
After unlocking, the Management page (`assets/visitors.js`) decrypts it and shows day / week / month counts and locations.
Setup: create the GoatCounter site `mmpl-krict` (time zone Asia/Seoul), make an API key with "Read statistics",
and add repository secrets `GOATCOUNTER_TOKEN` and `MG_PASSWORD` (the Management password).
