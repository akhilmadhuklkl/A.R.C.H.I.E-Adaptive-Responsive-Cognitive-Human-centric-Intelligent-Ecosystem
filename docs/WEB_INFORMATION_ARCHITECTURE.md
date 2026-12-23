# A.R.C.H.I.E. Web Information Architecture

## Scope

This information layout supports the initial browser desktop journeys in [`WEB_DESKTOP_USER_JOURNEYS.md`](WEB_DESKTOP_USER_JOURNEYS.md). It is for the local single-user text assistant. It does not expose unimplemented account integrations, automation, persistent memory, or hosted inference.

## Navigation map

```text
A.R.C.H.I.E. Web App
├── Conversation
│   ├── New conversation
│   ├── Page-session conversation list
│   ├── Active messages
│   ├── Assistant activity and response status
│   ├── Tool and connection availability
│   └── Message composer
├── Settings and privacy
│   ├── Local service status
│   ├── Selected local route and model label
│   ├── Conversation reset
│   └── Data handling and offline limitations
├── Integrations
│   ├── Connection status
│   └── Data-access boundary
├── Automation
│   ├── Schedule and background-run status
│   └── Permission boundary
└── Help
    ├── Local setup guidance
    └── What the current assistant can and cannot access
```

## Page responsibilities

| Area                 | Purpose                                                                 | Main actions                                                                                                                          | Important limits                                                                                                                                  |
| -------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Conversation         | The primary place to ask, clarify, summarize, plan, explain, and draft. | Start or switch temporary conversations, send a text request, inspect activity/tool availability, reset.                              | Conversation list and messages live in page memory only. There is no persistent history, connected account, file picker, or external send action. |
| Settings and privacy | Explain current local configuration and user controls.                  | Check API/runtime status, view local model and route, reset the active conversation, end the local session, read data-handling notes. | Never show secrets. Do not imply that Ollama cloud mode or offline operation has been verified by the page.                                       |
| Integrations         | Show the current external-account connection state.                     | Review whether any service is connected and what access is configured.                                                                | No service is connected. Do not show provider-specific connect controls before workflow and permission review.                                    |
| Automation           | Show whether scheduled or background actions are available.             | Review current schedules and action status.                                                                                           | The automation system is not enabled. Do not imply a background run or external action took place.                                                |
| Help                 | Give the user local setup and capability guidance.                      | Read setup steps, troubleshoot unavailable local inference, understand current boundaries.                                            | Do not expose raw provider diagnostics or imply support for future integrations.                                                                  |

## Global shell

- The A.R.C.H.I.E. identity and current service status remain visible across the app.
- Conversation is the default destination.
- Conversation, settings/privacy, integrations, and automation are reachable by keyboard and pointer. Help remains visibly deferred.
- Loading, response, and error status appears in the conversation area. Tool availability is explicit, and no action is implied while tools are disabled.
- Conversation switching uses a page-memory list only. It does not create a stored conversation archive.

## Current status language

Show local API reachability and configured inference state as separate facts. For example, “API available” and “local inference not configured” may be shown together. Do not label the whole device or product “offline ready” from a successful loopback request. The browser must not silently switch routes when local inference fails.

## Deferred destinations

Do not add clickable destinations for WhatsApp, Instagram, X, Spotify, Strava, Zomato, BookMyShow, calendar, email, automation, or memory management until their user workflows, permissions, data handling, and failure behavior have been reviewed. These remain product directions, not implemented capabilities.

## Accessibility and responsive direction

- Use a clear heading structure and visible focus for all navigation and actions.
- Give navigation buttons accessible names when their text labels collapse at narrow widths, and keep service states as readable text.
- Announce response progress, failure, completion, and cancellation to assistive technology.
- At narrow widths, collapse navigation labels visually while preserving accessible button names and direct access to the conversation and settings.

The responsive shell, initial conversation interface, assistant activity indicator, explicit disabled-tool status, page-session conversation controls, settings/privacy view with local-session revocation, general integration status screen, and automation status screen are implemented under P12-04 through P12-13. P05-08 adds browser/API cancellation and synthetic upstream-disconnect evidence. Actual Ollama computation-stop behavior remains unverified. Provider-specific connections remain deferred until their workflows and permissions are reviewed.
