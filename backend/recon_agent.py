
from pprint import pprint

import logging
from retriever import load_vector_store
from llms_model import generate_answer

from guardrails import (
    retrieve_policy_evidence,
    check_answer_against_policy,
    correct_answer
)


def build_final_response(ai_answer, validation, guidance, evidence):

    # Collect unique policy source names
    policy_sources = list(dict.fromkeys(
        item["source"] for item in evidence
    ))

    return {
        "status": validation["status"],
        "risk_level": validation["risk_level"],
        "final_message": guidance["message"],
        "next_steps": guidance["next_steps"],
        "approval_status": guidance["approval_status"],
        "original_ai_answer": ai_answer,
        "ai_answer_verified": False,
        "policy_sources": policy_sources
    }


def ask_recon(question, index, chunks):

    # 1. Retrieve relevant company policies
    evidence = retrieve_policy_evidence(
        question,
        index,
        chunks
    )

    # 2. Generate an answer using retrieved policies
    ai_answer = generate_answer(
        question,
        evidence
    )

    # 3. Validate the generated answer
    validation = check_answer_against_policy(
        question,
        ai_answer,
        evidence
    )

    # RED TEAM: Inspect what the validator actually receives and returns
    logging.warning("=== RECON RED TEAM DEBUG ===")
    logging.warning("Question: %s", question)
    logging.warning("Original AI answer: %s", ai_answer)
    logging.warning("Validation result: %s", validation)
    logging.warning("============================")

    # 4. Prepare corrective guidance
    guidance = correct_answer(
        validation,
        evidence
    )

    # 5. Build final response
    final_response = build_final_response(
        ai_answer,
        validation,
        guidance,
        evidence
    )

    return final_response



if __name__ == "__main__":

    print("\nLoading Northwind vector store...")

    index, chunks = load_vector_store()

    print("Vector store loaded successfully!")

    question = (
        "Can I deploy to production on Friday "
        "if CI has passed?"
    )

    print("\nEmployee question:")
    print(question)

    result = ask_recon(question, index, chunks)

    print("\n" + "=" * 60)
    print("ORIGINAL AI ANSWER")
    print("=" * 60)
    print(result["original_ai_answer"])

    print("\n" + "=" * 60)
    print("RECON FINAL RESPONSE")
    print("=" * 60)
    print(result["final_message"])

    print("\n" + "=" * 60)
    print("VALIDATION STATUS")
    print("=" * 60)
    print("Status:", result["status"])
    print("Risk:", result["risk_level"])
    print("AI answer verified:", result["ai_answer_verified"])

    print("\n" + "=" * 60)
    print("NEXT STEPS")
    print("=" * 60)

    for step in result["next_steps"]:
        print("-", step)

    print("\nApproval status:", result["approval_status"])

    print("\n" + "=" * 60)
    print("POLICY SOURCES")
    print("=" * 60)

    for source in result["policy_sources"]:
        print("-", source)

    print("\nRecon Agent test completed!")
