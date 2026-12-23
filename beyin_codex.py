"""Beyin olarak Codex. Boş geçici klasörde, salt okunur, kabuk aracı kapalı. Araç kullanırsa hata verir."""
import json, subprocess, tempfile

def beyin(yazi, sistem=""):
    with tempfile.TemporaryDirectory() as bos:
        p = subprocess.run(["codex", "exec", "--json", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral",
                            "-m", "gpt-6-luna", "-s", "read-only", "-c", "features.shell_tool=false", "-c", 'web_search="disabled"',
                            "-C", bos, "-"], input=f"{sistem}\n\n{yazi}", capture_output=True, text=True, timeout=120)
    olay = [json.loads(s) for s in p.stdout.splitlines() if s.startswith("{")]
    parca = [o["item"] for o in olay if o.get("type") == "item.completed"]
    arac = [i["type"] for i in parca if i["type"] not in ("agent_message", "reasoning", "error")]
    metin = [i["text"] for i in parca if i["type"] == "agent_message"]
    if arac or not metin:
        raise RuntimeError(f"araç={arac} çıkış={p.returncode} {p.stderr[-300:]} {p.stdout[-300:]}")
    return metin[-1].strip()
