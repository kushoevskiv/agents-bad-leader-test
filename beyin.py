import subprocess

SISTEM = "Sen küçük bir ajanın beynisin. Kısa cevap ver."

def beyin(yazi, sistem=SISTEM):
    komut = ["claude", "-p", "--model", "haiku",
             "--tools", "",
             "--setting-sources", "",
             "--strict-mcp-config",
             "--no-session-persistence",
             "--system-prompt", sistem]
    sonuc = subprocess.run(komut, input=yazi, capture_output=True, text=True, cwd="oda")
    return sonuc.stdout.strip() or sonuc.stderr.strip()
