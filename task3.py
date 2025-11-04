from rdflib import Graph, URIRef, Literal
from SPARQLWrapper import SPARQLWrapper, JSON

# Використовуючи бібліотеки RdfLib, SPARQLWrapper та відкритий endpoint написати Python-скрипт, який буде повертати акторів України та фільми, в яких вони зіграли головну роль.

ENDPOINT_URL = "https://query.wikidata.org/sparql"

QUERY = """
SELECT DISTINCT ?actorLabel ?filmLabel
WHERE {
  ?film wdt:P161 ?actor.        
  ?actor wdt:P27 wd:Q212.
  SERVICE wikibase:label { bd:serviceParam wikibase:language "uk,en". }
}
ORDER BY ?actorLabel
"""

sparql = SPARQLWrapper(ENDPOINT_URL)
sparql.setQuery(QUERY)
sparql.setReturnFormat(JSON)
    
res = sparql.query().convert()

g = Graph()

current_actor = None
actor_count = 0

for result in res["results"]["bindings"]:
    actor_name = result["actorLabel"]["value"]
    film_name = result["filmLabel"]["value"]
    g.add((Literal(actor_name), URIRef("http://example.org/acted_in"), Literal(film_name)))
    if current_actor != actor_name:
        current_actor = actor_name
        actor_count += 1
        print("_________________________________________")
        print(f"Actor: {actor_name}")
        print("Films:")
    print(f"- {film_name}")