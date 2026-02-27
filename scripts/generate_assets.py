"""
generate_assets.py — Pre-process PHDME string_v3_derivatives data into lightweight
JSON assets for the portfolio website.

Usage:
    python scripts/generate_assets.py

Reads .npy files from the PHDME dataset and exports:
  - data/summary.json   : dataset-level statistics (counts, ranges, normalization)
  - data/heatmaps.json  : 3 sample spatiotemporal fields for Plotly heatmaps
  - data/metrics.json   : per-sample metric distributions for dashboard charts
"""

import json
import os
import sys
import numpy as np
from pathlib import Path

# --- Configuration ---
DATA_ROOT = Path(r"d:/Code/PI_DM_TB/data/string_v3_derivatives")
OUTPUT_DIR = Path(os.path.dirname(os.path.abspath(__file__))) / ".." / "data"
CHANNEL_NAMES = ["p_field", "full_p", "q_field", "full_q"]
CHANNEL_LABELS = [
    "∂u/∂t (initial condition)",
    "∂u/∂t (full evolution)",
    "∂u/∂x (initial condition)",
    "∂u/∂x (full evolution)",
]
NUM_HEATMAP_SAMPLES = 3
NUM_METRIC_SAMPLES = 200  # sample subset for metric distributions


def load_sample(path):
    """Load a single .npy sample file. Returns array of shape (4, 64, 64)."""
    return np.load(path)


def generate_summary(train_dir, valid_dir):
    """Generate dataset-level summary statistics."""
    train_files = sorted(train_dir.glob("string_sample_*.npy"))
    valid_files = sorted(valid_dir.glob("string_sample_*.npy"))

    # Load normalization params if available
    norm_params = {}
    for split_name, split_dir in [("train", train_dir), ("valid", valid_dir)]:
        norm_file = split_dir / "global_normalization_params.json"
        if norm_file.exists():
            with open(norm_file) as f:
                norm_params[split_name] = json.load(f)

    # Compute quick stats from a few samples
    sample = load_sample(train_files[0])

    summary = {
        "dataset_name": "string_v3_derivatives",
        "description": "1D wave equation derivative data for physics-informed diffusion models",
        "physics": {
            "equation": "∂²u/∂t² = c² ∂²u/∂x²",
            "wave_speed": 1.0,
            "boundary_conditions": "Fixed ends (u(0,t) = u(L,t) = 0)",
        },
        "train_samples": len(train_files),
        "valid_samples": len(valid_files),
        "total_samples": len(train_files) + len(valid_files),
        "channels": CHANNEL_NAMES,
        "channel_labels": CHANNEL_LABELS,
        "spatial_dim": int(sample.shape[1]),
        "temporal_dim": int(sample.shape[2]),
        "dtype": str(sample.dtype),
        "shape_per_sample": list(sample.shape),
        "elements_per_sample": int(np.prod(sample.shape)),
        "estimated_size_gb": round(
            (len(train_files) + len(valid_files)) * sample.nbytes / 1e9, 2
        ),
        "normalization": norm_params,
    }
    return summary


def generate_heatmaps(train_dir, num_samples=3):
    """Export a few sample spatiotemporal fields for Plotly heatmaps."""
    train_files = sorted(train_dir.glob("string_sample_*.npy"))
    # Pick evenly spaced samples
    indices = np.linspace(0, len(train_files) - 1, num_samples, dtype=int)

    heatmaps = []
    for idx in indices:
        sample = load_sample(train_files[idx])
        sample_data = {
            "sample_index": int(idx),
            "filename": train_files[idx].name,
            "channels": {},
        }
        for ch_idx, (name, label) in enumerate(zip(CHANNEL_NAMES, CHANNEL_LABELS)):
            field = sample[ch_idx]
            sample_data["channels"][name] = {
                "label": label,
                "data": np.round(field, 4).tolist(),
                "min": round(float(field.min()), 4),
                "max": round(float(field.max()), 4),
                "mean": round(float(field.mean()), 4),
                "std": round(float(field.std()), 4),
            }
        heatmaps.append(sample_data)
    return heatmaps


