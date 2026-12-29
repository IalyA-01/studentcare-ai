---
title: StudentCare AI
emoji: 🎓
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# StudentCare AI

StudentCare AI is a FastAPI application that uses a local, pretrained multilingual zero-shot classification model to classify a student's description into predefined difficulty categories.

The model is not trained by this project. It is downloaded once and then executed locally with CPU inference.

## Categories

- Difficultés académiques
- Difficultés financières
- Stress et motivation
- Problèmes administratifs
- Orientation universitaire

## Requirements

- Python 3.11
- 2 GB RAM minimum; 4 GB or more recommended
- About 500 MB of free disk space for the model
- Internet access for the initial model download
- Docker Desktop or Docker Engine, optionally for container execution

## Project structure

```text
app/
  classifier.py
  main.py
  schemas.py
models/
  studentcare-model/
scripts/
  download_model.py
tests/
  test_api.py
  test_classifier.py
requirements.txt
```

## Linux setup

Run these commands from the project directory.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts/download_model.py
```

To verify that the model loads locally:

```bash
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python -c "from app.classifier import Classifier; print(Classifier().predict('Je ne peux pas payer mes frais de scolarité.'))"
```

Start the API:

```bash
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Windows setup

The following commands use PowerShell. Run them from the project directory.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python scripts\download_model.py
```

If PowerShell prevents virtual environment activation, allow scripts for the current user:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

To verify that the model loads locally:

```powershell
$env:HF_HUB_OFFLINE="1"
$env:TRANSFORMERS_OFFLINE="1"
python -c "from app.classifier import Classifier; print(Classifier().predict('Je ne peux pas payer mes frais de scolarité.'))"
```

Start the API:

```powershell
$env:HF_HUB_OFFLINE="1"
$env:TRANSFORMERS_OFFLINE="1"
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Alternatively, open Command Prompt and activate with:

```bat
.venv\Scripts\activate.bat
```

## API endpoints

- `GET /` - application presentation
- `GET /health` - model availability check
- `POST /predict` - classify a student difficulty
- `GET /docs` - interactive Swagger documentation

Example prediction request:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"message":"Je rencontre des difficultés en programmation. Mes résultats sont faibles."}'
```

Example response:

```json
{
  "category": "difficultés académiques",
  "score": 0.85,
  "all_results": [
    {
      "category": "difficultés académiques",
      "score": 0.85
    }
  ]
}
```

Scores are ranking scores, not calibrated probabilities or medical diagnoses.

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `MODEL_PATH` | `./models/studentcare-model` | Local model directory |
| `TRANSFORMERS_OFFLINE` | `1` | Prevent Transformers from online model access |
| `HF_HUB_OFFLINE` | `1` | Prevent Hugging Face Hub network access |

Linux:

```bash
export MODEL_PATH=./models/studentcare-model
export TRANSFORMERS_OFFLINE=1
export HF_HUB_OFFLINE=1
```

PowerShell:

```powershell
$env:MODEL_PATH="./models/studentcare-model"
$env:TRANSFORMERS_OFFLINE="1"
$env:HF_HUB_OFFLINE="1"
```

## Tests

Install the dependencies, then run:

```bash
python -m pytest
```

This default run excludes tests marked `integration` and does not require model inference.

Run the real-model integration test:

```bash
python -m pytest tests/test_classifier.py -m integration -q
```

Run the API tests:

```bash
python -m pytest tests/test_api.py -q
```

## Docker

The application can be started with Docker Compose:

```bash
docker compose up --build
```

The local Compose service uses port `7860`, matching Hugging Face Spaces.

Build and run the image manually with:

```bash
docker build -t studentcare-ai .
docker run --rm -p 7860:7860 studentcare-ai
```

The image downloads the model during the build. Open `http://localhost:7860/docs`
and check `http://localhost:7860/health` before calling `/predict`.

## Hugging Face Spaces

Create a Docker Space and push this repository to the Space repository. The
Space builds the Dockerfile and starts the API on port 7860. Once the Space is
running, its `/docs`, `/health`, and `/predict` endpoints are available at its
`hf.space` URL. Check the build logs if the model download or startup fails.

GitHub Actions runs the unit tests, builds the Docker image and exercises the
API with the real model on pushes and pull requests. To enable deployment after
successful checks on `main`, set the GitHub Actions repository variable
`HF_SPACE_ID` to `username/space-name` and the repository secret `HF_TOKEN` to a
Hugging Face token with write access to that Space. The deployment job is skipped
until `HF_SPACE_ID` is set. Run the workflow manually to deploy after setup.

Docker Desktop on Windows requires WSL2 and the Docker WSL integration to be enabled.

On Linux, start Docker with your distribution's service manager if it is installed:

```bash
sudo systemctl enable --now docker
```

## Hugging Face Spaces deployment

1. Create a Hugging Face account and sign in.
2. Create a new Space.
3. Select **Docker** as the SDK and an appropriate hardware tier.
4. Keep the repository name in `owner/space-name` format.
5. In the GitHub repository, open **Settings > Secrets and variables > Actions**.
6. Add these repository secrets:
   - `HF_USERNAME`: your Hugging Face username
   - `HF_TOKEN`: a Hugging Face write-access token
   - `HF_SPACE_REPOSITORY`: the full repository name, for example `username/studentcare-ai`
7. Push changes to `main`. GitHub Actions tests the code and pushes the repository to the Hugging Face Space.

The Hugging Face Docker Space exposes the application on port `7860`. The model is downloaded during the image build because model weights are not stored in Git.

To verify the deployed service, open:

```text
https://OWNER-STUDENTCARE-AI.hf.space
```

The exact URL is shown on the Space's **Settings** page.

## Troubleshooting

### `ModuleNotFoundError: No module named 'transformers'`

The virtual environment is not active or is not being used. Activate `.venv` and run `python` again.

Linux:

```bash
source .venv/bin/activate
which python
```

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
where.exe python
```

### Model directory missing

Download the model before starting the API:

```bash
python scripts/download_model.py
```

### Download interrupted

Rerun the download script. Hugging Face can reuse complete cached files and resume where possible. For a cleaner retry:

```bash
HF_HUB_DISABLE_XET=1 python scripts/download_model.py
```

On PowerShell:

```powershell
$env:HF_HUB_DISABLE_XET="1"
python scripts/download_model.py
```

## Security and privacy

- Never commit API tokens or secrets.
- User descriptions are processed in memory and are not stored by the current application.
- Classification results are orientation indicators and do not constitute psychological or financial diagnosis.
