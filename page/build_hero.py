"""Insert the header scene (page/hero.html) at the top of docs/previous.html, with numbers from results.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    res = json.loads((ROOT / "results.json").read_text())
    data = {"steps": res["per_cycle"], "red": res["reduction_pct"], "annual": res["annual_per_line"]["orders as they arrive"], "plant": {"log_target": res["plant"]["log_target"]}, "base": res["baseline_recipe"], "opt": res["optimised_recipe"]}
    block = (ROOT / "page/hero.html").read_text().replace("__HERO__", json.dumps(data))
    idx = ROOT / "docs/previous.html"
    s = re.sub(r"\n?<!--HEADER-->.*?<!--/HEADER-->\n?", "\n", idx.read_text(), flags=re.S)
    j = s.index(">", s.index("<body")) + 1
    idx.write_text(s[:j] + "\n<!--HEADER-->\n" + block + "\n<!--/HEADER-->\n" + s[j:])
    print("hero inserted")


if __name__ == "__main__":
    main()
