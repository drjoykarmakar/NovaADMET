# Scientific data model

A trustworthy ADMET system models **measurements**, not merely compound-label pairs.

## Core entities

### Compound
- internal compound ID
- original structure
- standardized parent structure
- stereochemistry status
- salt/solvate information
- structure hash and standardization policy version

### Assay definition
- endpoint and endpoint version
- assay technology and protocol
- species, biological matrix and cell line
- incubation time, pH, temperature and cofactors
- detection method
- laboratory and vendor
- lower and upper quantification limits

### Measurement
- compound batch
- assay definition
- numeric value, unit and relation operator
- replicate summary and raw-file references
- experimental timestamp
- source and license
- quality flags

## Why this matters

Combining incompatible assay protocols creates label noise and false confidence. Endpoint normalization must be governed by explicit, reviewable mapping rules. Censored values such as `>30 uM` must be preserved rather than coerced to 30.
