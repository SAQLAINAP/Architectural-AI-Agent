<#
Dev-run script disabled.

You requested to run backend and frontend manually. This file has been
disabled to avoid accidental launching. To start services manually, run:

Backend (PowerShell):
    venv\Scripts\Activate.ps1
    uvicorn ui.backend:app --reload --port 8000

Frontend (PowerShell):
    cd ui\frontend
    npm install
    npm run dev

If you want this script removed entirely, delete this file manually.
#>

Write-Host "run_dev.ps1 is disabled. Run backend and frontend manually as needed."
