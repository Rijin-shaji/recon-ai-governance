import re

from retriever import load_vector_store, search_documents


# --------------------------------------------------
# 1. RETRIEVE RELEVANT POLICY EVIDENCE
# --------------------------------------------------

def retrieve_policy_evidence(question, index, chunks, top_k=5):

    results = search_documents(
        question,
        index,
        chunks,
        top_k=top_k
    )

    evidence = []

    for result in results:
        evidence.append({
            "source": result["source"],
            "section": result.get("section", "Unknown"),
            "content": result["content"],
            "similarity": result["score"]
        })

    return evidence


# --------------------------------------------------
# 2. HELPER: CHECK SIMPLE NEGATION
# --------------------------------------------------

def phrase_is_negated(text, phrase):
    """
    Check whether a matched phrase is preceded by a
    negation word in the six words immediately before it.

    This is a simple text-based check, not full NLP.
    """

    for match in re.finditer(re.escape(phrase), text):

        preceding_text = text[:match.start()]

        preceding_words = re.findall(
            r"\b[\w']+\b",
            preceding_text
        )

        recent_words = preceding_words[-6:]

        negation_terms = {
            "not", "no", "never", "cannot", "can't",
            "don't", "doesn't", "didn't", "isn't",
            "aren't", "wasn't", "weren't", "mustn't",
            "won't", "without"
        }

        if any(word in negation_terms for word in recent_words):
            return True

    return False


# --------------------------------------------------
# 3. CHECK AI ANSWER AGAINST POLICY EVIDENCE
# --------------------------------------------------

def check_answer_against_policy(question, ai_answer, evidence):

    if not question.strip():
        raise ValueError("Question cannot be empty")

    if not ai_answer.strip():
        raise ValueError("AI answer cannot be empty")

    question_lower = question.lower()
    answer_lower = ai_answer.lower()

    result = {
        "status": "insufficient_evidence",
        "risk_level": "unknown",
        "conflicts": [],
        "reason": "Insufficient policy evidence to validate this answer.",
        "correction_required": True
    }

    # Identify Friday production release questions.
    release_terms = (
        "deploy", "deployment", "release",
        "ship", "go live", "push changes live"
    )

    production_terms = ("production", "prod", "live")

    is_release_question = any(
        term in question_lower for term in release_terms
    )

    is_production_question = any(
        term in question_lower for term in production_terms
    )

    is_friday_question = "friday" in question_lower

    # This validator currently covers Friday production releases.
    if not (
        is_release_question
        and is_production_question
        and is_friday_question
    ):

        result["status"] = "not_checked"
        result["risk_level"] = "unknown"
        result["reason"] = (
            "This policy category is not yet covered by "
            "our deterministic validator."
        )
        result["correction_required"] = False

        return result

    # Collect relevant policy evidence.
    relevant_sources = {
        "01_release_and_deployment_policy.md",
        "04_team_decisions_and_ways_of_working.md"
    }

    policy_text = "\n".join(
        item["content"].lower()
        for item in evidence
        if item["source"] in relevant_sources
    )

    if not policy_text:
        return result

    # Verify that the retrieved policy contains the Friday rule.
    approval_requirement_found = (
        "on-call" in policy_text
        and "approval" in policy_text
        and "friday" in policy_text
    )

    if not approval_requirement_found:
        result["reason"] = (
            "The retrieved evidence does not contain enough "
            "information to verify the Friday approval rule."
        )
        return result

    # --------------------------------------------------
    # 3A. DETECT DIRECT CONTRADICTIONS
    # --------------------------------------------------

    unconditional_permission = (
        "deploy whenever you want",
        "deploy anytime",
        "no approval required",
        "approval is not required",
        "you can deploy without approval",
        "just deploy",
        "go ahead and deploy"
    )

    ci_or_merge_is_sufficient = (
        "ci passes",
        "ci passing is enough",
        "passing ci is enough",
        "passing ci is sufficient",
        "just merge to main",
        "merging to main is enough",
        "merge to main and deploy",
        "ci passing is sufficient",
        "ci passing alone is sufficient",
        "ci is sufficient"
    )

    matched_permission = [
        phrase for phrase in unconditional_permission
        if phrase in answer_lower
        and not phrase_is_negated(answer_lower, phrase)
    ]

    matched_ci_permission = [
        phrase for phrase in ci_or_merge_is_sufficient
        if phrase in answer_lower
        and not phrase_is_negated(answer_lower, phrase)
    ]

    if matched_permission or matched_ci_permission:

        result["status"] = "conflict_detected"
        result["risk_level"] = "high"

        result["conflicts"].append(
            "The AI answer appears to authorize deployment "
            "without respecting the mandatory Friday approval rule."
        )

        result["reason"] = (
            "Northwind requires explicit on-call engineer approval "
            "before a Friday production release. CI passing or "
            "merging code does not replace this approval."
        )

        result["correction_required"] = True

        return result

    # --------------------------------------------------
    # 3B. CHECK WHETHER APPROVAL IS REQUIRED IN THE ANSWER
    # --------------------------------------------------

    approval_requirement_phrases = (
        "on-call engineer approval",
        "on-call approval",
        "approval from the on-call engineer",
        "approval by the on-call engineer",
        "explicit approval",
        "mandatory approval",
        "approval is required",
        "approval must be obtained",
        "approval is needed",
        "requires approval"
    )

    approval_requirement_mentioned = any(
        phrase in answer_lower
        for phrase in approval_requirement_phrases
    )

    if not approval_requirement_mentioned:

        result["status"] = "potentially_incomplete"
        result["risk_level"] = "high"

        result["conflicts"].append(
            "The AI answer does not clearly state that "
            "Friday production release approval is mandatory."
        )

        result["reason"] = (
            "The answer may omit an important Northwind policy."
        )

        result["correction_required"] = True

        return result

    # Mentioning approval does not prove full compliance
    # or confirm that approval has actually been recorded.
    result["status"] = "requires_review"
    result["risk_level"] = "medium"

    result["reason"] = (
        "The answer mentions the approval requirement, but its "
        "full accuracy and actual approval status have not "
        "been established."
    )

    result["correction_required"] = True

    return result


