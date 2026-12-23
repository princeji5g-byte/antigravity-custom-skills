---
name: anti-telemetry-offline-bundler
description: "Techniques for eliminating external telemetry, tracking, and ad SDKs (Poki, GameAnalytics, AdSense) to create self-contained 100% offline gaming bundles."
---

# Anti-Telemetry & Offline Bundler Skill

## 1. SDK Neutralization Standards
- **Poki SDK (`poki-sdk.js`):**
  - Replace remote script with local stub:
    ```javascript
    window.PokiSDK = {
        init: function() { return Promise.resolve(); },
        commercialBreak: function() { return Promise.resolve(); },
        rewardedBreak: function() { return Promise.resolve(true); },
        gameplayStart: function() {},
        gameplayStop: function() {},
        happyTime: function() {}
    };
    ```
- **GameAnalytics / Deer Cat Analytics:**
  - Mock `GameAnalytics.addProgressionEvent` and `GameAnalytics.addDesignEvent` as no-op functions.
  - Intercept network fetch/XHR calls matching `*.gameanalytics.com`, `*.google-analytics.com`, or `api.poki.com` and return immediate HTTP 200 `{ "status": "ok" }`.

## 2. Standalone PWA & Offline Caching
- Include Service Worker caching all WebAssembly bytecode, textures, and sounds for true zero-network flight play.

