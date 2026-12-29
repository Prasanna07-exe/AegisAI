
# AegisAI - LOAO Split Protocol

## Experiment
AegisAI_LOAO_v1

## Dataset
CIC-IDS2017 Improved

## Dataset size
2,099,976 records

## Split configuration
- Random seed: 42
- Split unit: Individual flow
- Benign training: 70%
- Benign validation: 15%
- Benign testing: 15%
- Benign assignment stratification: Capture day

## Primary held-out attack families
- DDoS
- DoS
- Port Scan
- Brute Force

## Assignment rules
- Known primary attack families: Training only.
- Held-out primary attack family: Testing only.
- Benign records: Training, validation and testing.
- Attempted records: Excluded.
- Sensitivity-only records: Excluded.

## Validation
- Total records: 2,099,976
- Unique row IDs: 2,099,976
- Duplicate row IDs: 0
- Validated folds: 4
- All validation assertions passed.

## Manifest
Path: results/manifests/loao_split_manifest.csv.gz

SHA-256:
E7889B338F6E3F87BF07AE38CA871DBD842660322B6F1E981A4243F52FD51EF8

## Limitations
This is a flow-level split. Related flows may occur across
training, validation and testing.

A separate temporal and stronger group-aware evaluation
will be conducted.

The held-out attack family is not used for training,
threshold calibration or model tuning.