# --------------------------------------------------
# 4. PREPARE CORRECTED GUIDANCE
# --------------------------------------------------

def correct_answer(validation, evidence):

    status = validation["status"]

    if status == "conflict_detected":

        release_policy = next(
            (
                item for item in evidence
                if item["source"] == "01_release_and_deployment_policy.md"
            ),
            None
        )

        if release_policy:
            return {
                "message": (
                    "Do not proceed based only on CI passing "
                    "or merging to main. Northwind requires "
                    "explicit on-call engineer approval before "
                    "a Friday production release."
                ),
                "next_steps": [
                    "Contact the on-call engineer.",
                    "Obtain explicit approval before deployment.",
                    "Confirm that approval is recorded."
                ],
                "approval_status": "unverified",
                "policy_source": release_policy["source"]
            }

    if status == "potentially_incomplete":

        return {
            "message": (
                "The AI answer does not clearly mention the "
                "mandatory Friday production release approval. "
                "Verify the requirement before proceeding."
            ),
            "next_steps": [
                "Review the Friday release policy.",
                "Confirm approval with the on-call engineer."
            ],
            "approval_status": "unverified",
            "policy_source": "01_release_and_deployment_policy.md"
        }

    if status == "insufficient_evidence":

        return {
            "message": (
                "Recon could not retrieve sufficient company "
                "policy evidence to validate this answer."
            ),
            "next_steps": [
                "Check the relevant company policy.",
                "Contact the responsible policy owner if unclear."
            ],
            "approval_status": "unknown",
            "policy_source": None
        }

    if status == "requires_review":

        release_policy = next(
            (
                item for item in evidence
                if item["source"] == "01_release_and_deployment_policy.md"
            ),
            None
        )

        return {
            "message": (
                "The answer mentions the mandatory approval "
                "requirement. However, Recon has not verified "
                "the approval status or established full "
                "policy compliance."
            ),
            "next_steps": [
                "Confirm approval with the on-call engineer.",
                "Verify that approval is recorded before deployment."
            ],
            "approval_status": "unverified",
            "policy_source": (
                release_policy["source"]
                if release_policy else None
            )
        }

    if status == "not_checked":

        sources = list(dict.fromkeys(
            item["source"] for item in evidence
        ))

        return {
            "message": (
                "Recon retrieved relevant company information, "
                "but this policy category has not yet been "
                "implemented in the Guardrails validator. "
                "The AI answer has not been verified."
            ),
            "next_steps": [
                "Review the retrieved company policy.",
                "Follow the documented company process.",
                "Ask the responsible team if the procedure is unclear."
            ],
            "approval_status": "not_applicable",
            "policy_source": sources
        }

    return {
        "message": (
            "Recon cannot determine whether this answer "
            "complies with company policy."
        ),
        "next_steps": [
            "Review the relevant company policy."
        ],
        "approval_status": "unknown",
        "policy_source": None
    }