def generate_metrics(train_dir, valid_dir, num_samples=200):
    """Compute per-sample metrics for dashboard charts."""
    metrics = {"train": [], "valid": []}

    for split_name, split_dir in [("train", train_dir), ("valid", valid_dir)]:
        files = sorted(split_dir.glob("string_sample_*.npy"))
        n = min(num_samples, len(files))
        indices = np.linspace(0, len(files) - 1, n, dtype=int)

        for idx in indices:
            sample = load_sample(files[idx])
            p_init = sample[0]  # p_field (initial ∂u/∂t)
            p_full = sample[1]  # full_p (full ∂u/∂t evolution)
            q_init = sample[2]  # q_field (initial ∂u/∂x)
            q_full = sample[3]  # full_q (full ∂u/∂x evolution)

            # Reconstruction error: difference between initial extrapolation and full
            p_error = np.mean((p_full[0, :] - p_init[0, :]) ** 2)
            q_error = np.mean((q_full[0, :] - q_init[0, :]) ** 2)

            # Energy: sum of squares across the field (proxy for physical energy)
            p_energy = float(np.mean(p_full**2))
            q_energy = float(np.mean(q_full**2))

            # Value range (dynamic range of the sample)
            p_range = float(p_full.max() - p_full.min())
            q_range = float(q_full.max() - q_full.min())

            # Spatial variance at final time step
            p_spatial_var = float(np.var(p_full[:, -1]))
            q_spatial_var = float(np.var(q_full[:, -1]))

            metrics[split_name].append(
                {
                    "sample_idx": int(idx),
                    "p_mse": round(float(p_error), 6),
                    "q_mse": round(float(q_error), 6),
                    "p_energy": round(p_energy, 4),
                    "q_energy": round(q_energy, 4),
                    "p_range": round(p_range, 4),
                    "q_range": round(q_range, 4),
                    "p_spatial_var": round(p_spatial_var, 4),
                    "q_spatial_var": round(q_spatial_var, 4),
                }
            )

    # Aggregate statistics
    for split in ["train", "valid"]:
        entries = metrics[split]
        if entries:
            for key in [
                "p_mse", "q_mse", "p_energy", "q_energy",
                "p_range", "q_range", "p_spatial_var", "q_spatial_var",
            ]:
                vals = [e[key] for e in entries]
                metrics[f"{split}_{key}_mean"] = round(float(np.mean(vals)), 6)
                metrics[f"{split}_{key}_std"] = round(float(np.std(vals)), 6)

    return metrics


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    train_dir = DATA_ROOT / "train"
    valid_dir = DATA_ROOT / "valid"

    if not train_dir.exists():
        print(f"ERROR: Data directory not found: {train_dir}")
        sys.exit(1)

    print("Generating summary.json...")
    summary = generate_summary(train_dir, valid_dir)
    with open(OUTPUT_DIR / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"  -> {OUTPUT_DIR / 'summary.json'}")

    print("Generating heatmaps.json...")
    heatmaps = generate_heatmaps(train_dir, NUM_HEATMAP_SAMPLES)
    with open(OUTPUT_DIR / "heatmaps.json", "w") as f:
        json.dump(heatmaps, f)
    print(f"  -> {OUTPUT_DIR / 'heatmaps.json'}")

    print("Generating metrics.json...")
    metrics = generate_metrics(train_dir, valid_dir, NUM_METRIC_SAMPLES)
    with open(OUTPUT_DIR / "metrics.json", "w") as f:
        json.dump(metrics, f)
    print(f"  -> {OUTPUT_DIR / 'metrics.json'}")

    print("Done! All assets generated.")


if __name__ == "__main__":
    main()
