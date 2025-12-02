from rdflib import Graph, RDF, RDFS, URIRef
import textwrap
import os

ONTOLOGY_PATH = "smartenergy.owl"


def load_graph(path: str) -> Graph:
    """
    Load an OWL ontology from the given path into an RDF graph.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Ontology file not found: {path}")
    g = Graph()
    g.parse(path)
    print(f"Ontology loaded. Number of triples in graph: {len(g)}")
    return g


def shorten(term, graph: Graph) -> str:
    """
    Convert a URIRef to a prefixed form using the graph's namespace manager.
    Literals are returned as plain strings.
    """
    if isinstance(term, URIRef):
        try:
            return graph.namespace_manager.normalizeUri(term)
        except Exception:
            return str(term)
    return str(term)


def get_first_label(graph: Graph, term) -> str | None:
    """
    Return the first rdfs:label for a given resource, or None if not present.
    """
    for lbl in graph.objects(term, RDFS.label):
        return str(lbl)
    return None


def search_by_keyword(graph: Graph, keyword: str) -> None:
    """
    Search resources where the given keyword occurs in:
    - the resource URI,
    - any rdfs:label,
    - any rdfs:comment.

    For each matching resource print its label(s), rdf:type(s),
    optional comments and a limited set of outgoing relations.
    """
    kw = keyword.lower()
    results = []
    seen = set()

    for entity in graph.subjects():
        if entity in seen:
            continue
        seen.add(entity)

        texts = [str(entity)]
        labels = list(graph.objects(entity, RDFS.label))
        comments = list(graph.objects(entity, RDFS.comment))

        texts.extend(str(l) for l in labels)
        texts.extend(str(c) for c in comments)

        combined = " ".join(texts).lower()
        if kw not in combined:
            continue

        types = list(graph.objects(entity, RDF.type))
        results.append((entity, labels, types, comments))

    if not results:
        print("No resources found for the given keyword.\n")
        return

    print(f"\nFound {len(results)} resource(s):\n")

    for i, (entity, labels, types, comments) in enumerate(results, start=1):
        print(f"{i}) {shorten(entity, graph)}")

        # Labels
        if labels:
            if len(labels) == 1:
                print(f"   label: {labels[0]}")
            else:
                print("   labels:")
                for lbl in labels:
                    print("      " + str(lbl))
        else:
            print("   label: (not specified)")

        # Types
        if types:
            print("   rdf:type:")
            for t in types:
                t_label = get_first_label(graph, t)
                if t_label:
                    print(f"      {shorten(t, graph)} ({t_label})")
                else:
                    print(f"      {shorten(t, graph)}")
        else:
            print("   rdf:type: (not specified)")

        # Comments
        if comments:
            print("   rdfs:comment:")
            for c in comments:
                wrapped = textwrap.fill(str(c), width=80)
                print(textwrap.indent(wrapped, "      "))

        # Context properties
        context_triples = []
        for p, o in graph.predicate_objects(entity):
            if p in (RDF.type, RDFS.label, RDFS.comment):
                continue
            context_triples.append((p, o))

        if context_triples:
            print("   Context properties (relations):")
            for p, o in context_triples[:10]:
                p_str = shorten(p, graph)
                o_str = shorten(o, graph)
                wrapped = textwrap.fill(str(o_str), width=80)
                print(f"      {p_str} ->")
                print(textwrap.indent(wrapped, "         "))

        print()


def main() -> None:
    """
    Run an interactive keyword-based search over the OWL ontology.
    """
    graph = load_graph(ONTOLOGY_PATH)

    print("\nKeyword search in OWL ontology.")
    print("Enter a keyword or phrase (or 'exit' to quit).")

    while True:
        try:
            user_input = input("Search> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("Exiting.")
            break

        search_by_keyword(graph, user_input)


if __name__ == "__main__":
    main()
