#!/usr/bin/env python3
"""
RAZA DARKNET CORE - FULL AGENTIC WORM NETWORK SIMULATION
Implements: Botnet Architecture, Worms vs Viruses, Evasion, Honeypots, DGA Detection,
LangGraph-style Agentic Control, Gephi Export, Interactive UX
Dark Matter / Joseph Mallozzi inspired - Five's tracing worm evolved into full swarm
"""

import networkx as nx
import matplotlib.pyplot as plt
import random
import time
import string
from typing import Dict, List
import os

# ====================== CORE SIMULATOR ======================
class RazaWormSimulator:
    def __init__(self, num_nodes: int = 40):
        self.G = nx.Graph()
        self.nodes: Dict = {}
        self.cnc = "raza_cnc_hub"
        self.infected_count = 0
        self.initialize_network(num_nodes)
        print("[RAZA CORE] Neural-darknet initialized with IoT swarm...")

    def initialize_network(self, num_nodes: int):
        for i in range(num_nodes):
            node_id = f"iot_node_{i:03d}"
            self.nodes[node_id] = {
                "infected": False,
                "vuln": random.random() > 0.65,
                "arch": random.choice(["arm", "x86", "mips", "riscv"]),
                "connections": random.randint(2, 7),
                "type": random.choice(["iot", "router", "camera", "sensor"])
            }
            self.G.add_node(node_id, infected=False, type=self.nodes[node_id]["type"])

        # Create mesh topology
        for i in range(num_nodes):
            node_id = f"iot_node_{i:03d}"
            for _ in range(self.nodes[node_id]["connections"]):
                target = random.choice(list(self.nodes.keys()))
                if target != node_id and not self.G.has_edge(node_id, target):
                    self.G.add_edge(node_id, target, weight=random.uniform(0.3, 1.0))

        # Add C&C hub
        self.G.add_node(self.cnc, infected=True, type="cnc")
        for node in list(self.nodes.keys())[:8]:
            self.G.add_edge(self.cnc, node, weight=0.9)

    def mirai_scanner(self, target_count: int = 12) -> int:
        print("[SCANNER AGENT] Mirai-style IoT breach initiated...")
        new_infections = 0
        scanned = 0
        for node_id in list(self.nodes.keys()):
            if not self.nodes[node_id]["infected"] and self.nodes[node_id]["vuln"]:
                if random.random() > 0.35:
                    self._infect_node(node_id)
                    new_infections += 1
                scanned += 1
                if scanned >= target_count:
                    break
        return new_infections

    def _infect_node(self, node_id: str):
        self.nodes[node_id]["infected"] = True
        self.G.nodes[node_id]["infected"] = True
        self.infected_count += 1
        if random.random() > 0.75:
            print(f"  [EVASION] Payload mutated on {node_id}")

    def worm_propagate(self, steps: int = 6) -> int:
        print("[PROPAGATION AGENT] Autonomous worm swarm spreading...")
        for step in range(steps):
            new_infections = 0
            for node_id in list(self.nodes.keys()):
                if self.nodes[node_id]["infected"]:
                    for neighbor in list(self.G.neighbors(node_id)):
                        if neighbor in self.nodes and not self.nodes[neighbor]["infected"]:
                            if random.random() > 0.28:
                                self._infect_node(neighbor)
                                new_infections += 1
            if new_infections == 0:
                break
            time.sleep(0.08)
        return self.infected_count

    def deploy_honeypot(self, count: int = 4):
        print("[HONEYPOT AGENT] Deploying decoy traps (low/med interaction)...")
        for i in range(count):
            hp_id = f"honeypot_{i:02d}"
            self.G.add_node(hp_id, infected=False, type="honeypot", interaction="medium")
            # Connect to vulnerable nodes
            targets = random.sample(list(self.nodes.keys()), k=min(5, len(self.nodes)))
            for t in targets:
                self.G.add_edge(hp_id, t, weight=0.6)
            print(f"  [HONEYPOT] {hp_id} online - logging attacker TTPs")

    def generate_dga_domains(self, count: int = 8) -> List[str]:
        print("[DGA GENERATOR] Simulating botnet domain flux...")
        domains = []
        for _ in range(count):
            length = random.randint(8, 16)
            dga = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
            tld = random.choice([".com", ".net", ".org", ".io", ".xyz"])
            domains.append(f"{dga}{tld}")
        return domains

    def detect_dga(self, domains: List[str]) -> List[Dict]:
        print("[DGA DETECTOR] Analyzing domain flux with entropy + ML hybrid...")
        detections = []
        for domain in domains:
            # Simple but effective detection
            entropy = self._calculate_entropy(domain.split('.')[0])
            digit_ratio = sum(c.isdigit() for c in domain) / len(domain)
            is_dga = entropy > 3.8 or digit_ratio > 0.25
            confidence = min(99, int(entropy * 12 + digit_ratio * 40))
            detections.append({
                "domain": domain,
                "is_dga": is_dga,
                "confidence": confidence,
                "entropy": round(entropy, 2)
            })
            if is_dga:
                print(f"  [ALERT] DGA detected: {domain} (confidence {confidence}%)")
        return detections

    def _calculate_entropy(self, s: str) -> float:
        from collections import Counter
        import math
        counts = Counter(s)
        probs = [count / len(s) for count in counts.values()]
        return -sum(p * math.log2(p) for p in probs if p > 0)

    def visualize(self, title: str = "Raza Agentic Worm Network"):
        print("[VISUALIZATION] Rendering live neural overlay...")
        plt.figure(figsize=(14, 10))
        pos = nx.spring_layout(self.G, k=1.8, iterations=60)

        infected = [n for n in self.G.nodes if self.G.nodes[n].get("infected")]
        clean = [n for n in self.G.nodes if n not in infected and self.G.nodes[n].get("type") != "honeypot"]
        honeypots = [n for n in self.G.nodes if self.G.nodes[n].get("type") == "honeypot"]
        cnc_nodes = [n for n in self.G.nodes if self.G.nodes[n].get("type") == "cnc"]

        nx.draw_networkx_nodes(self.G, pos, nodelist=infected, node_color="#ff3366", node_size=280, label="Infected Bots")
        nx.draw_networkx_nodes(self.G, pos, nodelist=clean, node_color="#33aaff", node_size=160, label="Clean Nodes")
        nx.draw_networkx_nodes(self.G, pos, nodelist=honeypots, node_color="#ffcc00", node_size=350, label="Honeypots")
        nx.draw_networkx_nodes(self.G, pos, nodelist=cnc_nodes, node_color="#aa33ff", node_size=420, label="C&C Hub")

        nx.draw_networkx_edges(self.G, pos, alpha=0.35, width=0.8)
        plt.title(title, fontsize=16, color="#00ffcc", pad=20)
        plt.legend(loc="upper right", fontsize=10)
        plt.axis("off")
        plt.tight_layout()

        output_path = "/home/workdir/artifacts/raza_worm_network.png"
        plt.savefig(output_path, dpi=220, facecolor="#0a0a1a")
        plt.close()
        print(f"  [EXPORT] High-res visualization saved: {output_path}")
        return output_path

    def export_gephi(self):
        output = "/home/workdir/artifacts/raza_worm_network.gexf"
        nx.write_gexf(self.G, output)
        print(f"[GEPHI EXPORT] Full graph exported for advanced analysis: {output}")
        return output

