# Cooper Test — VO₂ Max Calculator

Standalone, branded calculator for the Cooper 12-minute test (treadmill / bike / rower).
Estimates VO₂ Max and shows the patient's band against age- and sex-adjusted reference standards.

Designed for Early Medical®. Deployed on Railway → custom domain `cooper.beingearlymatters.com`.

## Local development

```bash
pip install -r requirements.txt
uvicorn server:app --reload
```

Visit http://localhost:8000

## Deploy

Push to `main` — Railway auto-deploys.
