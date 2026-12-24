# Proposed Problem Statements

**Status: draft proposals for organizer review.** These 20 original challenge concepts are not confirmed competition problems. Organizers should approve, revise, or retire them before teams rely on them. Teams may use public or synthetic data; no challenge requires a paid API, expensive hardware, or an invented institutional partnership.

Difficulty describes a suggested MVP scope: **Introductory** means a focused workflow with one main integration; **Intermediate** combines multiple components or meaningful data logic; **Advanced** includes a nontrivial model, optimization, edge/hardware, or resilient system behavior. A simulated sensor or external service is acceptable when hardware or connectivity is unavailable.

## AXQ-01 — Grounded Campus Knowledge Assistant

- **Category:** AI and Agentic Systems · **Difficulty:** Intermediate
- **Background:** Students often search across notices, handbooks, course information, and FAQs to answer routine campus questions.
- **Problem description:** Build a question-answering assistant that retrieves answers from a small, organizer-provided or public document collection and points to the supporting source.
- **Real-world challenge:** Answers can be stale, unsupported, or misleading when the system cannot find a reliable source.
- **Expected MVP:** Load a small document set; answer questions with source excerpts/links; say when evidence is missing; provide a way to flag an incorrect answer.
- **Technical requirements:** Document ingestion, retrieval, answer/source association, and a visible uncertainty or no-answer state.
- **Suggested technologies:** Local embeddings, open-source language models, a vector index, or a retrieval API with a free/simulated fallback.
- **Evaluation focus:** Grounding, usefulness, source traceability, and graceful failure.
- **Scope limitations:** Not an official university service; do not ingest private student records or claim institutional authority.
- **Potential impact:** Less time spent searching for routine information while making evidence visible.

## AXQ-02 — Transparent Task-Orchestration Agent

- **Category:** AI and Agentic Systems · **Difficulty:** Advanced
- **Background:** Repetitive multi-step tasks often require people to collect information, choose actions, and check results across tools.
- **Problem description:** Prototype an agent that completes a bounded workflow, such as organizing a user's supplied study tasks, while showing its plan and requesting approval before consequential actions.
- **Real-world challenge:** Unchecked agents may take unintended actions, fabricate completion, or expose user information.
- **Expected MVP:** Accept a constrained task; show a plan; use at least one mock or sandbox tool; ask permission before write actions; record outcomes and failures.
- **Technical requirements:** Explicit tool boundaries, validation, action confirmation, and an auditable activity history.
- **Suggested technologies:** Agent frameworks or direct function calling, local/mock services, and a lightweight web interface.
- **Evaluation focus:** Task completion, reliability, transparency, and safe handling of tool failures.
- **Scope limitations:** No real financial, academic, account, or public-service actions; use synthetic information and mock integrations.
- **Potential impact:** Demonstrates responsible automation for accessible, bounded workflows.

## AXQ-03 — Low-Connectivity Crop Advisory Notebook

- **Category:** AgriTech and ClimateTech · **Difficulty:** Intermediate
- **Background:** Growers may need to keep field observations and guidance even where mobile connectivity is intermittent.
- **Problem description:** Create an offline-first field notebook that records crop observations and presents locally stored, sourced guidance.
- **Real-world challenge:** Connectivity gaps can interrupt data entry, while generic recommendations may not fit local conditions.
- **Expected MVP:** Record a crop, date, and observation offline; browse a small curated guidance set; sync when online; identify unsynced changes.
- **Technical requirements:** Local persistence, synchronization/conflict behavior, clear source attribution, and an accessible mobile layout.
- **Suggested technologies:** Progressive web app, browser storage, service worker, and a small bundled dataset.
- **Evaluation focus:** Offline behavior, data integrity, usability, and traceability of guidance.
- **Scope limitations:** Guidance is informational, not a substitute for local agronomists; no real farmer data without consent.
- **Potential impact:** More reliable field recordkeeping and access to basic information in low-connectivity settings.

## AXQ-04 — Irrigation Decision Support with Sensor Simulation

