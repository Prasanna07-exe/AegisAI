
# AegisAI Feature Policy — Preliminary

## Dataset
CIC-IDS2017 Improved

## Confirmed decisions

| Feature | Decision | Reason |
|---|---|---|
| id | Exclude | Record identifier |
| Flow ID | Exclude | Flow identifier |
| Src IP | Retain separately | Network metadata |
| Dst IP | Retain separately | Network metadata |
| Timestamp | Retain separately | Temporal evaluation |
| Label | Exclude from inputs | Target variable |
| Attempted Category | Exclude from inputs | Target leakage risk |
| Src Port | Investigate | Possible service/attack shortcut |
| Dst Port | Investigate | Possible service/attack shortcut |

## Pending investigation

- Fwd URG Flags
- Bwd URG Flags
- URG Flag Count
- Flow Bytes/s
- Flow Packets/s

## Preprocessing principles

1. Never modify the original raw dataset.
2. Preserve original labels.
3. Never include target-derived fields in model inputs.
4. Handle infinite values explicitly.
5. Document every feature exclusion.
6. Fit preprocessing transformations using training data only.
7. Keep timestamp and day information available for temporal evaluation.
