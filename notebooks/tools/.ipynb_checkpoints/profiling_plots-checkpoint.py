"""Portable Plotly visualizations for Nsight profiling results."""

from pathlib import Path

import pandas as pd
import plotly.express as px


def load_parquet(path):
    """Load an Nsight Parquet result."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Parquet file not found: {path}"
        )

    return pd.read_parquet(path)


def kernel_duration_chart(
    dataframe,
    kernel_column,
    duration_column,
    top_n=10,
):
    """Create a kernel-duration bar chart."""

    data = dataframe.copy()

    data["Duration (ms)"] = (
        data[duration_column] / 1_000_000
    )

    data = (
        data
        .sort_values("Duration (ms)", ascending=False)
        .head(top_n)
    )

    figure = px.bar(
        data,
        x=kernel_column,
        y="Duration (ms)",
        title="CUDA GPU Kernel Duration Summary",
        template="plotly_dark",
    )

    figure.update_layout(
        xaxis_title="CUDA Kernel",
        yaxis_title="Total Duration (ms)",
    )

    return figure