- **Category:** AgriTech and ClimateTech · **Difficulty:** Intermediate
- **Background:** Irrigation decisions depend on crop stage, soil conditions, and weather, while sensor hardware may not be available to every team.
- **Problem description:** Develop an explainable tool that estimates irrigation need from documented inputs and supports either a sensor or simulated soil-moisture feed.
- **Real-world challenge:** Simplistic recommendations can waste water or harm crops if assumptions are hidden.
- **Expected MVP:** Configure a small set of crop/soil assumptions; view current and simulated readings; show a recommendation and the factors behind it.
- **Technical requirements:** Reproducible rule or calculation, units, input validation, and sensor simulation.
- **Suggested technologies:** Web/mobile UI, local time-series store, open weather data where available, and microcontroller simulation.
- **Evaluation focus:** Explanation quality, useful interaction, resilience to missing data, and honest assumptions.
- **Scope limitations:** Not an agronomic prescription; recommendations must be labeled estimates and not require hardware.
- **Potential impact:** Helps explore water-aware decision support before field validation.

## AXQ-05 — Crop-Image Triage with Confidence and Human Review

- **Category:** AgriTech and ClimateTech; Computer Vision · **Difficulty:** Advanced
- **Background:** Leaf images can help surface possible crop-health issues, but model predictions vary with image quality and local conditions.
- **Problem description:** Build a prototype that classifies a small set of crop-image categories and makes uncertainty and human review explicit.
- **Real-world challenge:** A confident-looking incorrect result may prompt harmful treatment decisions.
- **Expected MVP:** Upload a sample image; show top predictions and confidence; reject unsupported/poor-quality inputs; provide a feedback or correction path.
- **Technical requirements:** Documented model/dataset, uncertainty display, privacy-conscious image handling, and a non-diagnostic disclaimer.
- **Suggested technologies:** Transfer learning, open datasets with compatible licenses, on-device inference, or a reproducible baseline model.
- **Evaluation focus:** Reproducibility, honest uncertainty, and safe presentation—not raw accuracy alone.
- **Scope limitations:** Limited classes and datasets; no chemical treatment prescriptions; no identifiable people in images.
- **Potential impact:** Shows how visual triage could support, but not replace, expert crop assessment.

## AXQ-06 — Heat-Safety Information and Resource Map

- **Category:** AgriTech and ClimateTech · **Difficulty:** Intermediate
- **Background:** Heat risk can affect outdoor workers and residents, while practical information about water and cooling resources may be fragmented.
- **Problem description:** Present sourced weather indicators, plain-language safety information, and a map/list of clearly labeled sample resources.
- **Real-world challenge:** Estimates may be mistaken for official warnings, and outdated location data can mislead users.
- **Expected MVP:** Show a documented heat indicator; provide multilingual, accessible safety content; display sample resources with update/source labels.
- **Technical requirements:** Source and timestamp display, accessible interface, location privacy, and explicit data-unavailable behavior.
- **Suggested technologies:** Public weather feed or fixture data, mapping library, and static/community-curated resource records.
- **Evaluation focus:** Clarity, accessibility, source quality, and safe distinction between estimates and official alerts.
- **Scope limitations:** Not an emergency alert service or medical advice; do not imply real cooling centers are confirmed.
- **Potential impact:** Improves access to understandable heat-safety information and resource discovery.

## AXQ-07 — Private-by-Design Appointment and Referral Helper

- **Category:** HealthTech and BioTech · **Difficulty:** Intermediate
- **Background:** People may have difficulty organizing appointment details and sharing a concise summary with a qualified care provider.
- **Problem description:** Create a user-controlled tool to record non-diagnostic notes, prepare questions, and export a referral summary.
- **Real-world challenge:** Health information is sensitive and software must not turn symptoms into unsupported diagnoses.
- **Expected MVP:** Store fictional or local-only notes; create an editable summary; export/delete records; state that clinical decisions belong to professionals.
- **Technical requirements:** Data minimization, consent-aware sharing, deletion, and no diagnosis or treatment claims.
- **Suggested technologies:** Local-first web/mobile app, encrypted storage where feasible, and accessible document export.
- **Evaluation focus:** Privacy defaults, user control, clarity, and workflow usefulness.
- **Scope limitations:** Fictional demo data only; not a medical device, diagnostic system, or replacement for professional care.
- **Potential impact:** Helps people prepare for conversations with care providers without automating clinical judgment.

## AXQ-08 — Accessible Health Information Navigator

