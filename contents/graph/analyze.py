import csv,networkx as nx,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
N=list(csv.DictReader(open('nodes.csv'))); E=list(csv.DictReader(open('edges.csv')))
G=nx.DiGraph()
for n in N: G.add_node(n['id'],**n)
for e in E: G.add_edge(e['source'],e['target'],relation=e['relation'])
U=G.to_undirected()
bc=nx.betweenness_centrality(U); dc=dict(U.degree())
comms=nx.community.greedy_modularity_communities(U)
cross=[n for n in G if G.nodes[n]['type']=='concept' and len({G.nodes[m]['note'] for m in U[n]}|{G.nodes[n]['note']})>=3]
with open('analysis.txt','w') as f:
    f.write(f'nodes {G.number_of_nodes()} edges {G.number_of_edges()}\n')
    f.write('top betweenness: '+', '.join(f"{G.nodes[k]['label']} {v:.2f}" for k,v in sorted(bc.items(),key=lambda x:-x[1])[:6])+'\n')
    f.write('top degree: '+', '.join(f"{G.nodes[k]['label']} {v}" for k,v in sorted(dc.items(),key=lambda x:-x[1])[:6])+'\n')
    for i,c in enumerate(comms): f.write(f'community {i}: '+', '.join(G.nodes[n]['label'] for n in c)+'\n')
    f.write('bridges (neighbors span 3+ sources): '+', '.join(G.nodes[n]['label'] for n in cross)+'\n')
col={'rag-vs-cag':'#4C9BE8','context-engineering-failure-modes':'#F28E2B','benchmarks-vs-reality':'#59A14F','both':'#B07AA1','research':'#E15759','chapter':'#222222','video-done':'#F1CE63','video-pending':'#BAB0AC'}
plt.figure(figsize=(20,14)); pos=nx.spring_layout(U,seed=7,k=0.6)
nx.draw_networkx_edges(G,pos,alpha=.35,arrows=True,arrowsize=10)
nx.draw_networkx_nodes(G,pos,node_color=[col[G.nodes[n]['note']] for n in G],node_size=[300+3000*bc[n] for n in G])
nx.draw_networkx_labels(G,pos,{n:G.nodes[n]['label'] for n in G},font_size=9)
nx.draw_networkx_edge_labels(G,pos,{(u,v):d['relation'] for u,v,d in G.edges(data=True)},font_size=6,alpha=.6)
for k,c in col.items(): plt.scatter([],[],c=c,label=k)
plt.legend(loc='lower left',fontsize=9); plt.title('Concepts, videos and book chapters (node size = betweenness)'); plt.axis('off'); plt.tight_layout(); plt.savefig('graph.png',dpi=130)
