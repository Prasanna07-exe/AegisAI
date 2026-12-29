
# Dataset Provenance

## Primary Dataset

- Name: CIC-IDS2017 Improved
- Research source: Liu et al., IEEE CNS 2022
- Archive: CICIDS2017_improved.zip
- Download directory:
  https://intrusion-detection.distrinet-research.be/CNS2022/Datasets/
- Archive size: 343,549,013 bytes
- Extracted files: 5 daily CSV files
- Total extracted records: 2,099,976

## Integrity

- Hash algorithm: SHA-256
- SHA-256: [INSERT COMPLETE HASH]

## Processing

- Raw files preserved unchanged.
- Chunk-based cleaning implemented.
- Infinite values converted to NaN.
- Original labels preserved.
- Processed outputs stored as compressed CSV.

## Reproducibility

All preprocessing scripts and label-mapping
decisions are maintained in the repository.

## Downloaded archive verification

- Archive: CICIDS2017_improved.zip
- Source: https://intrusion-detection.distrinet-research.be/CNS2022/Datasets/
- File size: 343,549,013 bytes
- Hash algorithm: SHA-256
- SHA-256: 97FDB91D339E2D8CF5627F981B831E5E7E400B981C58181C451A38FD03C48883
- Hash calculated locally using PowerShell Get-FileHash.
- Note: This checksum identifies the local archive; no independent official checksum has been verified.