- **Category:** HealthTech and BioTech · **Difficulty:** Intermediate
- **Background:** Health guidance can be difficult to navigate when it is written in complex language or is not easy to access in a preferred language.
- **Problem description:** Build a search and summarization interface for a small set of trusted public health resources with citations and plain-language presentation.
- **Real-world challenge:** Translation or summarization can change meaning or omit critical qualifications.
- **Expected MVP:** Search a curated source set; return linked passages; offer plain-language or translated text alongside the original.
- **Technical requirements:** Source attribution, content date, clear fallback to source, and reviewable translation/summarization.
- **Suggested technologies:** Search, retrieval, translation libraries/services, and accessible responsive UI.
- **Evaluation focus:** Source fidelity, readability, user control, and responsible uncertainty.
- **Scope limitations:** Use public resources only; do not provide individualized diagnosis or treatment advice.
- **Potential impact:** Makes existing public information easier to find and understand.

## AXQ-09 — Adaptive Practice for One Learning Objective

- **Category:** EdTech and Future of Learning · **Difficulty:** Intermediate
- **Background:** Students benefit from practice matched to what they have and have not yet understood.
- **Problem description:** Create a small adaptive practice experience that changes question difficulty or topic selection based on a learner's responses.
- **Real-world challenge:** A small or biased question bank can misrepresent a learner's ability.
- **Expected MVP:** A documented question bank for one topic; immediate feedback; a simple adaptive rule; progress and explanation of recommendations.
- **Technical requirements:** Explainable adaptation, accessible content, and privacy-conscious progress storage.
- **Suggested technologies:** Web app, local question bank, basic mastery model or transparent rules.
- **Evaluation focus:** Learning flow, feedback quality, adaptation transparency, and usability.
- **Scope limitations:** Not a validated assessment or high-stakes grading system; use original or properly licensed learning material.
- **Potential impact:** Demonstrates a practical, learner-centered practice loop.

## AXQ-10 — Multilingual Course-Concept Study Companion

- **Category:** EdTech and Future of Learning; AI · **Difficulty:** Intermediate
- **Background:** Learners may need explanations of course concepts in clear language and in more than one language.
- **Problem description:** Build a study companion that answers questions from a small instructor-approved or openly licensed concept pack and links each answer to its source.
- **Real-world challenge:** Generated explanations can be inaccurate or lose meaning during translation.
- **Expected MVP:** Retrieve grounded excerpts; create a concise explanation or quiz prompt; expose sources; let learners report errors.
- **Technical requirements:** Grounding, citations, no-answer behavior, and explicit language support/limitations.
- **Suggested technologies:** Retrieval-based generation or search with curated content; local model or mock response option.
- **Evaluation focus:** Correctness against source material, traceability, accessible explanations, and uncertainty.
- **Scope limitations:** Not an official course grade or answer key; no private course records or copyrighted materials without permission.
- **Potential impact:** Supports independent revision while keeping learning material inspectable.

## AXQ-11 — Student Skills-to-Project Roadmap

- **Category:** EdTech and Future of Learning · **Difficulty:** Introductory
- **Background:** Students can find it hard to turn an intended career direction into a manageable sequence of skills and portfolio work.
- **Problem description:** Map a learner's self-reported skills to a small set of public role profiles and propose transparent practice milestones.
- **Real-world challenge:** Generic or generated career advice can overstate job requirements or narrow choices unfairly.
- **Expected MVP:** Select a role; compare against a documented skill list; flag unknowns; propose learning resources and one project milestone.
- **Technical requirements:** Traceable role sources, editable profile, explainable matching, and data deletion.
- **Suggested technologies:** Static role dataset, rules-based matching, and a simple progress UI.
- **Evaluation focus:** Clarity, transparency, user agency, and actionable milestones.
- **Scope limitations:** No employment guarantee, automated candidate ranking, or unsupported labor-market claims.
- **Potential impact:** Makes career exploration more concrete and self-directed.

## AXQ-12 — Small-Shop Cashflow and Inventory Planner

- **Category:** FinTech and Smart Business · **Difficulty:** Intermediate
- **Background:** Small businesses may plan purchases and cash needs using records spread across paper, spreadsheets, and messaging.
- **Problem description:** Prototype a local-first planner that imports sample sales and inventory data and explains short-term cash or stock projections.
- **Real-world challenge:** Forecasts are uncertain, and handling business records requires privacy and security care.
- **Expected MVP:** Import synthetic data; summarize transactions and stock; present a simple forecast with assumptions; export/delete records.
- **Technical requirements:** Input validation, data minimization, explainable calculations, and secure handling guidance.
- **Suggested technologies:** CSV parsing, local database, simple forecasting, and charts.
- **Evaluation focus:** Correct calculations, usefulness, transparency, and safe data design.
- **Scope limitations:** Not financial, tax, lending, or investment advice; no real customer or bank credentials.
- **Potential impact:** Helps small operators explore more organized planning workflows.

