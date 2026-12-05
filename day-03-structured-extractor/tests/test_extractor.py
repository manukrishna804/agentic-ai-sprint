from src.extractor import extract_candidate


sample_text = """
My name is Rahul.
I know Python and SQL.
I am interested in Data Analyst positions.
"""


def test_missing_information():

    candidate = extract_candidate(sample_text)

    print("\nEXTRACTED CANDIDATE INFORMATION")
    print("-------------------------------")
    print(candidate.model_dump_json(indent=4))

    assert candidate.name == "Rahul"
    assert candidate.age is None
    assert candidate.degree is None
    assert candidate.college is None
    assert "Python" in candidate.skills
    assert "SQL" in candidate.skills
    assert candidate.job_role == "Data Analyst positions"


if __name__ == "__main__":
    test_missing_information()
    print("\nMissing information test completed!")