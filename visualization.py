import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import os

def generate_network_graph(G, suspicious, degree_centrality, output_path="static/fraud_network.png"):
    """Generates and saves the fraud network visualization."""
    plt.figure(figsize=(10, 8))
    pos = nx.random_layout(G, seed=42) 
    node_size = [3000 * degree_centrality[node] for node in G.nodes()]
    
    node_colors = ['red' if node in suspicious['Account'].values else 'skyblue' for node in G.nodes()]

    nx.draw(G, pos, node_color=node_colors, node_size=node_size, with_labels=True, 
            font_size=8, font_weight='bold', edge_color='gray', arrows=True)

    plt.legend(handles=[mpatches.Patch(color='red', label='Suspicious'), 
                        mpatches.Patch(color='skyblue', label='Normal')])
    plt.title("🚨 Fraud Detection Transaction Network")
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