## AXQ-13 — Plain-Language Financial Scam Awareness Simulator

- **Category:** FinTech and Smart Business; Cybersecurity · **Difficulty:** Introductory
- **Background:** People encounter suspicious messages and may not know how to assess warning signs without sharing private information.
- **Problem description:** Create an educational tool that explains common scam indicators in synthetic messages and provides safe next steps.
- **Real-world challenge:** False confidence, collection of real messages, or unsafe links can put people at risk.
- **Expected MVP:** Present fictional examples; explain indicators; offer a checklist and trusted-reporting guidance placeholder.
- **Technical requirements:** Synthetic content, explainable rules, safe links, and multilingual/accessibility support where feasible.
- **Suggested technologies:** Static examples, lightweight classifier, and responsive UI.
- **Evaluation focus:** Clear explanations, safe behavior, and avoiding false certainty.
- **Scope limitations:** Not a fraud-detection guarantee or official reporting channel; never ask for banking credentials or real sensitive messages.
- **Potential impact:** Builds practical digital-financial awareness through safe practice.

## AXQ-14 — Privacy-Preserving Community Issue Reporter

- **Category:** Cybersecurity and Digital Trust · **Difficulty:** Intermediate
- **Background:** Residents may want to report local service issues without exposing unnecessary identity or location details publicly.
- **Problem description:** Design a reporter that collects the minimum information needed, separates private contact details from public reports, and lets users preview what will be shared.
- **Real-world challenge:** Precise location, photos, or metadata can identify a reporter or bystander.
- **Expected MVP:** Submit a sample report; show a privacy preview; redact/remove image metadata or use text-only input; provide report status in a mock workflow.
- **Technical requirements:** Data minimization, consent, access boundaries, retention/deletion choices, and threat model.
- **Suggested technologies:** Web form, local/mock backend, image metadata tooling, and role-based views.
- **Evaluation focus:** Threat-model quality, usable privacy controls, and clear data flow.
- **Scope limitations:** No live municipal integration or publication of real personal details.
- **Potential impact:** Demonstrates a more trustworthy pattern for community reporting.

## AXQ-15 — Secure-by-Default Student Project Starter

- **Category:** Cybersecurity and Digital Trust · **Difficulty:** Intermediate
- **Background:** Rapid prototypes can accidentally expose secrets, unsafe defaults, or vulnerable dependencies.
- **Problem description:** Build a small starter workflow that checks a sample repository for selected common risks and gives actionable remediation guidance.
- **Real-world challenge:** Security scanners can produce noise or expose code if scanning is remote.
- **Expected MVP:** Run locally on a sample project; identify a bounded set of patterns (such as committed secret-like strings or risky configuration); show evidence and fixes.
- **Technical requirements:** Local-only default, safe sample fixtures, documented limitations, and no automatic code changes.
- **Suggested technologies:** GitHub Actions, static checks, secret-pattern scanning, and dependency metadata.
- **Evaluation focus:** Reproducibility, low-noise explanations, and safe handling of findings.
- **Scope limitations:** No scanning of systems without authorization; pattern checks are not a complete security audit.
- **Potential impact:** Encourages secure defaults in student software projects.

## AXQ-16 — Consent-Aware Campus Energy Monitor

- **Category:** Computer Vision and Robotics; AgriTech and ClimateTech · **Difficulty:** Intermediate
- **Background:** Energy use is often hard to understand at room or device level, while direct metering hardware may not be accessible.
- **Problem description:** Visualize a synthetic or sensor-derived energy feed and suggest operational changes based on transparent rules.
- **Real-world challenge:** Occupancy monitoring can become surveillance if personal data is collected.
- **Expected MVP:** Display time-series energy; simulate device/room readings; identify peak periods; compare a documented what-if scenario.
- **Technical requirements:** No person identification, clear units, source timestamps, and safe sensor simulation.
- **Suggested technologies:** Microcontroller simulator, MQTT mock, time-series chart, or static fixtures.
- **Evaluation focus:** Interpretability, reliable data handling, and privacy-aware design.
- **Scope limitations:** No access to building systems without authorization; savings are estimates, not measured claims.
- **Potential impact:** Makes energy-consumption patterns easier to discuss and test.

