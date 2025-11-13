import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import os, random

# Parameters
n = 120
m = 2
minority_frac = 0.12
flip_k = 5
seed = 42
save_folder = "majority_illusion_sim"
os.makedirs(save_folder, exist_ok=True)
random.seed(seed); np.random.seed(seed)

def generate_graph(n, m, seed):
    return nx.barabasi_albert_graph(n, m, seed=seed)

def label_minority_by_degree(G, minority_frac):
    deg = dict(G.degree())
    num_red = max(1, int(round(minority_frac * G.number_of_nodes())))
    top_nodes = sorted(deg, key=deg.get, reverse=True)[:num_red]
    labels = {v: 'r' if v in top_nodes else 'b' for v in G.nodes()}
    return labels, top_nodes

def compute_illusion_strength(G, labels):
    n = G.number_of_nodes()
    global_r = sum(1 for v in labels if labels[v]=='r')
    global_major = 'r' if global_r > n/2 else 'b'
    fooled = 0
    p_list = []
    for v in G.nodes():
        neigh = list(G.neighbors(v))
        if not neigh:
            p = 0.0
            local_major = global_major
        else:
            red_neigh = sum(1 for u in neigh if labels[u]=='r')
            p = red_neigh/len(neigh)
            local_major = 'r' if p > 0.5 else 'b'
        p_list.append(p)
        if local_major != global_major:
            fooled += 1
    I = fooled / n
    return I, global_major, np.array(p_list)

def flip_top_k(labels, top_nodes, k):
    labels2 = labels.copy()
    for v in top_nodes[:k]:
        labels2[v] = 'b'
    return labels2

# Run
G = generate_graph(n, m, seed)
labels, top_nodes = label_minority_by_degree(G, minority_frac)
I_before, global_major_before, p_before = compute_illusion_strength(G, labels)
labels_after = flip_top_k(labels, top_nodes, flip_k)
I_after, global_major_after, p_after = compute_illusion_strength(G, labels_after)

# Save visuals
pos = nx.spring_layout(G, seed=seed)
plt.figure(figsize=(6,5))
colors = ['red' if labels[v]=='r' else '#5DADE2' for v in G.nodes()]
nx.draw(G, pos, node_color=colors, node_size=140, edge_color='gray', with_labels=False)
plt.title("Before fix")
plt.axis('off')
plt.savefig(os.path.join(save_folder, "before.png"), dpi=200, bbox_inches='tight')
plt.close()

plt.figure(figsize=(6,5))
colors = ['red' if labels_after[v]=='r' else '#5DADE2' for v in G.nodes()]
nx.draw(G, pos, node_color=colors, node_size=140, edge_color='gray', with_labels=False)
plt.title("After flipping top hubs")
plt.axis('off')
plt.savefig(os.path.join(save_folder, "after.png"), dpi=200, bbox_inches='tight')
plt.close()

# Histograms and bar
plt.figure(figsize=(5,3))
plt.hist(p_before, bins=10, edgecolor='black')
plt.title("Local p_i (before)")
plt.savefig(os.path.join(save_folder, "hist_before.png"), dpi=200, bbox_inches='tight')
plt.close()

plt.figure(figsize=(5,3))
plt.hist(p_after, bins=10, edgecolor='black')
plt.title("Local p_i (after)")
plt.savefig(os.path.join(save_folder, "hist_after.png"), dpi=200, bbox_inches='tight')
plt.close()

plt.figure(figsize=(4,3))
plt.bar(['Before','After'], [I_before, I_after], color=['#E74C3C','#5DADE2'])
plt.ylim(0,1)
plt.ylabel('Illusion strength I')
plt.title('Before vs After')
plt.savefig(os.path.join(save_folder, "bar.png"), dpi=200, bbox_inches='tight')
plt.close()

print("Done. I_before:", I_before, "I_after:", I_after)
print("Saved images to:", save_folder)
