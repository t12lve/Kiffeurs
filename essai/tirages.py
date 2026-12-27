"""Pour chaque modele qui peut porter un vernis d'orteil ou une cheville : N tirages de ses tenues, et quelles pieces arrivent AVEC la demande puis partent avec elle.
Usage : tirages.py [tirages par modele]. Resultat : tirages.txt (modele tenue piece)."""
import os, re, sys, time
E, R = "D:/Kiffeur/essai/", "D:/Kiffeur/runtime/native/"; K = int(sys.argv[1]) if len(sys.argv) > 1 else 40
r = open(E + "reperer.luau", encoding="utf-8").read(); f = open(E + "fouille.luau", encoding="utf-8").read(); M = {}
FAITS = {l.split()[1] for n in (1, 2, 3) if os.path.exists(E + "tirages_%d.txt" % n) for l in open(E + "tirages_%d.txt" % n) if l.startswith("MODELE")}
for l in open(E + "fouille.txt", encoding="utf-8"):
    m = re.match(r"PIECE (vernis|cheville) bt=0 piece=(\w+) modele=([a-z]\w+) tenues=([\w,]+)", l)
    if m and m[3] not in FAITS: M[m[3]] = m[4].split(",")
log = lambda: open(R + "vise.log", encoding="utf-8", errors="replace").read().splitlines()
b = re.findall(r"matched target image:.*?base=(0x[0-9A-Fa-f]+)", "\n".join(log()))[-1]; run = "T" + time.strftime("%H%M%S")
tete = "--!nocheck\n" + re.search(r"local BASE.*", r)[0].replace("@BASE@", b).replace("@RUN@", run) + "\n"
src = r[r.index("local N = "):r.index("local started")].replace("@RUN@", run).replace("@FEET@", f[f.index("local function rd("):f.index("local function variants(")])
corps = '''
local JOBS, started = { %s }, false
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    local function here() local s = {}; for key, w in feet() do if string.sub(key, 1, 1) == "0" and KIND[w[1]] ~= "main" then s[string.sub(key, 2)] = true end end; return s end
    for _, j in JOBS do
        for k = 1, %d do
            local o = j[2][(k - 1) %% #j[2] + 1]
            local before = here()
            local ok, h = pcall(N, "VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(j[1]), tonumber(o, 16))
            if ok and vise.native.handle_valid(h) then
                wait_until(4000, function() return N("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", h) end)
                local new = {}
                for p in here() do if not before[p] then new[p] = true end end
                N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", h)
                if next(new) then
                    vise.wait(300)
                    local after = here()
                    for p in new do if not after[p] then log("TIR " .. j[1] .. " " .. o .. " " .. p) end end
                end
            end
            vise.wait(0)
        end
        log("MODELE " .. j[1])
    end
    log("FIN")
end)
''' % (", ".join('{ "%s", { %s } }' % (m, ", ".join('"%s"' % o for o in v)) for m, v in M.items()), K)
F = R + "scripts/kiffeurs_tirages.luau"; n0 = len(log()); open(F, "w", encoding="utf-8", newline="\n").write(tete + src + corps); t = time.time(); print(len(M), "modeles")
while time.time() - t < 540:
    L = [x for x in log()[n0:] if run in x or ("kiffeurs_tirages" in x and "ERROR" in x)]
    open(E + "tirages.txt", "w", encoding="utf-8").write("\n".join(x.split(run + " ")[-1] for x in L) + "\n")
    if any(x.endswith("FIN") or "ERROR" in x for x in L): break
    time.sleep(1)
os.remove(F); print(L[-1][-200:], "%.0f s" % (time.time() - t))
