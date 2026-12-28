# Phase 8 provider terms and data-setting review

**Task:** P08-02  
**Status:** Complete as a public-document review of official sources  
**Reviewed:** 2026-12-28  
**Decision:** No provider, account, plan, model, or paid service selected.

## Scope and limits

This review covers the developer/API products named in the project records and distinguishes them from consumer chat subscriptions. It records public provider terms and stated data controls that affect a future candidate review. No account was created or opened, no setting was changed, no request was sent to a hosted service, and no personal content was used. The review is not legal advice and does not verify account-specific eligibility, organization settings, regional terms, or future provider changes.

## Findings

| Candidate and product boundary | Public terms and data handling reviewed | A.R.C.H.I.E. implication |
| --- | --- | --- |
| OpenAI API and business/developer services | OpenAI’s Services Agreement applies to its APIs and business/developer services and is distinct from consumer terms. The API data-controls guide says API content is not used to train or improve models by default unless the customer opts in. Default abuse-monitoring logs may contain prompts or responses and are kept up to 30 days, with legal and safety exceptions. Modified Abuse Monitoring and Zero Data Retention require prior approval. Endpoint-level application state can still be retained for some features even when ZDR is enabled, and safety exceptions may apply. | If later evaluated, check the exact API endpoint, `store` behavior, organization/project retention settings, eligibility, and any safety-retention exception. Do not assume “API” means zero retention. |
| Anthropic Claude API and commercial products | Anthropic’s commercial/API terms are distinct from Claude Free, Pro, Max, and other consumer plans. Its commercial retention article states that API inputs and outputs are automatically deleted from backend storage within 30 days, with exceptions for features that store data, agreed arrangements, policy enforcement, and law. Flagged policy-violation content may be retained for up to two years and related classification scores for up to seven years. Zero-data-retention arrangements are organization-specific and feature/model eligibility varies. | If later evaluated, review the exact API feature and model against the current retention eligibility table and confirm the organization’s actual setting. Do not infer API ZDR eligibility from a general privacy statement. |
| Google Gemini Developer API | Google’s current Additional Terms distinguish unpaid quota from paid Gemini API usage. Under Unpaid Services, submitted prompts and responses may be used to improve products and may be reviewed by people. The terms explicitly say not to submit sensitive, confidential, or personal information to Unpaid Services. Under Paid Services, prompts and responses are not used to improve products, but they may be logged for a limited period for safety and legal purposes and may be stored or cached in countries where Google or its agents operate. Gemini API access is classified as paid when the Cloud project has an active billing account. Google also states that regional terms differ for the EEA, Switzerland, and UK. | Unpaid quota is unsuitable for A.R.C.H.I.E. personal content under the published terms. Paid access has different data terms and cost exposure, so it requires the currently unset spending limit and a separate owner decision before any use. A billing-enabled project changes the applicable service category. |
| Ollama local runtime and separate cloud service | Ollama’s FAQ says prompts and responses processed locally are not seen by Ollama and documents a local-only configuration that disables cloud features. The same FAQ describes cloud-hosted models separately and says their content is processed transiently, not stored or logged, and not used for training, while limited account and usage metadata is collected. Ollama’s privacy policy and terms also govern its service and account data. Cloud model hosting and plans therefore remain distinct from local inference. | The existing local Ollama evaluation is the only current no-hosted-content candidate path. It is not a production approval. Keep cloud features disabled for local-only testing, and separately review model licenses, downloads, network behavior, local storage, and device protection before any product use. |

## Cross-provider conclusions

1. Consumer chat terms and developer API terms can differ substantially. Reviews must name the exact API product, account type, endpoint, model, and settings rather than rely on the provider’s general privacy summary.
2. A default training exclusion does not mean a provider stores no prompts or responses. Abuse monitoring, endpoint state, safety review, files, caches, feedback, and legal exceptions may have different retention rules.
3. A “free” tier is not automatically appropriate for personal content. The currently published Gemini unpaid-service terms expressly prohibit sensitive, confidential, or personal content, and its data-improvement terms differ from its paid API terms.
4. Local inference avoids sending the inference prompt to a model-hosting API when the runtime is actually operating locally and cloud features are disabled. This statement does not prove whole-device offline behavior, host protection, safe model downloads, or that no local data is retained.
5. Cost terms and privacy terms are connected. No monthly spending limit is set. The owner has not authorized paid service, so no paid requests, trial credits, subscriptions, cloud models, or billing changes are permitted by this review.
6. No candidate is approved or rejected for all future use by this document. Current personal-content use remains NO-GO under the separate Phase 7 release gate.

## Follow-up before any provider selection

- Name the precise use case, candidate API product, model, region, and deployment path.
- Recheck the provider’s then-current terms, privacy policy, data-processing terms, retention controls, safety exceptions, and subprocessor/location disclosures.
- Verify account-specific controls and whether any retention setting or model is eligible for the promised behavior.
- Complete the Phase 8 privacy and security reviews and define a route policy that prevents silent local-to-hosted fallback.
- Obtain a specific owner decision for account access and any paid use. Set a spending limit before enabling billing or a paid test.
- Keep personal content out of provider evaluation until the Phase 7 personal-content release gate is separately satisfied.

## Official sources checked

- OpenAI, [Services Agreement](https://openai.com/policies/services-agreement/) and [API data controls](https://developers.openai.com/api/docs/guides/your-data/).
- Anthropic, [Legal Center and applicable commercial terms](https://www.anthropic.com/legal), [commercial/API retention policy](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organizations-data), and [Claude API retention and feature eligibility](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention).
- Google, [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms) and [Gemini Developer API pricing and tiers](https://ai.google.dev/gemini-api/docs/pricing).
- Ollama, [Terms of Service](https://ollama.com/terms), [Privacy Policy](https://ollama.com/privacy), and [local/cloud FAQ and local-only configuration](https://docs.ollama.com/faq).

## P08-02 completion evidence

Checked official terms, privacy, API-retention, and tier pages for the candidates already named in project records. Recorded important API-versus-consumer and unpaid-versus-paid distinctions, eligibility limits, and A.R.C.H.I.E. follow-ups. No account, plan, setting, credential, provider route, application code, hosted request, paid service, or personal-content path was changed. P08-03 is next.
