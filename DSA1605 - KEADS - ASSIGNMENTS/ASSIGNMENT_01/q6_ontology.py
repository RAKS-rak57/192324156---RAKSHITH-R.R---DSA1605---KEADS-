"""Q6 - University ontology + knowledge graph, queried with SPARQL."""
from rdflib import Graph, Namespace, RDF, RDFS
U = Namespace("http://example.org/uni#")
g = Graph(); g.bind("u", U)

for sub, sup in [("Student","Person"), ("Professor","Person"), ("PGStudent","Student")]:
    g.add((U[sub], RDFS.subClassOf, U[sup]))
for prop, dom, rng in [("enrolledIn","Student","Course"), ("teaches","Professor","Course"),
                       ("offeredBy","Course","Department"), ("worksIn","Professor","Department"),
                       ("advises","Professor","Student")]:
    g.add((U[prop], RDFS.domain, U[dom])); g.add((U[prop], RDFS.range, U[rng]))

FACTS = [("ProfLakshmi","teaches","KnowledgeEngg"), ("ProfLakshmi","worksIn","AIDS"),
         ("ProfImran","teaches","Networks"), ("KnowledgeEngg","offeredBy","AIDS"),
         ("Networks","offeredBy","CSE"), ("Divya","enrolledIn","KnowledgeEngg"),
         ("Harish","enrolledIn","KnowledgeEngg"), ("Harish","enrolledIn","Networks"),
         ("Nisha","enrolledIn","Networks"), ("ProfImran","advises","Sanjay")]
for s, p, o in FACTS:
    g.add((U[s], U[p], U[o]))
g.add((U.Divya, RDF.type, U.PGStudent))

QUERY = """SELECT ?student ?course WHERE {
  u:ProfLakshmi u:teaches ?course .
  ?student u:enrolledIn ?course . } ORDER BY ?student"""
print("Facts asserted:", len(FACTS) + 1)
print("\nSPARQL:\n" + QUERY)
print("\nResult:")
for row in g.query(QUERY, initNs={"u": U}):
    print("  ", row.student.split("#")[1], "-", row.course.split("#")[1])

# RDFS inference: domain, range, then subclass closure
types = set((s, o) for s, o in g.subject_objects(RDF.type))
for p, c in g.subject_objects(RDFS.domain):
    types |= {(s, c) for s, _ in g.subject_objects(p)}
for p, c in g.subject_objects(RDFS.range):
    types |= {(o, c) for _, o in g.subject_objects(p)}
while True:
    more = {(s, sup) for s, c in types for sup in g.objects(c, RDFS.subClassOf)} - types
    if not more: break
    types |= more
n = lambda x: x.split("#")[1]
for who in ("Sanjay", "Divya"):
    print(f"\nInferred types of {who}:", sorted(n(c) for s, c in types if n(s) == who))
