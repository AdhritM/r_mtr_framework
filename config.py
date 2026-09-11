"""
Configuration settings for the R-MTR evaluation pipeline.
Defines parameters for preprocessing, datasets, models, and output directories.
"""

import os

# Base directory for outputs
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "benchmark_results")
PLOTS_DIR = os.path.join(OUTPUT_DIR, "plots")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)

# Signal Processing & Spatial Virtualization Configuration
SAMPLING_FREQ = 250.0
FREQ_BANDS = {
    'mu': (8.0, 12.0),
    'beta_low': (12.0, 20.0),
    'beta_high': (20.0, 30.0)
}

VIRTUAL_SENSOR_COUNT = 16
GRID_RESOLUTION = 30  # Spline interpolation grid density

# Standard 5 MOABB Datasets (Motor Imagery Paradigm)
# Limited subjects per dataset for fast end-to-end validation
DATASET_CONFIGS = {
    'BNCI2014_001': {'subjects': [1, 2], 'n_classes': 2},
    'PhysioNet': {'subjects': [1, 2], 'n_classes': 2},
    'Cho2017': {'subjects': [1, 2], 'n_classes': 2},
    'Shin2016': {'subjects': [1, 2], 'n_classes': 2},
    'Weibo2014': {'subjects': [1, 2], 'n_classes': 2}
}

# Hyperparameter search space for condition ceiling
COND_CEILING_GRID = [100.0, 500.0, 1000.0, 5000.0]
