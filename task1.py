from rdflib import Graph, Namespace, RDF
from collections import defaultdict

# Є граф, який серіалізовано у форматі ttl (файл з іменем countrues_info.ttl). В графі наведено інформацію по країнам світу.
# Візуальне представлення графу для країни United Kingdom надано у файлі (rdf-grapher.png).
# Написати Python-скрипт, який на базі заданого графу повертає назви країн кожного континенту. Для країн також необхідно вказати назви пов’язаних мов і ранг мов

g = Graph()
g.parse("countrues_info.ttl", format="turtle")
DEMO = Namespace("http://example.com/demo/")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
g.bind("demo", DEMO)
g.bind("skos", SKOS)

continents_data = defaultdict(lambda: defaultdict(list))

countries_continents = {}
for country_subj in g.subjects(predicate=None, object=None):
    country_type = None
    country_name = None
    continent_name = None
    for rdf_type in g.objects(country_subj, RDF.type):
        if "Country" in str(rdf_type):
            country_type = str(rdf_type)
            break
    
    if not country_type:
        continue
    
    for pred, obj in g.predicate_objects(country_subj):
        if "country_name" in str(pred).lower():
            country_name = str(obj)
            break
    
    if not country_name:
        continue
    
    for pred, continent_obj in g.predicate_objects(country_subj):
        if "part_of_continent" in str(pred):
            for cont_pred, cont_name_obj in g.predicate_objects(continent_obj):
                if "continent_name" in str(cont_pred).lower():
                    continent_name = str(cont_name_obj)
                    break
            break
    
    if not continent_name:
        continue
    
    countries_continents[str(country_subj)] = {
        'country_name': country_name,
        'continent_name': continent_name
    }
    
    if country_name not in continents_data[continent_name]:
        continents_data[continent_name][country_name] = []

for lang_link in g.subjects(predicate=None, object=None):
    is_country_lang = False
    for rdf_type in g.objects(lang_link, RDF.type):
        if "Country_Language" in str(rdf_type):
            is_country_lang = True
            break
    
    if not is_country_lang:
        continue
    
    country_obj = None
    for pred, obj in g.predicate_objects(lang_link):
        if "spoken_in" in str(pred):
            country_obj = obj
            break
    
    if not country_obj or str(country_obj) not in countries_continents:
        continue
    
    country_info = countries_continents[str(country_obj)]
    country_name = country_info['country_name']
    continent_name = country_info['continent_name']
    
    rank = None
    for pred, obj in g.predicate_objects(lang_link):
        if "rank" in str(pred):
            rank = str(obj)
            break
    
    language_obj = None
    for pred, obj in g.predicate_objects(lang_link):
        if "language_value" in str(pred):
            language_obj = obj
            break
    
    if not language_obj:
        continue
    
    lang_name = None
    for pred, obj in g.predicate_objects(language_obj):
        if "language_name" in str(pred):
            lang_name = str(obj)
            break
    
    if not lang_name:
        for pred, obj in g.predicate_objects(language_obj):
            if "prefLabel" in str(pred):
                lang_name = str(obj)
                break
    
    if lang_name:
        lang_variant = None
        for pred, obj in g.predicate_objects(lang_link):
            if "language_variant" in str(pred):
                lang_variant = str(obj)
                break
        
        lang_display = lang_name
        if lang_variant:
            lang_display += f" ({lang_variant})"
        
        lang_entry = {
            'name': lang_display,
            'rank': rank if rank else "N/A"
        }

        if lang_entry not in continents_data[continent_name][country_name]:
            continents_data[continent_name][country_name].append(lang_entry)

for continent in sorted(continents_data.keys()):
    for country in sorted(continents_data[continent].keys()):
        print(f"________________________________________")
        print(f"continent: {continent}")
        print(f"country: {country}")
        
        languages = continents_data[continent][country]
        if languages:
            print(f"languages:")
            sorted_langs = sorted(
                languages, 
                key=lambda x: int(x['rank']) if str(x['rank']).isdigit() else 999
            )
            for lang in sorted_langs:
                print(f"- {lang['name']} (rank:{lang['rank']})")
        else:
            print(f"languages: not specified")
