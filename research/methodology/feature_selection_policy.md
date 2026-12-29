
# AegisAI - Initial Feature Selection Policy

## Dataset
CIC-IDS2017 Improved

- Total records: 2,099,976
- Original columns: 91
- Cleaned candidate features audited: 84
- Daily CSV schemas: identical
- Duplicate columns: none

## Excluded from model inputs

| Columns | Reason |
|---|---|
| id | Record identifier |
| Flow ID | Flow identifier |
| Src IP, Dst IP | Host identity and potential memorization |
| Timestamp | Retained separately for temporal evaluation |
| Label | Ground-truth target |
| Attempted Category | Potential target leakage |

## Initially retained

- Source and destination ports
- Protocol
- CICFlowMeter traffic and timing features
- TCP flag and header features
- ICMP Code and ICMP Type
- Total TCP Flow Time

These features remain candidates pending ablation and further analysis.

## Missing and infinite values

- Flow Bytes/s: 5 missing values after infinity replacement.
- Flow Packets/s: 5 missing values after infinity replacement.
- No unexpected non-numeric values were found.
- No globally constant candidate features were found.

Missing values will not automatically be replaced with zero.
Imputation decisions will be made using training data only.

## Feature ablation

The following comparisons are planned:

1. All initially approved features.
2. Without source and destination ports.
3. Without Protocol.
4. Without URG-related features.
5. Without ICMP fields.
6. Without Total TCP Flow Time.

## Leakage prevention

- Metadata and identifiers will not enter the initial model matrix.
- Attempted Category will never be used as a predictive feature.
- Preprocessing and imputation will be fitted on training data only.
- Feature selection will not use held-out test labels.

## Status

Initial policy documented. Final feature selection remains subject
to experimental validation and ablation results.
