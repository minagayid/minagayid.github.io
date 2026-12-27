# Mina Gayid portfolio

[Portfolio](https://minagayid.github.io/) · [Projects](https://minagayid.github.io/projects/) · [Benchmarks](https://minagayid.github.io/benchmarks/) · [Research](https://minagayid.github.io/research/)

GitHub Pages portfolio for Mina Gayid: reliable agentic AI, healthcare context and remote opportunities. Static pages provide projects, benchmarks, research, engineering notes, about and contact.

Benchmark JSON/HTML comes from Agent Eval Lab. Scores are synthetic scripted controls. ELLM rejection, weak-label imaging limits and pending evidence gates remain explicit. The home page uses local FAQ responses. It does not send visitor questions or conversation history to a remote assistant.

![Mina Gayid portfolio homepage with links to projects, benchmarks and research](docs/previews/overview.jpg)

*[Visit the portfolio](https://minagayid.github.io/) or [open the project gallery](https://minagayid.github.io/projects/) to browse the interfaces and reports.*

## Review a project and its evidence

```mermaid
flowchart LR
    A["Portfolio"] --> B["Projects"] --> C["Repository guides"]
    B --> D["Benchmark reports"]
    style A fill:#16324f,stroke:#16324f,color:#fff
    style C fill:#d1fae5,stroke:#0f766e,color:#134e4a
```

Open [Projects](https://minagayid.github.io/projects/) to choose a prototype. For the evaluation work, start with [Benchmarks](https://minagayid.github.io/benchmarks/) and compare the two scripted controls with the [source fixtures](https://github.com/minagayid/agent-eval-lab).

## Local review

Run `python -m http.server 8000 --bind 127.0.0.1` from the repository root and open http://127.0.0.1:8000/. Check the primary links at 320, 390, 768 and 1280 pixels. Use Tab to verify visible keyboard focus. The navigation wraps on small screens. When changing it, update all eight pages including the evaluation note and publications index.
