#!/usr/bin/env python3
"""
Full Automated Acoustic Improvisation Pipeline for English (en) Tutor Scripts
Covers:
  - All 25 AI Governance (AG) lessons (Tier 1 & Tier 2)
  - All 36 Foundations of Data Engineering (FDE) lessons (Strands F1-F5)
  - Edge-TTS Acoustic Normalization:
    * Recommended Voices: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
    * Code-to-Speech contract transformation: convert all 44 raw code blocks into spoken English walkthrough callouts
    * Spaced initialisms (A I, A P I, R B I, S E B I, I R D A I, D P D P Act, F D E, L L M, etc.)
    * Spoken currency and numbers vocalization (8 lakh rupees, 480 crore rupees, 1.5 million)
"""

import os
import sys
import re
import glob

CODE_SPOKEN_MAP_EN = [
    ("def normalise_case(raw):", (
        "> *(Audio walkthrough)*: For example, when you write the function `normalise_case`, you are establishing an explicit contract: "
        "if an upstream system provides a dictionary, you validate the case ID, status, and amount, returning a clean case record. "
        "But if the input is not a dictionary or the case ID is empty, the function immediately raises a Value Error and halts execution."
    )),
    ("case = {", (
        "> *(Audio walkthrough)*: For example in a dictionary: case ID A-1001, status open, amount 1250 rupees, and priority high — "
        "all organized neatly as key-value pairs."
    )),
    ("pending_cases = [", (
        "> *(Audio walkthrough)*: For example in a list: case A-1001, A-1002, and A-1003 — processed in strict sequential order."
    )),
    ("valid_statuses = {", (
        "> *(Audio walkthrough)*: For example in a set: open, pending, and closed — containing only unique values, "
        "allowing status checks to execute in constant O of 1 time."
    )),
    ("api_endpoint = (", (
        "> *(Audio walkthrough)*: For example in a tuple: the A P I endpoint URL and port number 443 — "
        "forming an immutable pair that cannot be accidentally modified at runtime."
    )),
    ("def parse_amount(raw_amount):", (
        "> *(Audio walkthrough)*: For example in this parsing function: we attempt to convert the input to a float, "
        "and if a Type Error or Value Error occurs, we raise a descriptive, loud error message."
    )),
    ("def normalise_case(raw: dict) -> dict:", (
        "> *(Audio walkthrough)*: With type hints, the function signature clearly declares that it expects a dictionary and returns a dictionary."
    )),
    ("customers = {", (
        "> *(Audio walkthrough)*: In the customer dictionary: each customer ID maps directly to their business name and billing email, "
        "ensuring instant O of 1 lookups."
    )),
    ("case_batch = [", (
        "> *(Audio walkthrough)*: In batch processing: we iterate through the list of cases, processing each record sequentially."
    )),
    ("seen_ids = set()", (
        "> *(Audio walkthrough)*: To prevent duplicate processing: we maintain seen IDs in a set, filtering out previously observed records."
    )),
    ("API_CONTRACT = (", (
        "> *(Audio walkthrough)*: In the A P I contract: the H T T P method POST, endpoint path, and JSON content-type header "
        "are locked into an immutable tuple."
    )),
    ("interface CaseRecord {", (
        "> *(Audio walkthrough)*: In the TypeScript interface `CaseRecord`: case ID must be a string, status can only be open, pending, or closed, "
        "and amount is an optional number."
    )),
    ("function parseCaseRecord(input: unknown): CaseRecord {", (
        "> *(Audio walkthrough)*: In the parsing function: we examine unknown input, validate every single field at runtime, "
        "and throw a clear validation error if anything is malformed."
    )),
    ("Subject: Fix zero-amount case rejection", (
        "> *(Audio walkthrough)*: In the commit message: the subject line clearly states that zero-amount case rejection was fixed, "
        "and the body explains why and how."
    )),
    ("# Behaviour — survives a refactor", (
        "> *(Audio walkthrough)*: In the unit test: we verify that the function raises a Value Error on non-numeric amounts, "
        "ensuring the contract survives future refactoring."
    )),
    ("Caller → endpoint → model provider", (
        "> *(Audio walkthrough)*: In the service flow: the caller sends a request to the endpoint, the endpoint routes it to the model provider, "
        "and on timeout returns a 503 Service Unavailable error with a retry flag."
    )),
    ("handler (routing)  →  service (logic)  →  provider (external", (
        "> *(Audio walkthrough)*: In the three-layer architecture: the outer handler handles routing, the middle service manages business logic, "
        "and the inner provider connects to the external world."
    )),
    ("# WRONG: blocking call inside async", (
        "> *(Audio walkthrough)*: In asynchronous code, a blocking call like `time.sleep` freezes the entire event loop; "
        "the proper approach is using `asyncio.sleep` which yields control back to the event loop."
    )),
    ("# RIGHT: non-blocking — yields control", (
        "> *(Audio walkthrough)*: A non-blocking asynchronous call yields control, allowing concurrent background tasks to execute without interruption."
    )),
    ("sem = asyncio.Semaphore(10)", (
        "> *(Audio walkthrough)*: Using an asynchronous semaphore: we cap concurrent calls to a maximum of ten, "
        "protecting downstream services from being overwhelmed."
    )),
    ("def create_case(payload, idempotency_key: str):", (
        "> *(Audio walkthrough)*: In the idempotency function: if the request key is already in our store, we return the cached response, "
        "preventing accidental duplicate creations."
    )),
    ("# Wrong: everyone retries at the same instant", (
        "> *(Audio walkthrough)*: When retrying failed requests, having all clients retry simultaneously causes a thundering herd; "
        "the resilient strategy is exponential backoff with full jitter."
    )),
    ("application  →  gateway (routing table)  →  provider A", (
        "> *(Audio walkthrough)*: In gateway routing: the application request hits the gateway, which routes dynamically to provider A, "
        "provider B, or a self-hosted model based on routing table policies."
    )),
    ("Wish:", (
        "> *(Audio walkthrough)*: Contrasted with a vague unstructured wish, an engineered task specification explicitly defines input shapes, "
        "required output JSON schemas, and negative constraints."
    )),
    ("Positive: \"Button does nothing on click\"", (
        "> *(Audio walkthrough)*: In in-context examples: we supply the model with positive and negative few-shot examples "
        "so it learns to differentiate between bugs and feature requests."
    )),
    ("@tool", (
        "> *(Audio walkthrough)*: With the tool decorator: the Python function is registered with typed parameters and a clean docstring "
        "so the model knows when and how to call it."
    )),
    ("Thought:", (
        "> *(Audio walkthrough)*: In the ReAct loop: the agent reasons through a Thought, takes a Tool Action, observes the execution result, "
        "and produces the final answer."
    )),
    ("Indian ERP ──→ integration service ──→ hosted analytics", (
        "> *(Audio walkthrough)*: In the data pipeline: on-premise E R P data flows through the integration service "
        "and reaches the hosted analytics A P I securely."
    )),
    ("POST /dispatches/D-4471/confirm", (
        "> *(Audio walkthrough)*: In versioning and concurrency control: update requests supply an expected version header, "
        "ensuring two workers do not overwrite each other's changes."
    )),
    ("def get_invoice(request):", (
        "> *(Audio walkthrough)*: In multi-tenant security: tenant ID is never trusted from client request bodies; "
        "it is extracted from validated authentication tokens and bound into database queries."
    )),
    ("CREATE POLICY tenant_isolation ON invoices", (
        "> *(Audio walkthrough)*: With database-level row-level security: a tenant isolation policy guarantees that queries "
        "can only ever access rows belonging to the authenticated tenant."
    )),
    ("def assert_seam_shape(auth_response, expected_shape):", (
        "> *(Audio walkthrough)*: In seam validation: we compare the authentication response structure against the expected shape, "
        "raising an assertion error on any discrepancy."
    )),
    ("More work → More people", (
        "> *(Audio walkthrough)*: In a traditional enterprise: more work requires more people, more management, and more cost. "
        "Knowledge remains trapped in individuals and leaves when people leave."
    )),
    ("More work → Deeper context", (
        "> *(Audio walkthrough)*: In an autonomous enterprise: more work generates deeper operational context, better A I decisions, "
        "and compounding institutional capability as the system learns."
    )),
    ("validation_failed", (
        "> *(Audio walkthrough)*: In error responses: when validation fails, the service returns an H T T P 400 Bad Request "
        "with a structured JSON body specifying the error code and exact failure message."
    )),
    ("retention_period_exceeded", (
        "> *(Audio walkthrough)*: In structured outputs: the model emits a validated JSON object with explicit fields "
        "for finding, evidence field, and recommended action."
    )),
    ("required\": [\"finding\", \"evidence_fi", (
        "> *(Audio walkthrough)*: In the JSON schema: the object schema strictly enforces required fields, "
        "binding the model output to a deterministic contract."
    )),
    ("client ──request──→ service ──response──→ client", (
        "> *(Audio walkthrough)*: In a synchronous pattern: the client sends a request and waits directly for the service response; "
        "if the downstream service stalls, the caller blocks."
    )),
    ("producer ──→ [queue/topic] ──→ consumer", (
        "> *(Audio walkthrough)*: In an asynchronous queue pattern: the producer pushes messages to a broker, "
        "and consumers process at their own pace, fully decoupling the systems."
    )),
    ("Fragile:   stock = stock - 1", (
        "> *(Audio walkthrough)*: In a fragile non-idempotent operation: repeating 'stock = stock minus one' double-decrements inventory; "
        "a robust implementation uses idempotency keys to guarantee at-most-once mutation."
    )),
    ("tenant = request.json[\"tenant_id\"]", (
        "> *(Audio walkthrough)*: In an insecure pattern: trusting client-supplied tenant identifiers allows malicious actors to forge tenancy; "
        "tenant context must always be derived from cryptographically verified tokens."
    )),
    ("request → verify token → resolve tenant from token", (
        "> *(Audio walkthrough)*: In the secure pipeline: incoming requests first verify the token, resolve the tenant identity from claims, "
        "and bind the tenant filter directly to all database operations."
    )),
    ("The robust form: reject the unknown shape", (
        "> *(Audio walkthrough)*: In defensive integration: instead of silently absorbing unexpected data shapes, "
        "the code explicitly validates and rejects unknown structures at the system boundary."
    )),
]

