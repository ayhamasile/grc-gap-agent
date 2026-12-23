# GRC Gap Analysis Agent

A small AI agent that compares an information security policy with a subset of
NIST CSF 2.0 (10 subcategories, descriptions paraphrased) and writes a gap report.
Each subcategory is also linked to related ISO/IEC 27001:2022 Annex A controls
(approximate mapping, IDs only).

Status: early prototype, not yet validated against live model output.
This is a proof of concept, not an audit tool. Review every finding yourself.

## How it works

```mermaid
flowchart LR
  P[Policy TXT/PDF] --> A[Agent loop: Claude]
  A <--> T1[get_controls]
  A <--> T2[search_policy]
  A --> T3[record_finding]
  T3 --> R[report.md]
```

The model decides what to search for and when. The code checks control IDs and
rejects evidence that is not an exact quote from the policy.

## Run

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"     # Windows PowerShell: $env:ANTHROPIC_API_KEY="your-key"
python agent.py samples/sample_policy.txt
```

Each run also writes `report.html`, a dashboard view.

## Limitations
- 10 controls only; keyword search can miss wording differences
- Policy text is sent to the Claude API: do not use confidential documents
- A policy stating something does not prove it is implemented

## Roadmap
- Full CSF 2.0, interactive web UI, Excel export, Arabic policies
