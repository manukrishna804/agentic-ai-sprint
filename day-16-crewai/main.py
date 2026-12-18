from crew.career_crew import crew


# ==========================================
# MULTILINE INPUT FUNCTION
# ==========================================

def read_multiline(prompt):

    print("\n" + prompt)
    print("Enter END on a new line when finished.\n")

    lines = []

    while True:

        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("\n==========================================")
    print("       AI JOB DESCRIPTION ANALYZER")
    print("==========================================")

    job_description = read_multiline(
        "STEP 1: ENTER JOB DESCRIPTION"
    )

    candidate_profile = read_multiline(
        "STEP 2: ENTER CANDIDATE PROFILE"
    )

    if not job_description:
        raise ValueError("Job description cannot be empty!")

    if not candidate_profile:
        raise ValueError("Candidate profile cannot be empty!")

    print("\nStarting Crew execution...\n")

    result = crew.kickoff(

        inputs={
            "job_description": job_description,
            "candidate_profile": candidate_profile
        }

    )

    print("\n========== FINAL CAREER REPORT ==========\n")

    print(result.raw)

    print("\n========== EXECUTION COMPLETED ==========")