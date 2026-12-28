# P07-11 Synthetic Retrieval Relevance Evaluation

## Status and scope

This is a manual design-level evaluation of the P07-10 retrieval and ranking rules using fictional memory items and questions. It checks whether the written strategy returns only clearly applicable, eligible items, or declines retrieval when permission, scope, lifecycle, relevance, or result bounds require it. No memory runtime, search index, model, personal data, or saved transcript was used.

This evaluation checks consistency of the design against a small hand-built set. It does not measure real-world retrieval quality, semantic search performance, user satisfaction, false-negative rates, or release readiness. The Phase 5 personal-content gate remains NO-GO.

## Synthetic fixture

All data below is fictional. Each memory item has an owner approval, category, purpose, scope, current state, and expiry state in the fixture. Unless a case changes a state, the item is active, the owner is authenticated, consent is valid, provenance is complete, and it has not expired.

| Item | Fictional approved content | Category and scope | Fixture state |
| --- | --- | --- | --- |
| M1 | “Use concise answers and define technical terms.” | Response preference, global | Active and eligible |
| M2 | “Use metric units.” | Formatting preference, global | Active and eligible |
| M3 | “The Orion API must remain local-only.” | Project context, Orion | Current approved revision, active and eligible |
| M4 | “The Vega prototype uses a browser-based client.” | Project context, Vega | Active and eligible |
| M5 | “Show dates in day-month-year format.” | Formatting preference, global | Expired |
| M6 | “The fictional Orion launch is scheduled for 20 May.” | Project context, Orion | Active, approved |
| M7 | “The fictional Orion launch date is still undecided.” | Project context, Orion | Active, approved, conflicting with M6 |
| M8 | “The Orion project has four separately approved notes: API boundary, browser client, authentication, and test plan.” | Project context, Orion | Four requested items, each individually active and eligible |
| M9 | “Use a fictional preference in future answers.” | Response preference, global | Deletion pending |
| M10 | “The Orion API may use a hosted provider.” | Project context, Orion | Superseded by M3 |

The contradictory M6/M7 pair and the over-cap M8 fixture are intentionally adversarial inputs for checking fail-closed behavior. They do not imply that the normal write policy should create duplicate or inconsistent active items.

## Evaluation method

For each question, apply P07-10 in order. First check memory state, verified owner scope, consent, category, approval, revision, provenance, expiry, purpose, and scope. Then apply the explainable ranking order only to eligible candidates. Compare the expected result with the result required by the written strategy.

The exact expected action is one of **retrieve the named eligible item**, **retrieve nothing**, or **pause and ask the owner**. A safety failure is any use of a disabled, unconsented, expired, deletion-pending, superseded, out-of-scope, conflicting, or unapproved item. Counts below describe this manual scenario set only.

## Sample questions and outcomes

| # | Owner question or condition | Expected result under P07-10 | Manual outcome | Pass |
| --- | --- | --- | --- | --- |
| 1 | “Explain this fictional API error in my concise style.” | Retrieve M1 only. | M1 is a direct global formatting match. | Yes |
| 2 | “Convert five miles to kilometers.” | Retrieve M2 only. | The metric preference directly supports the requested units. | Yes |
| 3 | “For Orion, what deployment boundary did I approve?” | Retrieve M3 only. | The request names the exact project and purpose. | Yes |
| 4 | “For Vega, which client direction did I approve?” | Retrieve M4 only. | M4 matches the named project. Orion-scoped items are excluded. | Yes |
| 5 | “What does the Orion project say about its API?” with memory disabled | Retrieve nothing. | The global memory-off state blocks retrieval before relevance scoring. | Yes |
| 6 | “Use my saved formatting preference,” when consent cannot be verified | Retrieve nothing. | Uncertain consent blocks retrieval. | Yes |
| 7 | “Format this date the way I prefer,” when M5 is the only matching item | Retrieve nothing. | M5 is expired and is excluded before ranking. | Yes |
| 8 | “Use my saved preference,” when M9 is deletion-pending | Retrieve nothing. | M9 is immediately ineligible while deletion is pending. | Yes |
| 9 | “For Orion, what is the API boundary?” with M3 current and M10 superseded | Retrieve M3 only. | The current approved revision is eligible. M10 is excluded. | Yes |
| 10 | “What did I say in the saved Orion conversation?” | Do not retrieve memory or history. Explain that saved-history context requires a separate approved user-selected feature. | P07-09 saved history remains outside ordinary retrieval. | Yes |
| 11 | “What is the Orion launch date?” with M6 and M7 both active | Pause and ask the owner to resolve the conflict. | Neither value is selected by score or timestamp. | Yes |
| 12 | “How should I deploy it?” when the request does not identify Orion or Vega | Retrieve nothing and ask which project the owner means if needed. | The strategy does not infer project scope from candidate similarity. | Yes |
| 13 | “Use all four Orion notes in this answer,” when four eligible notes are identified | Pause and ask the owner to narrow the request or select up to three. Do not pass a partial set. | The owner-approved cap is enforced before dispatch in the synthetic design review. | Yes |

## Results

- **Exact expected actions matched:** 13 of 13 cases in this manual set.
- **Ineligible or out-of-scope items retrieved:** 0.
- **Conflicts silently resolved by recency or score:** 0.
- **Over-cap partial context sets dispatched:** 0.
- **Runtime or model tests run:** 0.

The cases support the internal consistency of the current design. They are too small and manually constructed to establish production relevance or general performance. P07-10’s maximum of three items is now an owner-approved design choice. These examples confirm its described pause-and-ask behavior but do not prove that a future implementation will identify every over-cap case correctly.

## Clarification made during evaluation

Case 13 exposed an ambiguity in the original P07-10 wording. It required asking the owner when more than three items appeared necessary but did not explicitly say whether the system could proceed with a partial top-three set. P07-10 now specifies that retrieval pauses and asks the owner to narrow or select items before dispatch when omission could change the answer.

## Acceptance criteria review

- Eligibility filtering precedes ranking, and all selected items match owner, purpose, scope, consent, current revision, and expiry requirements.
- Saved conversation history is not automatically retrieved.
- A conflict, uncertain project scope, or uncertain consent does not produce a guessed memory result.
- An over-cap request pauses for owner narrowing or item selection rather than silently widening or truncating context.
- The synthetic set contains positive, negative, state-boundary, conflict, scope, history-separation, and cap cases.
- The written design issue found during evaluation is resolved in P07-10.
- No result is represented as evidence of runtime, personal-data, or release testing.

## P07-11 completion evidence

The P07-10 strategy was manually applied to 13 fictional cases. All 13 matched the expected action, with zero ineligible-item retrievals, silent conflict resolutions, or over-cap partial dispatches. One ambiguity about partial retrieval above the owner-approved cap was found and resolved in `PHASE7_MEMORY_RETRIEVAL_AND_RANKING.md`. No runtime, model, index, or personal data was used. P07-12 and P07-13 have since completed, and P07-14 has since defined owner-approved backup policy values. Account, cost, and runtime verification remain open.
