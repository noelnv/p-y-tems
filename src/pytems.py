import yitems
import networkx as nx
import matplotlib.pyplot as plt

ITEMS_XML_PATH = '/Users/nnoel/tpc/ecommerce-hybris-stable/bin/custom/tpc/tpccore/resources/tpccore-items.xml'

xml = open(ITEMS_XML_PATH).read()

items = yitems.CreateFromDocument(xml)

graph = nx.DiGraph()

itemtypes = items.itemtypes

print 'ITEM TYPES'
for itemtype in itemtypes.itemtype:
    print itemtype
    graph.add_node(itemtype.code)

for typegroup in itemtypes.typegroup:
    for itemtype in typegroup.itemtype:
        graph.add_node(itemtype.code)

relations = items.relations
print 'RELATIONS'
for relation in relations.relation:
    graph.add_node(relation.sourceElement.type)
    graph.add_node(relation.targetElement.type)
    graph.add_edge(relation.sourceElement.type, relation.targetElement.type)

plt.figure(figsize=(50, 50))

# pos = nx.spectral_layout(graph)
# pos = nx.spring_layout(graph)
# pos = nx.random_layout(graph)

nx.draw(graph, node_size=60, font_size=8)
plt.savefig("items.png")
