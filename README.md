# BasaltGraph

Live inference topology and statistical graphing for local [Basalt](https://basaltllm.com) LLM servers.

![BasaltGraph dashboard](screenshot.png)

A single-page dashboard that polls a running Basalt server and renders its live inference topology: per-slot state, prefill/decode throughput (tok/s), KV context usage, VRAM, MoE expert cache, speculative-decoding accept rates, pipeline gaps and cache reuse — with a topology view of how requests flow through the server.

## How it works

Basalt sends no CORS headers, so the page must be same-origin with its metrics endpoint. `server.py` is a tiny stdlib HTTP server that:

- serves `index.html` at `/`
- proxies `GET /metrics` and `GET /slots` to the local Basalt server (`http://127.0.0.1:11436` by default)

The page server binds to `0.0.0.0:8452`, so the dashboard is reachable from other machines on your LAN (firewall it to taste). The Basalt endpoint it proxies to stays on `127.0.0.1:11436` by default.

## Run it

```bash
# requires a running Basalt server on 127.0.0.1:11436
python3 server.py
# open http://localhost:8452/ (or http://<this-host>:8452/ from the LAN)
```

No dependencies beyond the Python standard library. If Basalt is offline, the page shows an "OFFLINE — waiting" banner and recovers automatically when the server comes back.

## Views

![BasaltGraph labeled views](views_labeled.png)

1. **Header** — title, model/GPU line, uptime, status badge
2. **Toolbar** — PHYSICS / STABILIZE / LABELS / STATS / LIGHT / FULLSCREEN toggles
3. **Topology graph** — force-directed view: GPUs, KV pool, slots, router + 64-bin expert ring orbit
4. **Zoom controls** — + / − / fit
5. **Spec decisions strip** — per-decision accept/reject cells + running %
6. **MoE expert spectrum** — routing heat across all 10,240 experts (binned ×64)
7. **LED strips** — TOK/S · GPU 0 · GPU 1 · KV CTX
8. **Rolling waterfall** — 60 s window @ 4 Hz: tok/s, GPU util, phase
9. **Stats tiles** — footer counters

Every number on the page comes from live `/metrics` + `/slots` polling — nothing is simulated. At idle the dashboard stays ambiently alive without faking data: the KV pool pulses once per second while the server answers, the expert ring orbits slowly, and a faint scan sweep crosses the waterfall only when it is genuinely idle.

## Layout

```
index.html   the whole dashboard (self-contained, no build step)
server.py    same-origin page server + /metrics + /slots proxy (port 8452)
```

The Basalt endpoint can be changed in `server.py` (`BASALT = 'http://127.0.0.1:11436'`).