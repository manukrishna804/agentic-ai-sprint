from src.ingestion import ingest_text

text = """
Elon Musk founded SpaceX in 2002.
SpaceX developed the Falcon 9 rocket.
Falcon 9 uses reusable rocket technology.
SpaceX is headquartered in Texas.
"""

result = ingest_text(text)

print("\nIngestion completed!")

print("\nEntities:")
for entity in result["entities"]:
    print(entity)

print("\nRelationships:")
for relationship in result["relationships"]:
    print(relationship)