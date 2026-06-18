# Fix Environment Issues for DSI Application

## Goal
Resolve import and version errors when executing `src\main.py` by updating dependencies, configuring model download directory, and ensuring the virtual environment is correctly set up.

## User Review Required
> [!IMPORTANT]
> This plan will modify `requirements.txt` (or create one if missing) and update the `fresh_install.bat` script. Ensure you have backup of any custom changes.

## Open Questions
- Do you have any specific version constraints for `torch` or CUDA that must be preserved?
- Should we pin versions for `diffusers` and `transformers` to maintain compatibility with your existing code?
- Is there a preferred location for the `.model` directory (project root is fine per your global rule).

## Proposed Changes
---
### Dependency Updates
- **[MODIFY] requirements.txt**
  - Add/upgrade `tokenizers>=0.22.0,<0.24.0`.
  - Add `transformers>=4.40.0`.
  - Add `diffusers>=0.27.0`.
  - Add `accelerate` (latest) for GPU support.
  - Optionally add `controlnet` extras: `diffusers[torch]` if needed.

### Script Adjustments
- **[MODIFY] fresh_install.bat**
  - Activate virtual environment.
  - Run `pip install -r requirements.txt`.
  - Set environment variable `HF_HOME=.model` before running the app.
  - Ensure the `.model` directory exists (`mkdir .model`).

### Code Adjustments (if needed)
- **[MODIFY] src\main.py**
  - Add fallback for missing `ControlNet` import with a try/except and informative warning.
  - Optionally wrap model loading in a function that respects `HF_HOME`.

### Verification Plan
- Re‑run `python src\main.py` after applying changes.
- Confirm that the previous import errors are resolved.
- Verify that models are downloaded into the `.model` folder.

---
## Verification Plan
### Automated Tests
- None (manual verification sufficient).

### Manual Verification
1. Activate the venv: `venv\Scripts\activate`.
2. Execute `python src\main.py`.
3. Observe successful initialization messages without traceback.
4. Check that `.model` contains downloaded model files.