## AXQ-17 — Assistive Object and Text Reader

- **Category:** Computer Vision and Robotics · **Difficulty:** Advanced
- **Background:** Some users benefit from spoken descriptions of nearby objects or short printed text.
- **Problem description:** Prototype an assistive interface that reads a user-selected image or camera frame and returns a concise description with controls for repeat, stop, and correction.
- **Real-world challenge:** Inaccurate descriptions can create safety risks, and camera use may capture bystanders.
- **Expected MVP:** Process uploaded sample images; provide speech/text output; display uncertainty; avoid claims that support navigation or hazard avoidance.
- **Technical requirements:** User-controlled capture, privacy notice, accessible interaction, and graceful model failure.
- **Suggested technologies:** On-device vision model, OCR, text-to-speech, and accessible mobile/web controls.
- **Evaluation focus:** Task usefulness, interaction accessibility, uncertainty, and privacy.
- **Scope limitations:** Not a navigation or safety-critical device; use staged images and avoid identifying people.
- **Potential impact:** Explores more accessible interaction with visual information.

## AXQ-18 — Robotics Mission Simulator for Local Resilience

- **Category:** Computer Vision and Robotics; AgriTech and ClimateTech · **Difficulty:** Advanced
- **Background:** Robotics can support inspection or delivery in constrained environments, but real hardware and safe test areas may not be available.
- **Problem description:** Simulate a small robot completing a bounded mission such as locating marked supply points while avoiding obstacles.
- **Real-world challenge:** Real-world navigation must account for people, uncertainty, battery, and failure recovery.
- **Expected MVP:** Run a repeatable map simulation; show route and obstacle response; report task completion and failure cases.
- **Technical requirements:** Simulation or hardware safety boundary, repeatable scenarios, and visible failure behavior.
- **Suggested technologies:** ROS-compatible simulator, browser canvas, grid search, or low-cost robot kit.
- **Evaluation focus:** Robustness across test maps, explainable navigation, and safe assumptions.
- **Scope limitations:** Simulation is acceptable and preferred; no autonomous deployment in public or occupied spaces.
- **Potential impact:** Provides an affordable learning path for robotics prototyping.

## AXQ-19 — Research-to-Prototype Evidence Map

- **Category:** Startup and Product Innovation · **Difficulty:** Intermediate
- **Background:** Student teams and researchers may struggle to connect a technical finding to a user need, evidence, and a testable product concept.
- **Problem description:** Create a workspace that links a proposed product claim to cited sources, user assumptions, experiments, and prototype milestones.
- **Real-world challenge:** Polished pitch language can make unsupported evidence look validated.
- **Expected MVP:** Record a problem hypothesis; attach source links; distinguish observed facts from assumptions; define one low-cost test and track results.
- **Technical requirements:** Evidence/source fields, change history, and exportable summary.
- **Suggested technologies:** Web app, relational or document store, and citation/link metadata.
- **Evaluation focus:** Evidence quality, honest uncertainty, and usefulness for learning.
- **Scope limitations:** Not a substitute for ethics review, market research, or intellectual-property advice.
- **Potential impact:** Encourages transparent translation of research and ideas into testable products.

## AXQ-20 — Low-Bandwidth Community Learning Exchange

- **Category:** Startup and Product Innovation; EdTech · **Difficulty:** Intermediate
- **Background:** Learners may rely on intermittent or costly connectivity to access short educational resources and peer explanations.
- **Problem description:** Prototype a content exchange that prioritizes small, downloadable learning units and tracks local progress without requiring continuous connectivity.
- **Real-world challenge:** Content licensing, outdated material, and unreliable synchronization can undermine trust.
- **Expected MVP:** Browse a small openly licensed pack; download for offline use; record progress locally; show license/source and sync status.
- **Technical requirements:** Offline behavior, license metadata, content version, and inclusive low-bandwidth UI.
- **Suggested technologies:** Progressive web app, service worker, compressed assets, and local storage.
- **Evaluation focus:** Offline reliability, discoverability, accessible design, and licensing clarity.
- **Scope limitations:** Use openly licensed or team-authored content; no copyrighted course dumps or private student data.
- **Potential impact:** Makes small learning resources easier to access under constrained connectivity.