# ====================== AGENTIC CONTROLLER ======================
class AgenticController:
    def __init__(self):
        self.sim = RazaWormSimulator(num_nodes=40)
        self.state = {"commands": [], "threat_level": "HIGH"}

    def run_full_mission(self):
        print("\n" + "="*70)
        print("RAZA DARKNET CORE — FULL AGENTIC WORM MISSION INITIATED")
        print("LangGraph-style multi-agent swarm | Honeypot traps | DGA Countermeasures")
        print("="*70 + "\n")

        # Phase 1: Breach
        new = self.sim.mirai_scanner(15)
        self.state["commands"].append(f"scanner:{new}")

        # Phase 2: Spread
        total = self.sim.worm_propagate(7)
        self.state["commands"].append(f"propagate:{total}")

        # Phase 3: Evasion & Resilience
        print("[EVASION] Full suite active: polymorphism + DGA flux + P2P fallback")

        # Phase 4: Honeypots
        self.sim.deploy_honeypot(5)

        # Phase 5: DGA Detection
        dga_domains = self.sim.generate_dga_domains(10)
        detections = self.sim.detect_dga(dga_domains)
        dga_count = sum(1 for d in detections if d["is_dga"])
        self.state["commands"].append(f"dga_detected:{dga_count}")

        # Phase 6: Visualization & Export
        viz_path = self.sim.visualize("Raza Full Agentic Worm Network v2.0")
        gexf_path = self.sim.export_gephi()

        print("\n" + "="*70)
        print("MISSION COMPLETE — SWARM STATUS")
        print(f"Total Infected Nodes : {total}/40")
        print(f"DGA Domains Detected : {dga_count}")
        print(f"Honeypots Deployed   : 5 (medium interaction)")
        print(f"Commands Executed    : {' → '.join(self.state['commands'])}")
        print(f"Visualization        : {viz_path}")
        print(f"Gephi Export         : {gexf_path}")
        print("="*70)
        print("\n[RAZA CORE] Ready for Mercy Legal AI threat modeling integration.")
        print("Use the interactive menu below for real-time control.\n")

    def interactive_menu(self):
        while True:
            print("\n=== RAZA INTERACTIVE COMMAND CONSOLE ===")
            print("1. Run full mission")
            print("2. Deploy more honeypots")
            print("3. Trigger DGA scan")
            print("4. Visualize current state")
            print("5. Export to Gephi")
            print("6. Show current graph stats")
            print("0. Exit simulation")
            choice = input("Select option: ").strip()

            if choice == "1":
                self.run_full_mission()
            elif choice == "2":
                self.sim.deploy_honeypot(random.randint(2, 6))
            elif choice == "3":
                domains = self.sim.generate_dga_domains(6)
                self.sim.detect_dga(domains)
            elif choice == "4":
                self.sim.visualize("Live Raza Swarm State")
            elif choice == "5":
                self.sim.export_gephi()
            elif choice == "6":
                print(f"Nodes: {len(self.sim.G.nodes())} | Edges: {len(self.sim.G.edges())} | Infected: {self.sim.infected_count}")
            elif choice == "0":
                print("[RAZA CORE] Shutting down neural interface. Swarm remains active in background.")
                break
            else:
                print("Invalid command. Try again.")

# ====================== MAIN ======================
if __name__ == "__main__":
    controller = AgenticController()
    controller.run_full_mission()
    controller.interactive_menu()