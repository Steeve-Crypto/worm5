# RAZA Worm Network Architecture

## High-Level Overview

The system is built as a **multi-agent swarm** running on a **hybrid botnet topology**.

### Layers

1. **Infrastructure Layer**
   - NetworkX Graph (nodes = devices, edges = connections)
   - IoT device profiles (vuln, architecture, type)

2. **Simulation Layer**
   - `RazaWormSimulator` — core engine for infection, propagation, mutation

3. **Agent Layer** (LangGraph-style)
   - Scanner Agent (Mirai-style)
   - Propagation Agent (worm spread)
   - Evasion Agent
   - Honeypot Agent
   - DGA Detector Agent
   - Visualization & Export Agent

4. **Defense / Analysis Layer**
   - Honeypot deployment
   - DGA generation + detection
   - Logging & alerting

5. **Presentation Layer**
   - Interactive CLI console
   - NetworkX visualizations
   - GEXF export for Gephi

## Data Flow

Scanner → Infect vulnerable nodes  
↓  
Propagation → Spread through mesh  
↓  
Evasion → Mutate payloads + generate DGA domains  
↓  
Honeypot → Deploy decoys and capture TTPs  
↓  
DGA Detector → Analyze domains and raise alerts  
↓  
Visualization & Export → Render graph + save artifacts

## Key Design Decisions

- **Hybrid Topology**: Realistic balance between control and resilience
- **Agentic Design**: Easy to extend with real LangGraph + LLMs later
- **Modular**: Each component (simulator, detector, honeypot) can be used independently
- **LegalTech Ready**: Outputs are structured for import into Mercy Legal AI

---

This architecture directly supports your goals of building sophisticated agentic systems while maintaining clean, maintainable code.