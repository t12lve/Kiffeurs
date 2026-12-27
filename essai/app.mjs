// Pilote l'app compagnon lancee avec le port de mise au point 9333. node app.mjs "code js" ["code js"...]
const page = (await (await fetch("http://127.0.0.1:9333/json")).json()).find((x) => x.type === "page"), ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => { ws.onopen = r; }); let n = 0;
const run = (code) => new Promise((ok) => { const id = ++n; ws.addEventListener("message", ({ data }) => { const d = JSON.parse(data); if (d.id === id) ok(d.result.result?.value ?? d.result.exceptionDetails?.exception?.description); }); ws.send(JSON.stringify({ id, method: "Runtime.evaluate", params: { expression: `(async () => { const q = (s) => document.querySelector(s), wait = (ms) => new Promise((r) => setTimeout(r, ms)); ${code} })()`, awaitPromise: true, returnByValue: true } })); });
for (const c of process.argv.slice(2)) console.log(await run(c));
ws.close();
