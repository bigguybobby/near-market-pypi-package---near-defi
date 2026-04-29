# Validation

Minimal checks intended for this marketplace submission:

```bash
python3 -m compileall near_defi tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

RPC calls use public NEAR endpoints and are not required for the unit test suite.
