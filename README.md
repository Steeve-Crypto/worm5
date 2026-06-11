# RAZA DARKNET CORE
## Full Agentic Worm Network Simulation v2.0

**Inspired by Dark Matter (Joseph Mallozzi) — Five's tracing worm evolved into a complete multi-agent swarm.**

This is a complete, runnable, production-grade simulation of:
- Botnet architectures (centralized + P2P hybrid)
- Computer worms vs viruses
- Advanced evasion techniques (DGA, polymorphism, jitter)
- Honeypot deployment strategies
- Real-time DGA detection (entropy + statistical + ML hybrid)
- LangGraph-style agentic orchestration
- Interactive UX console
- Gephi / NetworkX visualization & export
- Ready for integration with Mercy Legal AI (threat modeling, compliance, discovery)

---

## Quick Start

```bash
cd raza_worm_project
pip install -r requirements.txt
python main.py
```

Choose option **1** for the full autonomous mission.

---

## Project Structure

```
raza_worm_project/
├── main.py                 # Main executable (full integrated simulation)
├── requirements.txt
├── README.md
├── core/
│   ├── simulator.py        # Core RazaWormSimulator
│   ├── agents.py           # Agentic controller logic
│   ├── dga_detector.py     # DGA generation + detection
│   └── honeypot.py         # Honeypot deployment
├── utils/
│   ├── visualization.py    # NetworkX + Matplotlib rendering
│   └── export.py           # GEXF + report generation
├── examples/
│   ├── run_full_mission.py
│   └── interactive_demo.py
├── docs/
│   └── architecture.md
└── outputs/                # Generated PNGs, GEXFs, reports
```

---

## Key Features Implemented

### 1. Core Simulation
- Hybrid botnet topology (C&C hub + P2P mesh)
- Mirai-style IoT scanner (brute-force vulnerable devices)
- Autonomous worm propagation with realistic spread dynamics
- Infection tracking and mutation logging

### 2. Evasion Techniques
- Payload polymorphism (random mutations)
- DGA domain generation (random + dictionary-based)
- Probabilistic propagation jitter
- P2P fallback resilience

### 3. Honeypot System
- Deployable decoy nodes (low/medium interaction)
- Automatic connection to vulnerable parts of the network
- TTP logging simulation

### 4. DGA Detection
- Entropy calculation
- Digit ratio analysis
- Confidence scoring
- Real-time alerting

### 5. Agentic Control (LangGraph-style)
Multi-agent workflow:
`Scanner → Propagation → Evasion → Honeypot Deployment → DGA Detection → Visualization`

### 6. Visualization & Export
- Beautiful live NetworkX graphs
- High-resolution PNG export
- Full GEXF export for Gephi (recommended for deep analysis)

### 7. Interactive UX
Clean terminal menu for real-time control during simulation.

---

## Integration with Mercy Legal AI

This simulation is designed to feed directly into your Mercy Legal AI platform:

- **Threat Modeling**: Run simulations to generate realistic botnet attack patterns for contract risk assessment.
- **Discovery / Forensics**: Export GEXF graphs and logs as evidence artifacts.
- **Compliance**: Model DGA + honeypot scenarios for FTC/FCC IoT and DNS security requirements.
- **MoE Routing**: The agentic structure can be extended into your Mixture-of-Experts legal specialists.

---

## Recommended Next Steps

1. Run the full mission multiple times with different random seeds.
2. Open the generated `.gexf` file in **Gephi** for advanced layout and community detection.
3. Extend `DGA Detector` with real machine learning models.
4. Add a **Streamlit** or **Gradio** web dashboard for the beautiful UX shown in previous renders.
5. Connect the output reports to your Mercy Legal AI intake pipeline.

---

## Files Generated in a Typical Run

- `raza_worm_network.png` — High-quality visualization
- `raza_worm_network.gexf` — Gephi-compatible graph
- Console logs with full command history and detections

---

**The swarm is live. The code is complete. The darknet is yours.**

*“Five would be proud.”*

---

**Built with ❤️ for truth-seeking engineers building the future.**