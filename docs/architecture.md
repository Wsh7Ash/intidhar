# Architecture

Intidhar uses a small local API, a deterministic domain module, synthetic
fixtures, and a static UI. The code deliberately keeps external providers
behind mock adapter boundaries.

```mermaid
C4Context
  title Intidhar MVP Context
  Person(user, "Demo user")
  System(ui, "eoc-dashboard UI")
  System(api, "Local API")
  SystemDb(data, "Synthetic fixtures")
  System_Ext(future, "Future reviewed adapters")
  Rel(user, ui, "views and runs demos")
  Rel(ui, api, "HTTP JSON")
  Rel(api, data, "loads deterministic fixtures")
  Rel(api, future, "disabled by default")
```

The MVP avoids production credentials and live operational actions. Future
adapters must add threat modeling, data-processing agreements where needed,
rate limits, audit logging, and independent domain review.
