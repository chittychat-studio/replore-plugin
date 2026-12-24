"""Write dist/replore-chatgpt-<version>.zip: the files the ChatGPT plugin form asks for. Run: python tools/make_chatgpt_zip.py [demo video address]"""
import json, sys, zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]
p = json.loads((R / "plugin.json").read_text(encoding="utf-8"))
o = p["extensions"]["com.openai"]
if len(sys.argv) > 1:
    o["review"]["demo_recording_url"] = sys.argv[1]
i, t = o["interface"], o["review"]["test_cases"]
bad = [m for ok, m in [
    (len(i["displayName"]) <= 30, "displayName over 30"), (len(i["shortDescription"]) <= 30, "shortDescription over 30"), (len(i["longDescription"]) <= 4000, "longDescription over 4000"),
    (len(i["defaultPrompt"]) <= 3 and all(len(x) <= 128 for x in i["defaultPrompt"]), "defaultPrompt"), (len(t["positive"]) == 5 and len(t["negative"]) == 3, "needs 5 positive and 3 negative tests"),
    ((R / "claude/skills/find-open-source/SKILL.md").read_bytes() == (R / "skills/find-open-source/SKILL.md").read_bytes(), "claude/ has a different copy of the skill"),
    (all(i[k].startswith("https://") for k in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL")), "web addresses")] if not ok]
if bad:
    sys.exit("fix first: " + ", ".join(bad))
(R / "dist").mkdir(exist_ok=True)
out = R / "dist" / f"replore-chatgpt-{p['version']}.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("plugin.json", json.dumps(p, indent=2, ensure_ascii=False))
    for f in ["mcp.json", "assets/logo.png", *[x.relative_to(R).as_posix() for x in (R / "skills").rglob("*") if x.is_file()]]:
        z.write(R / f, f)
print(out.name, zipfile.ZipFile(out).namelist(), "" if len(sys.argv) > 1 else "(no demo video address yet: the form needs one)")