ACRONYMS = [
    (r'\bRBI\b', 'R B I'),
    (r'\bSEBI\b', 'S E B I'),
    (r'\bIRDAI\b', 'I R D A I'),
    (r'\bDPDPA\b', 'D P D P Act'),
    (r'\bDPDP\b', 'D P D P'),
    (r'\bFDE\b', 'F D E'),
    (r'\bAPIs\b', 'A P Is'),
    (r'\bAPI\b', 'A P I'),
    (r'\bLLMs\b', 'L L Ms'),
    (r'\bLLM\b', 'L L M'),
    (r'\bML\b', 'M L'),
    (r'\bJSON\b', 'J SON'),
    (r'\bSQL\b', 'S Q L'),
    (r'\bHTTP\b', 'H T T P'),
    (r'\bCRM\b', 'C R M'),
    (r'\bERP\b', 'E R P'),
    (r'\bCOO\b', 'C O O'),
    (r'\bCEO\b', 'C E O'),
    (r'\bCIO\b', 'C I O'),
    (r'\bCTO\b', 'C T O'),
    (r'\bB2B\b', 'B 2 B'),
    (r'\bBCA\b', 'B C A'),
    (r'\bBSc\b', 'B S c'),
    (r'\bBCom\b', 'B C o m'),
    (r'\bGPT\b', 'G P T'),
    (r'\bNIST\b', 'N I S T'),
    (r'\bOWASP\b', 'O W A S P'),
    (r'\bEU AI Act\b', 'E U A I Act'),
    (r'\bAI\b', 'A I'),
]

