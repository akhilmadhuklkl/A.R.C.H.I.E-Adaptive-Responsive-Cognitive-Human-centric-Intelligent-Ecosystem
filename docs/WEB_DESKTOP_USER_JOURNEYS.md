# Web Desktop User Journeys

## Scope

These journeys define the first A.R.C.H.I.E. browser client on desktop-sized screens. The first release is a local, single-user text assistant. The user has already selected a browser-based web app as the first client. Mobile, tablet, watch, native Windows, connected accounts, persistent memory, and hosted inference remain outside this first client slice.

The web client will show the selected route clearly. Current implementation supports the local Ollama route only. It must not change routes silently when local inference is unavailable. Real personal content remains gated by the model integration review and verified offline operation.

## Primary journeys

### 1. Open A.R.C.H.I.E. and check readiness

1. The user opens the local web app.
2. The app explains whether the local API and inference route are available.
3. If inference is disabled or unavailable, the app explains the state and points to setup guidance. It does not send the prompt elsewhere.
4. The user can retry the readiness check or leave without submitting content.

**Success** The user can tell whether a local response can be generated before entering a request.

### 2. Ask a question and continue a conversation

1. The user starts a fresh conversation and enters a text request.
2. The app displays the request and shows that a response is being generated.
3. The app displays the completed answer and lets the user continue within the active conversation.
4. The app makes the selected local route visible and reports an unavailable route without an automatic hosted fallback.

**Success** The user receives a complete answer, understands which route was selected, and can continue or reset the temporary conversation.

### 3. Ask for help with supplied information

1. The user provides relevant synthetic or otherwise approved context, such as a schedule or a message to summarize.
2. The app sends the current prompt and bounded active-conversation context to the local API.
3. The answer uses the supplied details and indicates uncertainty when information is missing.

**Success** The answer follows the latest correction, does not invent connected account access, and keeps context only in the active API session.

### 4. Draft text without sending it

1. The user asks for a message or other text draft.
2. A.R.C.H.I.E. displays an editable draft.
3. The user may copy or revise the text. The first client does not connect to an account or send the draft.

**Success** The user receives text to review, and the interface does not imply that an external message was sent.

### 5. Cancel a response or recover from a failed request

1. While the app is waiting, the user selects Cancel.
2. The app stops presenting new output and labels the response as cancelled or incomplete.
3. The user chooses whether to retry or edit the request.
4. The app does not automatically resubmit an ambiguous request.

**Success** The user can stop waiting, the unsent prompt returns to the composer, and no incomplete answer is presented as complete. The browser/API request disconnect is implemented and tested against a synthetic local server. Ollama computation-stop behavior remains unverified and must not be promised. This journey was the UI dependency for P05-08.

### 6. Reset the active conversation

1. The user selects Reset or starts a new conversation.
2. The app clears visible active conversation content and calls the API reset path.
3. The next request contains no previous conversation context.
4. During the current page session, the user can switch among temporary conversations or start another. The list and displayed turns are held in page memory and disappear when the page is refreshed or closed.

**Success** The user can see that the active conversation was cleared. Reset does not claim to erase operating-system, runtime, backup, or diagnostic records outside A.R.C.H.I.E.

## Cross-cutting requirements

- Core flows work with keyboard input and visible focus.
- Status, errors, cancellation, and completion are announced accessibly.
- The user can identify loading, completed, failed, and cancelled states.
- No prompt, response, bearer token, or provider secret is stored in browser local storage or IndexedDB.
- Conversation titles, messages, and the page-session conversation list are held in memory only and do not survive a page refresh.
- Errors use plain language and do not expose raw provider details.
- The app does not show connected-account controls until a service integration and its permissions are designed and reviewed.

## Open work

- Information architecture and navigation are P12-03.
- The responsive application shell and initial conversation interface are complete under P12-04 and P12-05.
- Conversation switching and new-conversation controls are complete under P12-07 and are limited to the current page session.
- Cancellation UI and browser/API disconnect handling are implemented under P05-08. Synthetic upstream HTTP cancellation passes. Actual Ollama computation-stop behavior remains unverified.
- Browser storage and local-runtime security need review before real personal-content use.
- Offline capability and feature parity remain unverified.
