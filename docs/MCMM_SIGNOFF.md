# MCMM and Signoff Extension

The included flows stop at signoff preparation unless the required technology views and tools are available.

A production backend project should eventually add:

1. **MCMM scenarios** — setup/hold analysis across relevant process, voltage, temperature and RC corners.
2. **Post-route extraction** — technology-qualified parasitic extraction rather than placement/global-route estimates.
3. **SI-aware STA** — where required by the technology and project methodology.
4. **Physical verification** — DRC, LVS, antenna and density/fill checks using the process-qualified rule decks.
5. **Power integrity** — static/dynamic IR drop and electromigration checks with realistic activity/current assumptions.
6. **ECO closure** — timing/DRC ECOs followed by re-extraction and re-verification.
7. **Final data** — stream-out only after signoff criteria are met.

Do not report "tapeout ready" merely because detailed routing completed.
