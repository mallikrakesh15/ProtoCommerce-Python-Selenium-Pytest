import shutil
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent

# Reports directory
REPORT_DIR = BASE_DIR / "reports"

# Old report locations
ALLURE_RESULTS = REPORT_DIR / "allure-results"
ALLURE_REPORT = REPORT_DIR / "allure-report"
PYTEST_REPORT = REPORT_DIR / "pytest-report" / "index.html"

# Create Reports directory if it doesn't exist
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Remove previous Allure results
if ALLURE_RESULTS.exists():
    shutil.rmtree(ALLURE_RESULTS)

# Remove previous generated Allure HTML report
if ALLURE_REPORT.exists():
    shutil.rmtree(ALLURE_REPORT)

# Remove previous PyTest HTML report
if PYTEST_REPORT.exists():
    PYTEST_REPORT.unlink()

# Create fresh Allure results directory
ALLURE_RESULTS.mkdir(parents=True, exist_ok=True)

print("Previous reports cleaned successfully!")