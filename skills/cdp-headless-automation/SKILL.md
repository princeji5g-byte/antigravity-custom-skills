---
name: cdp-headless-automation
description: "Production Chrome DevTools Protocol (CDP) WebSocket automation, headless Edge/Chrome test harnesses, canvas assertions, and frame benchmarking."
---

# CDP Headless Browser Automation Skill

## 1. Raw WebSocket CDP Protocol
- Launch Edge/Chrome with remote debugging:
  `msedge.exe --headless=new --disable-gpu --remote-debugging-port=9222 about:blank`
- Fetch targets from `http://127.0.0.1:9222/json`.
- **Target Filtering Rule:** Filter targets by `type == "page"` and URL matching target port/host. Never connect to extension background targets (`chrome-extension://`).

## 2. Frame Framing Specification (RFC 6455)
- Support both small (<126 bytes) and extended (>=126 bytes) payload lengths:
  ```python
  def make_frame(data_bytes):
      length = len(data_bytes)
      mask = b"\x11\x22\x33\x44"
      if length < 126:
          header = bytearray([0x81, 0x80 | length])
      elif length < 65536:
          header = bytearray([0x81, 0xFE, (length >> 8) & 0xFF, length & 0xFF])
      else:
          header = bytearray([0x81, 0xFF]) + length.to_bytes(8, "big")
      header.extend(mask)
      masked_payload = bytearray(b ^ mask[i % 4] for i, b in enumerate(data_bytes))
      return bytes(header) + bytes(masked_payload)
  ```

## 3. Live Canvas & State Assertions
- Use `Runtime.evaluate` with `awaitPromise: true` to query in-game global state (`window.Game`, `MenuControl`).
- Use `Page.captureScreenshot` to capture PNG validation artifacts.

