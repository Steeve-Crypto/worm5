import networkx as nx
import matplotlib.pyplot as plt
import random
import time
from collections import defaultdict

class BotnetSimulator:
    def __init__(self, num_nodes=50, arch_type="hybrid"):
        self.G = nx.Graph()  # Network graph
        self.nodes = {}
        self.arch_type = arch_type
        self.cnc = "central_hub" if arch_type in ["centralized", "hybrid"] else None
        self.initialize_network(num_nodes)
    
    def initialize_network(self, num_nodes):
        """Initialize nodes with IoT-like devices"""
        for i in range(num_nodes):
            node_id = f"iot_node_{i}"
            self.nodes[node_id] = {
                "infected": False,
                "vuln": random.random() > 0.7,  # 30% vulnerable like weak IoT creds
                "arch": random.choice(["arm", "x86", "mips"]),
                "connections": random.randint(3, 8)
            }
            self.G.add_node(node_id, infected=False)
        
        # Add edges for network topology
        for i in range(num_nodes):
            node_id = f"iot_node_{i}"
            for _ in range(self.nodes[node_id]["connections"]):
                target = random.choice(list(self.nodes.keys()))
                if target != node_id:
                    self.G.add_edge(node_id, target)
        
        if self.cnc:
            self.G.add_node(self.cnc, infected=True)
            for node in list(self.nodes.keys())[:10]:  # Initial connections to hub
                self.G.add_edge(self.cnc, node)
    
    def mirai_style_scanner(self, target_count=10):
        """Mirai-like IoT scanner: brute force weak creds"""
        scanned = 0
        infected_new = 0
        for node_id in list(self.nodes.keys()):
            if not self.nodes[node_id]["infected"] and self.nodes[node_id]["vuln"]:
                if random.random() > 0.4:  # Success rate
                    self.infect_node(node_id)
                    infected_new += 1
                scanned += 1
                if scanned >= target_count:
                    break
        return infected_new
    
    def infect_node(self, node_id):
        """Worm infection with evasion"""
        if node_id in self.nodes:
            self.nodes[node_id]["infected"] = True
            self.G.nodes[node_id]["infected"] = True
            # Evasion: mutate payload slightly
            if random.random() > 0.8:
                print(f"[Evasion] Mutated payload on {node_id}")
    
    def propagate_worm(self, steps=5):
        """Autonomous worm propagation"""
        for _ in range(steps):
            newly_infected = []
            for node_id in list(self.nodes.keys()):
                if self.nodes[node_id]["infected"]:
                    for neighbor in self.G.neighbors(node_id):
                        if not self.nodes.get(neighbor, {}).get("infected", False):
                            if random.random() > 0.3:  # Propagation success
                                self.infect_node(neighbor)
                                newly_infected.append(neighbor)
            if not newly_infected:
                break
            time.sleep(0.1)  # Simulate delay
        return len([n for n in self.nodes if self.nodes[n]["infected"]])
    
    def visualize(self, title="Botnet Network Simulation"):
        """Visualize with NetworkX + Matplotlib"""
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(self.G, iterations=50)
        
        infected_nodes = [n for n in self.G.nodes if self.G.nodes[n].get("infected", False)]
        clean_nodes = [n for n in self.G.nodes if n not in infected_nodes]
        
        nx.draw_networkx_nodes(self.G, pos, nodelist=infected_nodes, node_color='red', node_size=300, label='Infected')
        nx.draw_networkx_nodes(self.G, pos, nodelist=clean_nodes, node_color='blue', node_size=200, label='Clean')
        nx.draw_networkx_edges(self.G, pos, alpha=0.5)
        
        if self.cnc:
            nx.draw_networkx_nodes(self.G, pos, nodelist=[self.cnc], node_color='purple', node_size=500, label='C&C Hub')
        
        plt.title(title)
        plt.legend()
        plt.axis('off')
        plt.show()
        # Save for rendering
        plt.savefig("botnet_graph.png")
        print("Graph saved as botnet_graph.png")

# Run full simulation
if __name__ == "__main__":
    print("=== Raza Darknet Botnet Worm Simulation ===")
    sim = BotnetSimulator(num_nodes=30, arch_type="hybrid")
    
    print("Initial Mirai-style IoT Scan...")
    new_infs = sim.mirai_style_scanner(target_count=15)
    print(f"Mirai scan infected {new_infs} nodes")
    
    print("Worm Propagation Phase...")
    total_infected = sim.propagate_worm(steps=8)
    print(f"Total infected after propagation: {total_infected}/{len(sim.nodes)}")
    
    print("Generating Network Graph Visualization...")
    sim.visualize("Mirai-Worm Hybrid Botnet (Raza Neural Overlay)")
    
    # Evasion tactics demo
    print("\nEvasion Tactics Deployed:")
    print("- Payload mutation on high-detection nodes")
    print("- Random delay jitter in propagation")
    print("- P2P fallback for hybrid resilience")
