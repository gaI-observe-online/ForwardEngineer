# D9 Forward Engineer — GAI-OBSERVE Code Generation Service

**Persona:** D9 Forward Engineer  
**Tier:** Domain Specialist  
**Role:** Code generation, TDD, API design, security hardening  
**Version:** 1.0.0  
**License:** MIT

---

## Overview

The D9 Forward Engineer generates production code with test-driven development and security hardening.

---

## Quick Start

```bash
docker compose up -d
curl http://localhost:8000/health
```

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Liveness probe |
| `/ready` | GET | Readiness probe |
| `/metrics` | GET | Prometheus metrics |
| `/api/v1/code/generate` | POST | Generate code |
| `/api/v1/api/design` | POST | Design API |
| `/api/v1/languages` | GET | List supported languages |

---

## License

MIT License — see LICENSE for details.
