# Nextflow Environmental Impact Report

## Overview

This project provides a proof-of-concept environmental impact reporting solution for Nextflow workflows.

The tool combines Nextflow execution metrics and CodeCarbon measurements to generate a sustainability-focused report that helps users understand:

- Resource consumption
- Energy consumption
- CO₂ emissions
- Cache reuse benefits
- Resource hotspots
- Optimisation opportunities

## Features

- Workflow summary generation
- Energy consumption reporting
- CO₂ emissions reporting
- Cache reuse analysis
- Runtime hotspot detection
- Memory hotspot detection
- CPU hotspot detection
- Sustainability insights
- Optimisation recommendations
- Priority optimisation candidates

## Input Files

The report is generated from:

### Nextflow

- `trace.txt`

### CodeCarbon

- `emissions.csv`

## Output

The tool generates:

```text
environmental_report.md
```

The report includes:

- Workflow Summary
- Environmental Impact
- Sustainability Insights
- Resource Hotspots
- Optimisation Opportunities
- Priority Optimisation Candidates

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Place the following files in the working directory:

```text
trace.txt
emissions.csv
```

Run:

```bash
python src/generate_report.py
```

The report will be generated as:

```text
environmental_report.md
```

## Example Insights

The generated report can identify:

- Longest-running workflow stage
- Highest memory consumer
- Highest CPU consumer
- Cache reuse rate
- Estimated energy consumption
- Estimated carbon footprint

Example observations:

- High cache reuse reduced recomputation.
- Resource consumption was concentrated in a small number of workflow stages.
- Runtime optimisation efforts should focus on the longest-running processes.
- Memory optimisation efforts should focus on the highest-memory consumers.

## Current Status

This repository contains a proof-of-concept implementation developed using a real nf-core RNA-seq workflow and CodeCarbon measurements.

## Future Work

- HTML report generation
- Process-level aggregation and grouping
- Sustainability scoring
- Green Algorithms integration
- Historical workflow comparisons
- Automated reporting integration with workflow execution

## License

MIT License