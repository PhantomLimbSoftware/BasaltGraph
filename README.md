# BasaltGraph

Live inference topology and statistical graphing for local [Basalt](https://basaltllm.com) LLM servers.

![BasaltGraph dashboard](screenshot.png)

A single-page dashboard that polls a running Basalt server and renders its live inference topology: per-slot state, prefill/decode throughput (tok/s), KV context usage, VRAM, MoE expert cache, speculative-decoding accept rates, pipeline gaps and cache reuse — with a topology view of how requests flow through the server.

## How it works

Basalt sends no CORS headers, so the page must be same-origin with its metrics endpoint. `server.py` is a tiny stdlib HTTP server that:

- serves `index.html` at `/`
- proxies `GET /metrics` and `GET /slots` to the local Basalt server (`http://127.0.0.1:11436` by default)

Everything binds to `127.0.0.1` — nothing is exposed beyond the local machine.

## Run it

```bash
# requires a running Basalt server on 127.0.0.1:11436
python3 server.py
# open http://localhost:8452/
```

No dependencies beyond the Python standard library. If Basalt is offline, the page shows an "OFFLINE — waiting" banner and recovers automatically when the server comes back.

## Layout

```
index.html   the whole dashboard (self-contained, no build step)
server.py    same-origin page server + /metrics + /slots proxy (port 8452)
```

The Basalt endpoint can be changed in `server.py` (`BASALT = 'http://127.0.0.1:11436'`).