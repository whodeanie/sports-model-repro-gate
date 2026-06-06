# Sports Model Repro Gate

A release gate for published sports-analytics claims. It checks whether metrics
can be reproduced within declared tolerances and whether the minimum artifact
set is present before a model or research claim is promoted.

```bash
PYTHONPATH=src python3 -m sports_model_repro_gate
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md) for the product and architecture decisions.