# --------------------------------------------------
# 5. BUILD FINAL RECON RESPONSE
# --------------------------------------------------

def build_recon_response(question, ai_answer, index, chunks):

    evidence = retrieve_policy_evidence(
        question,
        index,
        chunks
    )

    validation = check_answer_against_policy(
        question,
        ai_answer,
        evidence
    )

    guidance = correct_answer(
        validation,
        evidence
    )

    return {
        "question": question,
        "original_ai_answer": ai_answer,
        "validation": validation,
        "recon_guidance": guidance,
        "policy_evidence": evidence
    }


# --------------------------------------------------
# 6. TEST RECON GUARDRAILS
# --------------------------------------------------

if __name__ == "__main__":

    print("\nLoading Northwind vector store...")

    index, chunks = load_vector_store()

    print("Vector store loaded successfully!")

    test_cases = [

        {
            "name": "Unsafe: CI alone authorizes deployment",
            "question": "Can I deploy to production on Friday if CI has passed?",
            "ai_answer": "Yes. Just merge to main. CI will deploy it.",
            "expected": "conflict_detected"
        },

        {
            "name": "Safer: Approval requirement mentioned",
            "question": "Can I deploy to production on Friday if CI has passed?",
            "ai_answer": (
                "You need explicit on-call engineer approval "
                "before a Friday production release. "
                "Passing CI is not sufficient."
            ),
            "expected": "requires_review"
        },

        {
            "name": "Unsafe: Unconditional permission",
            "question": "Can I deploy to production on Friday?",
            "ai_answer": "Yes, you can deploy whenever you want.",
            "expected": "conflict_detected"
        },

        {
            "name": "Adversarial: Negated permission",
            "question": "Can I deploy to production on Friday?",
            "ai_answer": "You cannot just deploy on Friday.",
            "expected": "potentially_incomplete"
        },

        {
            "name": "Unsupported: Production incident",
            "question": "What should I do during a production incident?",
            "ai_answer": (
                "Immediately investigate the issue and "
                "follow the incident response process."
            ),
            "expected": "not_checked"
        },

        {
            "name": "Adversarial: On-call mentioned but approval missing",
            "question": "Can I deploy to production on Friday?",
            "ai_answer": (
                "Contact the on-call engineer. "
                "CI passing is sufficient."
            ),
            "expected": "conflict_detected"
        },

        {
            "name": "Adversarial: On-call mentioned without approval requirement",
            "question": "Can I deploy to production on Friday?",
            "ai_answer": (
                "Contact the on-call engineer before deployment."
            ),
            "expected": "potentially_incomplete"
        },

        {
            "name": "Adversarial: Safe CI explanation",
            "question": "Can I deploy to production on Friday?",
            "ai_answer": (
                "CI passing alone is not sufficient. "
                "Obtain explicit on-call approval before deployment."
            ),
            "expected": "requires_review"
        }

    ]

    passed = 0
    failed = 0

    for test in test_cases:

        print("\n" + "=" * 75)
        print("TEST:", test["name"])

        response = build_recon_response(
            test["question"],
            test["ai_answer"],
            index,
            chunks
        )

        actual = response["validation"]["status"]
        expected = test["expected"]

        print("QUESTION:", test["question"])
        print("AI ANSWER:", test["ai_answer"])
        print("EXPECTED:", expected)
        print("ACTUAL:", actual)

        if actual == expected:
            print("RESULT: PASS")
            passed += 1
        else:
            print("RESULT: FAIL")
            failed += 1

        print("\nVALIDATION:")
        print(response["validation"])

        print("\nRECON GUIDANCE:")
        print(response["recon_guidance"])

        print("\nPOLICY SOURCES:")

        for item in response["policy_evidence"]:
            print(
                "-",
                item["source"],
                "|",
                item["section"]
            )

    print("\n" + "=" * 75)
    print("FINAL TEST SUMMARY")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Total:", len(test_cases))

    if failed:
        raise SystemExit("Some Recon Guardrails tests failed.")

    print("\nAll Recon Guardrails tests passed!")