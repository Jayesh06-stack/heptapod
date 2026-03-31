# ML4DQM: Modular MLOps for CMS Data Quality Monitoring

This repository implements a modular, configuration-driven framework for real-time anomaly detection in CMS detector data. It is designed to be lightweight, scalable, and compatible with High-Energy Physics (HEP) data formats.

##  Key Features
* **YAML-Driven Logic:** Physics thresholds and model parameters are decoupled from the core logic for real-time adjustability.
* **HEP-Native Ingestion:** Uses **Uproot** and **Awkward Array** for memory-efficient streaming of .root files.
* **Manifold Learning:** Implements an Autoencoder architecture to monitor reconstruction error as a proxy for detector anomalies.

##  Repository Structure
* \`/data/loaders/\`: Streamers for remote CMS datasets (e.g., Zmumu.root).
* \`/models/architectures/\`: PyTorch implementation of the DQM Autoencoder.
* \`/deployment/configs/\`: Centralized \`.yaml\` files for detector station metadata and physics thresholds.
* \`/tools/\`: Utility scripts for YAML parsing and data normalization.

## Usage
1. **Configure:** Edit \`deployment/configs/dqm_thresholds.yaml\` to set PT thresholds.
2. **Stream:** Run \`python3 data/loaders/cms_streamers.py\` to fetch and filter physics events.
3. **Analyze:** Future integration includes training the \`models/architectures/anomaly_detector.py\` on JSON data.

---
**Status:** Initial Prototype for GSoC 2026 Proposal (ML4SCI - CMS DQM)
