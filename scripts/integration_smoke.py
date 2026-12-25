"""Exercise the full local Compose pipeline using synthetic code only."""
import json
import subprocess
import time
import tempfile
from pathlib import Path
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8082"


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=10) as response:
        return json.load(response)


def wait_for_api():
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        try:
            get("/api/scans")
            return
        except (OSError, ValueError):
            time.sleep(3)
    raise AssertionError("API did not become ready through Nginx")


def main():
    wait_for_api()
    with urllib.request.urlopen(BASE + "/", timeout=10) as response:
        assert response.status == 200
        assert "text/html" in response.headers.get("Content-Type", "")
    source = "def add(a, b):\n    return a + b\n"
    with tempfile.TemporaryDirectory() as temp:
        files = [Path(temp) / name for name in ("first.py", "second.py")]
        for file in files:
            file.write_text(source, encoding="utf-8")
        result = subprocess.run(
            ["curl", "--fail", "--silent", "--show-error", "--max-time", "30",
             "-F", f"files=@{files[0]};type=text/plain",
             "-F", f"files=@{files[1]};type=text/plain", BASE + "/api/scan"],
            capture_output=True, text=True, check=True,
        )
    scan = json.loads(result.stdout)["scanId"]
    deadline = time.monotonic() + 180
    while time.monotonic() < deadline:
        status = get(f"/api/scan/{scan}/status")
        if status["status"] == "FAILED":
            raise AssertionError("Synthetic scan failed")
        if status["status"] == "DONE":
            break
        time.sleep(3)
    else:
        raise AssertionError("Synthetic scan did not finish")
    results = get(f"/api/scan/{scan}/results")
    assert results["meta"]["n_files"] == 2, results
    assert results["meta"]["n_pairs"] == 1, results
    assert len(results["pairs"]) == 1, results
    assert results["pairs"][0]["similarity"] == 100.0, results
    assert get(f"/api/files/{scan}/first.py")["content"] == source
    print("PASS: Nginx, API, Kafka workers, PostgreSQL results and MinIO file retrieval")


if __name__ == "__main__":
    main()
