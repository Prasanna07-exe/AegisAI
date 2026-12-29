
# AegisAI Label Mapping Policy

## Primary dataset
CIC-IDS2017 Improved

## Objectives
Preserve original dataset labels while deriving research-level
attack-family labels for controlled experiments.

## Label handling

1. Original labels are never overwritten.
2. Attack-family mapping is maintained separately.
3. Attempted attack records are excluded from the primary
   experiment provisionally.
4. Infiltration - Portscan remains unresolved pending investigation.
5. Rare classes are retained in the audit but not automatically
   included in quantitative evaluation.
6. Unknown labels must trigger an explicit review.

## Primary experiment

The planned comparison is between:
- Random Forest
- Benign-only Autoencoder
- Random Forest + Autoencoder

Evaluation will use attack-family holdouts and a calibrated
false-positive-rate budget.


# AegisAI - Label Mapping Policy

## Dataset
CIC-IDS2017 Improved (Liu et al., 2022)

## Primary attack-family mapping

- DDoS -> DDoS
- DoS GoldenEye -> DoS
- DoS Hulk -> DoS
- DoS Slowhttptest -> DoS
- DoS Slowloris -> DoS
- FTP-Patator -> Brute Force
- SSH-Patator -> Brute Force
- Portscan -> Port Scan
- Botnet -> Botnet
- Infiltration -> Infiltration
- Heartbleed -> Heartbleed
- Web Attack variants -> Web Attack

## Special label handling

### Attempted labels
All labels ending in " - Attempted" are excluded
from the primary attack-family evaluation.

### Infiltration - Portscan
This label is retained as a separate auxiliary family:
Infiltration-Portscan.

It is excluded from the primary LOAO evaluation and
reserved for sensitivity analysis.

Rationale: The corrected dataset documentation identifies
this as NMAP port-scanning activity within the broader
Infiltration scenario and discusses possible contaminated
or accidental scan activity.

## Evaluation eligibility

- INCLUDE_PRIMARY: included in primary evaluation.
- SENSITIVITY_ONLY: preserved for secondary experiments.
- EXCLUDE_PRIMARY: excluded from primary evaluation.
- REVIEW_REQUIRED: unresolved labels requiring investigation.

No original dataset labels are silently discarded or
overwritten.

## Pending decisions

- [ ] Finalize attempted-flow treatment
- [ ] Investigate Infiltration - Portscan
- [ ] Define minimum sample requirements
- [ ] Finalize attack-family mapping
- [ ] Approve LOAO evaluation groups

