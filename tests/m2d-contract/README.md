# Open-ended uncertainty contract fixtures

Synthetic regression controls for real leading/trailing gaps and bounded uncertainty.

- `leading-gap.gpx`: empty segment followed by two outside positioned observations.
- `trailing-gap.gpx`: two outside positioned observations followed by an empty segment.
- `bounded-gap-control.gpx`: two nonempty outside parts with both real gap neighbors.
- `target-area.json`: valid local rectangle with observed edges outside.

Run:

```sh
python -m unittest discover -s tests -p 'test_m2d_contract.py' -v
```

The tests pass through actual ingestion, quality and spatial proof/verification. An assessable `unknown + incomplete` leading or trailing gap requires the absent endpoint to be explicit null, not omitted or replaced with a sentinel or duplicate known endpoint. Bounded controls retain both positions. FIT prefix/suffix controls exercise the same rule. Both-null, extra fields, dropped uncertainty and out-of-parent positions are rejected. Standalone schema/semantic checks alone cannot prove gap provenance; assembly verification must compare the exact supporting proof.

See [current core rules](../../docs/core-rules.md) and [schema conventions](../../docs/schema-conventions.md).
