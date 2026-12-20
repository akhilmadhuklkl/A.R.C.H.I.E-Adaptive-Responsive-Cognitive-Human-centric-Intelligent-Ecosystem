# Phase 2 Architecture Options Assessment

## Status

Initial assessment for owner review. This compares broad deployment approaches and does not select a client, model provider, framework, or paid service. It uses the confirmed requirement that A.R.C.H.I.E. should support online and offline operation.

## Options

| Option | Online capability | Offline capability | Privacy and security considerations | Cost and maintenance | Fit and open questions |
|---|---|---|---|---|---|
| Hosted web app with hosted model | Full assistant responses when network and provider are available. | Interface shell can potentially load offline, but model responses are unavailable without network. | Provider receives the context needed for requests. Server-side credentials and deployment access control are needed. | Low local hardware needs, but hosting and model usage may be billed. | Easiest access across desktop and later mobile browsers. Does this satisfy the owner if only the interface, not assistant reasoning, works offline? |
| Local Windows app with local model | Can use online services if explicitly configured. | Can provide local responses if a suitable model and machine resources are available. | Conversation can remain local for local inference, but updates, telemetry, and optional online providers require review. Model files and local storage still need protection. | May avoid per-request hosted-model costs but needs compatible hardware, model storage, updates, and support. No-cost operation is not guaranteed. | Potentially strongest offline path on the first Windows device. Confirm acceptable response quality, performance, disk use, and device capability. |
| Hybrid client with local baseline and optional hosted model | Hosted model can provide additional capability when connected. | Local baseline can answer a defined subset offline. | Must clearly show where each request is processed and avoid sending content without intended routing. Credential and provider retention review still required. | Highest design and testing complexity, with both local support and possible hosted usage costs. | Could meet both-mode requirement most fully, but only after defining which offline features are essential and acceptable. |
| Native Windows client with server-only model | Full responses while connected to the server/provider. | Native shell and local UI may remain available, but assistant reasoning is unavailable offline unless local inference is added. | Secrets can be kept outside the client, but server deployment, authentication, provider data, and update security need design. | Ongoing hosting and model costs, plus native-client maintenance. | Native integration may help desktop workflows, but offline assistant capability needs a separate local model or restricted offline feature set. |

## Initial assessment

The online/offline requirement cannot be satisfied by an online-only model endpoint alone. A local model or a deliberately limited offline mode is needed for assistant behavior without a network. A hybrid approach can cover more cases, while adding routing, privacy disclosure, quality, synchronization, and cost complexity. A hosted web interface may still be useful offline for local UI functions, but that alone should not be described as a fully offline assistant.

No option is recommended as final until the owner defines the minimum useful offline workflow and confirms the first client preference. The project has no monthly spending limit set for now, so this assessment does not authorize paid infrastructure or provider usage.

## Owner-confirmed direction

The owner selected a browser-based web app as the first client, followed by later consideration of mobile, tablet, watch, and other platforms. The owner also requires all assistant functionality to work both online and offline. A native Windows app is not needed for the initial client.

Feature parity across online and offline modes is recorded as a requirement. Meeting it will require local equivalents for capabilities that currently depend on network services, plus local access to any required data. Live third-party information and actions cannot be assumed available without connectivity. Each feature will need an explicit offline implementation and test.

## Native Windows app explanation

A native Windows app is installed and runs as a Windows program, typically with a Windows-specific framework such as WinUI 3 and the Windows App SDK. Compared with a browser-based client, it can integrate more directly with Windows windowing, notifications, packaging, and device APIs. It also needs its own Windows packaging, installation, update, compatibility, and maintenance work. It can still use web services and is not automatically offline-capable. A browser-based PWA can also be installable and support selected offline behaviors, so “installed” does not require choosing a native Windows app.

## Decision inputs needed

- Which tasks must A.R.C.H.I.E. complete without internet, and which can show a clear “online connection required” message?
- Is a smaller local model acceptable offline if online answers can use a stronger hosted model?
- What device resources and local disk use are acceptable on the first Windows computer?
- What local model/data and device-resource limits are acceptable to deliver feature parity offline?
- Before any paid option is enabled, what spending cap or explicit approval approach should apply?

## References

- [MDN Progressive Web Apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps) describes web app capabilities and constraints relevant to an installable web client.
- [Microsoft Windows app development](https://learn.microsoft.com/windows/apps) documents native Windows application approaches.
- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data) describes provider data handling settings for OpenAI API use. This is one provider reference only and does not constitute selection or approval.

Recheck provider terms and technical requirements when options are evaluated for a real implementation.