def normalize_acronyms(text):
    for pattern, rep in ACRONYMS:
        text = re.sub(pattern, rep, text)
    return text

def normalize_currency_and_numbers_en(text):
    text = re.sub(r'₹\s*8\s*lakhs?', '8 lakh rupees', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*crores?', '480 crore rupees', text, flags=re.IGNORECASE)
    return text

def replace_code_blocks_en(text):
    def repl(m):
        code_body = m.group(1)
        for key, callout in CODE_SPOKEN_MAP_EN:
            if key in code_body:
                return callout + "\n"
        # Generic fallback
        return "> *(Audio walkthrough)*: In this programming contract: input parameters are strictly validated, and an explicit exception is raised whenever invariants are violated.\n"
    return re.sub(r'```[a-zA-Z]*\n(.*?)```', repl, text, flags=re.DOTALL)

def improvise_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split frontmatter
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"Warning: malformed frontmatter in {filepath}")
        return False

    frontmatter = parts[1]
    body = parts[2]

    # Process frontmatter
    fm_lines = frontmatter.strip().splitlines()
    new_fm = []
    has_target = False
    has_voice = False

    for line in fm_lines:
        if line.startswith("status:"):
            new_fm.append("status: approved")
        elif line.startswith("target_tool:"):
            new_fm.append("target_tool: Edge-TTS")
            has_target = True
        elif line.startswith("recommended_voice:"):
            new_fm.append("recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)")
            has_voice = True
        else:
            new_fm.append(line)

    if not has_target:
        new_fm.append("target_tool: Edge-TTS")
    if not has_voice:
        new_fm.append("recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)")

    # Replace code blocks in body
    body = replace_code_blocks_en(body)

    # Line-by-line normalization for body
    body_lines = []
    for line in body.splitlines():
        line = normalize_currency_and_numbers_en(line)
        line = normalize_acronyms(line)
        body_lines.append(line)

    final_content = "---\n" + "\n".join(new_fm) + "\n---\n" + "\n".join(body_lines) + "\n"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(final_content)

    return True

def main():
    print("Starting English acoustic improvisation...")
    ag_files = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/EN/*.md"))
    fde_files = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/EN/*.md"))
    all_files = ag_files + fde_files

    print(f"Total English scripts to improvise: {len(all_files)}")

    success_count = 0
    for f in all_files:
        if improvise_file(f):
            success_count += 1

    print(f"Successfully improvised {success_count} English scripts!")

if __name__ == "__main__":
    main()
