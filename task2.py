from SPARQLWrapper import SPARQLWrapper, JSON

# Використовуючи відкритий SPARQL endpoint http://dbpedia.org/sparql, напишіть SPARQL запит для визначення назви найбільшого за кількістю населення міста України.

ENDPOINT_URL = "http://dbpedia.org/sparql"

QUERY = """
PREFIX dbo: <http://dbpedia.org/ontology/>
PREFIX dbr: <http://dbpedia.org/resource/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?city ?cityLabel ?population
WHERE {
  ?city a dbo:City;
        dbo:country dbr:Ukraine;
        dbo:populationTotal ?population;
        rdfs:label ?cityLabel.
}
ORDER BY DESC(?population)
LIMIT 1
"""

sparql = SPARQLWrapper(ENDPOINT_URL)
sparql.setQuery(QUERY)
sparql.setReturnFormat(JSON)
    
res = sparql.query().convert()
    
for res in res["results"]["bindings"]:
    city_uri = res["city"]["value"]
    city_name = res["cityLabel"]["value"]
    population = res["population"]["value"]
    print(f"The biggest city in Ukraine: {city_name}")
    print(f"Population: {population}")