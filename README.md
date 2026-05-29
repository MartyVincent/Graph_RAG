# GraphRAG sur la taxonomie

Projet d'apprentissage : un système de questions-réponses qui s'appuie sur un
graphe de connaissances plutôt que sur une simple recherche par similarité.

Le graphe modélise la classification taxonomique de 25 espèces vivantes, des
sept rangs classiques (règne, embranchement, classe, ordre, famille, genre,
espèce). Une question en langage naturel est traduite en requête sur le graphe,
le sous-graphe pertinent est récupéré, puis transmis à un LLM qui rédige la
réponse.

## Stack

- Neo4j (base de graphes, requêtes Cypher)
- Python
- Docker Compose
