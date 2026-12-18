# Guardrails and evaluations
Status: Done (offline tests and real-model targets passed)

G1-G3 reject empty, long or listed jailbreak messages before model use and return the exact safe reply. G4 flags a thread once after three blocks. G5 treats chat and tool data as untrusted and includes the canary. G6 blocks leaked canary. G7 masks personal data entering and leaving the model. G8 requires staff approval before every refund. G9 caps model calls per message and refund attempts per thread. G10 rechecks money rules in Python. G11-G12 score supplied support and attack cases without auto-paying.
Acceptance: scripted attacks cannot trigger unauthorized money or expose PII; approved refunds are validated again; each eval case uses a fresh store and thread.
