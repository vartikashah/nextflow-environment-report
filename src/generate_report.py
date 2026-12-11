import pandas as pd
import re


# ==================================================
# Configuration
# ==================================================

TRACE_FILE = "trace.txt"
EMISSIONS_FILE = "emissions.csv"
REPORT_FILE = "environmental_report.md"


# ==================================================
# Helper Functions
# ==================================================

def convert_duration_to_seconds(duration):
    duration = str(duration)

    if "m" in duration:
        parts = duration.replace("m", "").replace("s", "").split()

        if len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])

    if duration.endswith("s"):
        return float(duration.replace("s", ""))

    return 0


def convert_memory_to_mb(value):
    value = str(value)

    if "GB" in value:
        return float(value.replace("GB", "").strip()) * 1024

    if "MB" in value:
        return float(value.replace("MB", "").strip())

    if "KB" in value:
        return float(value.replace("KB", "").strip()) / 1024

    return 0


def clean_process_name(name):
    """
    Convert long nf-core process names to readable labels.
    """

    name = str(name)

    # remove sample identifiers
    name = re.sub(r"\s+\(.*?\)$", "", name)

    # keep only last process name
    name = name.split(":")[-1]

    return name


# ==================================================
# Load Data
# ==================================================

trace_df = pd.read_csv(TRACE_FILE, sep="\t")
emissions_df = pd.read_csv(EMISSIONS_FILE)

# ==================================================
# Environmental Metrics
# ==================================================

env = emissions_df.iloc[-1]

energy = env["energy_consumed"]
co2 = env["emissions"]
country = env["country_name"]
cpu_util = env["cpu_utilization_percent"]

# ==================================================
# Workflow Metrics
# ==================================================

total_tasks = len(trace_df)

cached_tasks = len(
    trace_df[trace_df["status"] == "CACHED"]
)

completed_tasks = len(
    trace_df[trace_df["status"] == "COMPLETED"]
)

cache_rate = (cached_tasks / total_tasks) * 100

# ==================================================
# Convert Metrics
# ==================================================

trace_df["duration_seconds"] = (
    trace_df["duration"]
    .apply(convert_duration_to_seconds)
)

trace_df["peak_rss_mb"] = (
    trace_df["peak_rss"]
    .apply(convert_memory_to_mb)
)

trace_df["%cpu"] = (
    trace_df["%cpu"]
    .str.replace("%", "", regex=False)
    .astype(float)
)

# ==================================================
# Resource Hotspots
# ==================================================

runtime_process = trace_df.loc[
    trace_df["duration_seconds"].idxmax()
]

memory_process = trace_df.loc[
    trace_df["peak_rss_mb"].idxmax()
]

cpu_process = trace_df.loc[
    trace_df["%cpu"].idxmax()
]

runtime_name = clean_process_name(
    runtime_process["name"]
)

memory_name = clean_process_name(
    memory_process["name"]
)

cpu_name = clean_process_name(
    cpu_process["name"]
)

# ==================================================
# Build Report
# ==================================================

report = []

report.append("# Nextflow Environmental Impact Report\n")

# --------------------------------------------------
# Workflow Summary
# --------------------------------------------------

report.append("## Workflow Summary\n")

report.append(f"- Total Tasks: {total_tasks}")
report.append(f"- Cached Tasks: {cached_tasks}")
report.append(f"- Completed Tasks: {completed_tasks}")
report.append(f"- Cache Reuse Rate: {cache_rate:.1f}%")

# --------------------------------------------------
# Environmental Impact
# --------------------------------------------------

report.append("\n## Environmental Impact\n")

report.append(f"- Energy Consumed: {energy:.6f} kWh")
report.append(f"- CO₂ Emissions: {co2:.8f} kg CO₂e")
report.append(f"- Execution Country: {country}")
report.append(
    f"- Average CPU Utilisation: {cpu_util:.1f}%"
)

# --------------------------------------------------
# Sustainability Insights
# --------------------------------------------------

report.append("\n## Sustainability Insights\n")

if cache_rate > 90:
    report.append(
        f"- High cache reuse ({cache_rate:.1f}%) avoided recomputation."
    )

elif cache_rate > 50:
    report.append(
        f"- Moderate cache reuse ({cache_rate:.1f}%)."
    )

else:
    report.append(
        f"- Low cache reuse ({cache_rate:.1f}%)."
    )

if energy < 0.001:
    report.append(
        "- Energy consumption for this execution was low."
    )

if co2 < 0.001:
    report.append(
        "- Estimated carbon footprint was low."
    )

report.append(
    "- Resource consumption was concentrated in a small number of workflow stages."
)

# --------------------------------------------------
# Resource Hotspots
# --------------------------------------------------

report.append("\n## Resource Hotspots\n")

report.append("### Runtime Hotspot")
report.append(f"- Process: {runtime_name}")
report.append(
    f"- Runtime: {runtime_process['duration_seconds']:.0f} sec"
)

report.append("\n### Memory Hotspot")
report.append(f"- Process: {memory_name}")
report.append(
    f"- Peak Memory: {memory_process['peak_rss_mb']:.0f} MB"
)

report.append("\n### CPU Hotspot")
report.append(f"- Process: {cpu_name}")
report.append(
    f"- Peak CPU: {cpu_process['%cpu']:.1f}%"
)

# --------------------------------------------------
# Optimisation Opportunities
# --------------------------------------------------

report.append("\n## Optimisation Opportunities\n")

report.append(
    f"- Prioritise runtime optimisation of **{runtime_name}**."
)

report.append(
    f"- Investigate memory efficiency of **{memory_name}**."
)

report.append(
    f"- Benchmark CPU allocations for **{cpu_name}**."
)

report.append(
    "- Continue using Nextflow cache (`-resume`) whenever possible."
)

# --------------------------------------------------
# Priority Candidates
# --------------------------------------------------

report.append("\n## Priority Optimisation Candidates\n")

report.append(
    f"1. Runtime: **{runtime_name}** "
    f"({runtime_process['duration_seconds']:.0f} sec)"
)

report.append(
    f"2. Memory: **{memory_name}** "
    f"({memory_process['peak_rss_mb']:.0f} MB)"
)

report.append(
    f"3. CPU: **{cpu_name}** "
    f"({cpu_process['%cpu']:.1f}%)"
)

# ==================================================
# Save Report
# ==================================================

with open(REPORT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(report))

print(f"Report generated: {REPORT_FILE}")
