
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load the embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def deduplicate_findings(findings, threshold=0.75):
    """
    Remove semantically similar findings using embeddings.
    Preserve the original finding and combine agent attribution.
    """

    if not findings:
        return []

    unique_findings = []

    texts = [
        f"{item['issue']}. {item['description']}"
        for item in findings
    ]

    embeddings = embedding_model.encode(texts)

    for finding, embedding in zip(findings, embeddings):

        duplicate_index = None

        for index, existing in enumerate(unique_findings):

            existing_embedding = existing["_embedding"]

            similarity = cosine_similarity(
                [embedding],
                [existing_embedding]
            )[0][0]

            same_line = (
                finding.get("line_number")
                == existing.get("line_number")
            )

            if similarity >= threshold and same_line:
                duplicate_index = index
                break

        if duplicate_index is not None:

            existing = unique_findings[duplicate_index]

            # Preserve the agents that identified the issue
            existing_agents = existing["agents"]

            if finding["agent"] not in existing_agents:
                existing_agents.append(finding["agent"])

            # Keep the highest severity
            severity_order = {
                "CRITICAL": 0,
                "HIGH": 1,
                "MEDIUM": 2,
                "LOW": 3
            }

            if severity_order[finding["severity"].upper()] < severity_order[existing["severity"].upper()]:
                existing["severity"] = finding["severity"]

        else:

            new_finding = {
                **finding,
                "agents": [finding["agent"]],
                "_embedding": embedding
            }

            unique_findings.append(new_finding)

    # Remove internal embeddings before returning
    for finding in unique_findings:
        finding.pop("_embedding")

    return unique_findings
def rank_findings(findings):
    """Rank findings based on severity."""

    severity_order = {
        "CRITICAL": 0,
        "HIGH": 1,
        "MEDIUM": 2,
        "LOW": 3
    }

    return sorted(
        findings,
        key=lambda finding: severity_order.get(
            finding["severity"].upper(), 4
        )
    )
