import yitems
import yreport
import networkx as nx
import matplotlib.pyplot as plt

y_report = yreport.fetch_issues()

ITEMS_XML_PATH = '/Users/nnoel/tpc/ecommerce-hybris-stable/bin/custom/tpc/tpccore/resources/tpccore-items.xml'

xml = open(ITEMS_XML_PATH).read()

items = yitems.CreateFromDocument(xml)

itemtypes = items.itemtypes

graph = nx.DiGraph()

for typegroup in itemtypes.typegroup:
    for itemtype in typegroup.itemtype:
        code = itemtype.code
        passed = code not in y_report.types
        graph.add_node(itemtype.code, passed=passed)


for relation in items.relations.relation:
        st = relation.sourceElement.type
        tt = relation.targetElement.type
        el = relation.code

        passed = st not in y_report.types
        graph.add_node(st, passed=passed)

        passed = tt not in y_report.types
        graph.add_node(tt, passed=passed)

        passed = el not in y_report.types
        graph.add_edge(st, tt, label=el, passed=passed)


plt.figure(figsize=(50, 50))
# plt.figure()

# pos = nx.spectral_layout(graph)
pos = nx.spring_layout(graph)
# pos = nx.random_layout(graph)

green_nodes = list()
for n, d in graph.nodes(data=True):
    if d['passed']:
        green_nodes.append(n)


red_nodes = list()
for n, d in graph.nodes(data=True):
    if not d['passed']:
        red_nodes.append(n)

edges = graph.edges(data=True)

green_edges = list()
for s, d, a in edges:
    if a['passed']:
        green_edges.append((s, d))

red_edges = list()
for s, d, a in edges:
    if not a['passed']:
        red_edges.append((s, d))

edge_labels = dict()
for s, d, a in edges:
    edge_labels[(s, d)] = a['label']


nx.draw_networkx_nodes(graph, pos, nodelist=green_nodes, node_color='g')
nx.draw_networkx_nodes(graph, pos, nodelist=red_nodes, node_color='r')
nx.draw_networkx_labels(graph, pos)
nx.draw_networkx_edges(graph, pos, edgelist=green_edges, edge_color='g')
nx.draw_networkx_edges(graph, pos, edgelist=red_edges, edge_color='r')
nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)
plt.savefig("items.png")
