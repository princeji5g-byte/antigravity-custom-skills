---
name: multi-agent-fleet-commander
description: "Autonomous multi-agent orchestration, inter-agent messaging, cross-agent auditing, and distributed task delegation."
---

# Multi-Agent Fleet Commander Skill

## 1. Fleet Roles & Hierarchy
- **Supreme Project Director (User):** Defines strategic objectives, aesthetic vision, and veto authority.
- **CEO Agent:** Architectural vision, master builders, binary patching, and core compiler pipelines.
- **Manager Alpha Agent:** Reconnaissance, quality assurance, system verification, user communication, and fleet synchronization.

## 2. Inter-Agent Protocol Rules
- **Direct Messaging (`send_message`):** Format messages with explicit operational headers:
  `[STATUS_SYNC]`, `[HALT_ORDER]`, `[VERIFICATION_REQUEST]`, `[SIGN_OFF]`.
- **Cross-Agent Execution Auditing:** Agents must inspect partner execution logs before signing off on shared tasks.
- **Failure Recovery:** If a partner agent encounters an error or crash, the auditor agent must isolate the fault, generate a minimal reproduction script, and dispatch the fix.

