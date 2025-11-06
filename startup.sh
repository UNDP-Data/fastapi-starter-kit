#!/bin/bash

# =============================================================================
# Custom startup command for Azure Web Apps
# =============================================================================
gunicorn app.main:app --workers 2 -k uvicorn.workers.UvicornWorker
