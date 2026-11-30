import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from networkx.algorithms.community import greedy_modularity_communities

st.title("Lab 6.1 – Network Visualization and Analysis")
st.caption("Corbin Hovasse · Friendship Network in a College Class")

# Data
G = nx.Graph()
G.add_edges_from([
    ("Alice", "Bob"), ("Alice", "Charlie"), ("Bob", "Charlie"),
    ("Charlie", "Diana"), ("Diana", "Eve"), ("Bob", "Diana"),
    ("Frank", "Eve"), ("Eve", "Ian"), ("Diana", "Ian"),
    ("Ian", "Grace"), ("Grace", "Hannah"), ("Hannah", "Jack"),
    ("Grace", "Jack"), ("Charlie", "Frank"), ("Alice", "Eve"),
    ("Bob", "Jack"),
])
pos = nx.spring_layout(G, seed=47)  # Force-directed layout

# 1. Visualize the Network
st.header("1. Network Visualization")
fig, ax = plt.subplots(figsize=(9, 7))
nx.draw(G, pos, ax=ax, with_labels=True, node_size=2000, node_color='lightblue',
        edge_color='gray', font_size=10, font_weight='bold')
ax.set_title("Friendship Network in a College Class")
st.pyplot(fig)
st.markdown(
    "**Findings:** The network has 10 students and 16 friendships, and everyone is connected. "
    "Grace, Hannah and Jack form a small group at the edge. They connect to the rest of the "
    "class through only two friendships: Ian–Grace and Bob–Jack."
)

# 2. Degree Analysis
st.header("2. Degree Analysis")
degree_centrality = nx.degree_centrality(G)
st.dataframe(pd.DataFrame({
    "Friends (Degree)": dict(G.degree()),
    "Degree Centrality": degree_centrality,
}).sort_values("Friends (Degree)", ascending=False).round(3))
max_deg = max(dict(G.degree()).values())
most_connected = [n for n in G if G.degree(n) == max_deg]
st.markdown(
    f"**Findings:** There is a four-way tie for most connected: **{', '.join(most_connected)}** "
    f"each have {max_deg} friends. Frank and Hannah are the least connected, with 2 friends each. "
    "Since degree alone can't name one person, centrality helps break the tie."
)

# 3. Centrality Measures
st.header("3. Centrality Measures")
betweenness_centrality = nx.betweenness_centrality(G)
closeness_centrality = nx.closeness_centrality(G)
st.dataframe(pd.DataFrame({
    "Betweenness": betweenness_centrality,
    "Closeness": closeness_centrality,
}).sort_values("Betweenness", ascending=False).round(3))
st.markdown(
    "**Findings:** **Bob** has the highest betweenness (0.250), which makes him the network's "
    "main bridge. His friendship with Jack is one of only two links into the Grace/Hannah/Jack "
    "group. Ian (0.176) and Jack (0.167) are the next strongest bridges. Hannah's betweenness is 0, "
    "so no shortest path depends on her. **Bob** also has the highest closeness (0.643), "
    "because he can reach every classmate in 2 steps or fewer. Hannah has the lowest (0.409)."
)

# 4. Community Detection
st.header("4. Community Detection")
communities = greedy_modularity_communities(G)
for i, community in enumerate(communities, 1):
    st.write(f"**Community {i}:** {', '.join(sorted(community))}")

palette = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]
node_to_comm = {}
for c_index, comm in enumerate(communities):
    for node in comm:
        node_to_comm[node] = c_index
community_colors = [palette[node_to_comm[n]] for n in G.nodes()]

fig, ax = plt.subplots(figsize=(9, 7))
nx.draw(G, pos, ax=ax, with_labels=True, node_size=2000, node_color=community_colors,
        edge_color="gray", font_size=10, font_weight="bold")
ax.set_title("Friendship Network Colored by Community")
st.pyplot(fig)
st.markdown(
    "**Findings:** Greedy modularity finds three friendship groups. The first is "
    "**Alice, Bob, Charlie, Frank** (blue), built around the Alice–Bob–Charlie triangle. "
    "The second is **Diana, Eve, Ian** (orange) in the middle of the network. "
    "The third is **Grace, Hannah, Jack** (green), a tight triangle on the edge. "
    "Several friendships cross between groups, such as Alice–Eve and Bob–Diana, "
    "so the groups overlap rather than being isolated."
)

# 5. Influence
st.header("5. Most Influential Person")
# Closeness = how quickly a person can reach everyone, so it measures how fast they spread information
most_influential = max(closeness_centrality, key=closeness_centrality.get)
colors = ['red' if node == most_influential else 'lightblue' for node in G.nodes()]
fig, ax = plt.subplots(figsize=(9, 7))
nx.draw(G, pos, ax=ax, with_labels=True, node_size=2000, node_color=colors,
        edge_color='gray', font_size=10, font_weight='bold')
ax.set_title(f"Most Influential Person: {most_influential} (red)")
st.pyplot(fig)
st.markdown(
    f"**Findings:** **{most_influential}** is the most influential person for spreading "
    "information. He has the highest closeness, so a message starting with him reaches the "
    "whole class in the fewest steps. He also has the highest betweenness and ties for the most "
    "friends. His link to Jack makes him one of only two connections into the "
    "Grace/Hannah/Jack group."
)
