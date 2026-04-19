from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def main() -> int:
    root = Path.cwd() / ".codex" / "scopus-pinn-tight-batches"
    root.mkdir(parents=True, exist_ok=True)

    script = Path(r"C:\Users\wt\.codex\skills\scopus-search\scripts\scopus_search.py")
    base_query = (
        'TITLE("physics-informed neural network" OR "physics informed neural network" '
        'OR "physics-informed neural networks" OR "physics informed neural networks") '
        'AND (DOCTYPE(ar) OR DOCTYPE(re)) '
        'AND NOT TITLE(correction OR corrigendum OR erratum OR editorial OR retraction)'
    )
    years = list(range(2026, 2015, -1))
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    manifest_path = root / "manifest.json"
    log_path = root / "run.log"
    manifest: dict[str, object] = {
        "query": base_query,
        "started_at": datetime.now().isoformat(timespec="seconds"),
        "status": "running",
        "year_batches": [],
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    with log_path.open("a", encoding="utf-8") as log:
        log.write(f"[{datetime.now().isoformat(timespec='seconds')}] 开始缩紧版批量导出\n")
        log.write(f"query: {base_query}\n")
        for year in years:
            year_query = f"({base_query}) AND PUBYEAR = {year}"
            out_path = root / f"pinn_tight_{year}.json"
            log.write(f"[{datetime.now().isoformat(timespec='seconds')}] 导出年份 {year}\n")
            log.flush()
            cmd = [
                sys.executable,
                str(script),
                year_query,
                "--get-all",
                "--use-cursor",
                "--abstract-limit",
                "0",
                "--json",
            ]
            with out_path.open("w", encoding="utf-8", newline="") as fout:
                proc = subprocess.run(
                    cmd,
                    stdout=fout,
                    stderr=subprocess.PIPE,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    env=env,
                )

            batch_info: dict[str, object] = {
                "year": year,
                "query": year_query,
                "output_file": str(out_path),
                "return_code": proc.returncode,
            }
            if proc.returncode == 0:
                try:
                    data = json.loads(out_path.read_text(encoding="utf-8"))
                    batch_info["total_hits"] = data.get("total_hits")
                    batch_info["exported_entries"] = len(data.get("entries", []))
                    log.write(
                        f"[{datetime.now().isoformat(timespec='seconds')}] 年份 {year} 完成，"
                        f"total_hits={batch_info['total_hits']} exported={batch_info['exported_entries']}\n"
                    )
                except Exception as exc:  # noqa: BLE001
                    batch_info["parse_error"] = str(exc)
                    log.write(
                        f"[{datetime.now().isoformat(timespec='seconds')}] 年份 {year} 完成但解析失败：{exc}\n"
                    )
            else:
                batch_info["stderr"] = proc.stderr
                log.write(
                    f"[{datetime.now().isoformat(timespec='seconds')}] 年份 {year} 失败：{proc.stderr}\n"
                )

            year_batches = manifest.get("year_batches")
            if isinstance(year_batches, list):
                year_batches.append(batch_info)
            manifest["updated_at"] = datetime.now().isoformat(timespec="seconds")
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

        manifest["status"] = "completed"
        manifest["finished_at"] = datetime.now().isoformat(timespec="seconds")
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        log.write(f"[{datetime.now().isoformat(timespec='seconds')}] 全部年份完成\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
