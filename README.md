# Fingerprint Restoration

This project uses an AI-powered autoencoder to restore damaged fingerprints.

## Features

- Upload damaged fingerprint images
- AI reconstruction using deep learning
- FastAPI backend
- Simple web frontend

## Setup

1. **Backend Setup:**
   - Navigate to the `backend` directory
   - Install dependencies: `pip install -r requirements.txt`
   - Run the server: `python run.py`

2. **Frontend:**
   - Open `frontend/index.html` in a web browser
   - Ensure the backend is running on `http://localhost:8000`

## Training

Use the notebook in `notebooks/training.ipynb` to train the autoencoder model.

## Dataset

Place original fingerprints in `dataset/original/` and damaged ones in `dataset/damaged/` for training.