import csv
from Scripts.config import driver

def inserer_lignee(tx, ligne):

    query = """
    MERGE (regne:Taxon {name: $regne, rank: 'regne'})
    MERGE (embranchement:Taxon {name: $embranchement, rank: 'embranchement'})
    MERGE (classe:Taxon {name: $classe, rank: 'classe'})
    MERGE (ordre:Taxon {name: $ordre, rank: 'ordre'})
    MERGE (famille:Taxon {name: $famille, rank: 'famille'})
    MERGE (genre:Taxon {name: $genre, rank: 'genre'})
    MERGE (espece:Taxon {name: $espece, rank: 'espece'})
    SET espece.nom_commun = $nom_commun
    MERGE (embranchement)-[:FAIT_PARTIE_DE]->(regne)
    MERGE (classe)-[:FAIT_PARTIE_DE]->(embranchement)
    MERGE (ordre)-[:FAIT_PARTIE_DE]->(classe)
    MERGE (famille)-[:FAIT_PARTIE_DE]->(ordre)
    MERGE (genre)-[:FAIT_PARTIE_DE]->(famille)
    MERGE (espece)-[:FAIT_PARTIE_DE]->(genre)
    """

    tx.run(query,
           regne=ligne["regne"],
           embranchement=ligne["embranchement"],
           classe=ligne["classe"],
           ordre=ligne["ordre"],
           famille=ligne["famille"],
           genre=ligne["genre"],
           espece=ligne["espece"],
           nom_commun=ligne["nom_commun"])

with open('data/especes_taxonomie.csv', 'r', encoding='utf-8', newline='') as f:
    lecteur = csv.DictReader(f)
    with driver.session() as session:
        for ligne in lecteur:
            session.execute_write(inserer_lignee, ligne)

driver.close()