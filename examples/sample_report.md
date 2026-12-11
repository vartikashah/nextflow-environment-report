# Nextflow Environmental Impact Report

## Workflow Summary

- Total Tasks: 234
- Cached Tasks: 233
- Completed Tasks: 1
- Cache Reuse Rate: 99.6%

## Environmental Impact

- Energy Consumed: 0.000112 kWh
- CO₂ Emissions: 0.00000644 kg CO₂e
- Execution Country: Finland
- Average CPU Utilisation: 57.5%

## Sustainability Insights

- High cache reuse (99.6%) avoided recomputation.
- Energy consumption for this execution was low.
- Estimated carbon footprint was low.
- Resource consumption was concentrated in a small number of workflow stages.

## Resource Hotspots

### Runtime Hotspot
- Process: TXIMETA_TXIMPORT
- Runtime: 328 sec

### Memory Hotspot
- Process: PICARD_MARKDUPLICATES
- Peak Memory: 4096 MB

### CPU Hotspot
- Process: RSEQC_INFEREXPERIMENT
- Peak CPU: 515.9%

## Optimisation Opportunities

- Prioritise runtime optimisation of **TXIMETA_TXIMPORT**.
- Investigate memory efficiency of **PICARD_MARKDUPLICATES**.
- Benchmark CPU allocations for **RSEQC_INFEREXPERIMENT**.
- Continue using Nextflow cache (`-resume`) whenever possible.

## Priority Optimisation Candidates

1. Runtime: **TXIMETA_TXIMPORT** (328 sec)
2. Memory: **PICARD_MARKDUPLICATES** (4096 MB)
3. CPU: **RSEQC_INFEREXPERIMENT** (515.9%)
