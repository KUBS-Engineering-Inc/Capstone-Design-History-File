# Design History File (DHF)

**IBEHS 5P06 Capstone Project**

## Purpose

This Design History File is the authoritative record of our engineering design process. It allows an informed reader to understand how the project evolved, why decisions were made, and how the current design could be reproduced or continued.

## How to Use This DHF

1. Start with [`03_Design/03_Design_Review/Current_Design_State.md`](03_Design/03_Design_Review/Current_Design_State.md) for where the design stands, recent changes, open questions and next steps.
2. See [`00_Admin/Project_Plan/Gantt_Chart.md`](00_Admin/Project_Plan/Gantt_Chart.md) for the current schedule.
3. Use [`00_Admin/Decision_Log.md`](00_Admin/Decision_Log.md) to trace important decisions to their evidence. An interactive version is [here](https://kubs-engineering-inc.github.io/Capstone-Design-History-File/decision_log_graph.html).
4. Check [`00_Admin/Iteration_Log.md`](00_Admin/Iteration_Log.md) for the project iteration history.
5. See [`00_Admin/Team_Roles_and_Leadership.md`](00_Admin/Team_Roles_and_Leadership.md) for role assignments.

## Folder Structure

<!-- FOLDER_TABLE_START -->
| Folder | Contents |
|--------|----------|
| `.agents/` | Project documentation and files |
| `.claude/` | Project documentation and files |
| `00_Admin/` | Team roles, responsibilities, Gantt chart, project plan |
| `01_Background/` | Literature reviews, stakeholder communications, standards & regulations |
| `02_Meetings/` | Meeting agendas, minutes, action items |
| `03_Design/` | Concept generation, evaluation matrices, detailed design |
| `04_Deliverables/` | Project documentation and files |
<!-- FOLDER_TABLE_END -->

## What's in Each Folder

- **`00_Admin/`**: project management.
  - `Project_Plan/`: `Gantt_Chart.md` points to the current schedule; dated charts preserve schedule history, and the fall work breakdown defines task IDs (F, D, L, T, G) and milestone mapping.
  - `Stakeholder_Milestones/`: milestone plans as Markdown (`Markdown_Files/`) and the PDFs generated from them (`PDF_Outputs/`, built automatically, don't edit).
  - `Env_Testing/`: environment tests.
  - `Decision_Log.md`: project decisions and their evidence; an interactive version is linked above.
  - `Iteration_Log.md`: project iteration history.
  - `ToolsInstallationGuide.md`: tools and packages to install.
  - `Team_Roles_and_Leadership.md`: role allocation, milestone leads, how roles shifted and how coordination was handled.
- **`01_Background/`**: project facts and research.
  - `Established_Information/MasterDoc.md`: the authoritative record of confirmed project facts. Read this first.
  - `Literature_Review/`: background research.
- **`02_Meetings/`**: meeting notes, using `MTG-Template.md`.
  - `Instructor_Meetings/`, `Stakeholder_Meetings/`, `Weekly_Meetings/`, `Internal_Meetings/`.
- **`03_Design/`**: design work.
  - `01_Concept_Generation/`: brainstorming and milestone planning.
  - `02_Design_Decisions/`: design decisions and their reasoning; `01_Throwaway_Tests/` summarizes the throwaway tests.
  - `02_Design_Decisions/02_UI_Designs/`: UI flow and wireframe iterations with feedback.
  - `03_Design_Review/`: `Current_Design_State.md`, the design review discussion document (current design, open questions, next steps), updated before each instructor meeting.
- **`04_Deliverables/`**: course submissions (team charter, approval form, disciplinary focus justification, progress reports, POC demo deck) and graded feedback records (e.g. `2026-12-04_PR2_Feedback.md`).
- **`scripts/`**: helper scripts used by the GitHub Actions (e.g. updating the folder table above).
- **`.agents/`, `.claude/`**: instructions for AI assistants working in this repo.

## Related Repositories

- [**Capstone-Throwaway-Tests**](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests): the throwaway test code. One module per test (frame extraction, window segmentation, scale OCR, Doppler waveform, ECG, perpendicular diameter, circular vessel detection), each with a README covering how to run it, what it does and its design decisions, plus a test harness that runs the modules as a pipeline and compares runs.

## File Naming Convention

Use the format: `YYYY-MM-DD_Description.md`

Examples:
- `2026-09-15_Meeting_Minutes.md`
- `DEC-001_Concept_Selection.md`
- `TEST-001_Initial_Test_Procedure.md`

## Revision History

| Date | Version | Changes |
|------|---------|---------|
| 2026-09-14 | 1.0 | Initial DHF structure created |
| 2026-11-16 | 1.1 | Added folder contents and related repositories sections |
| 2026-12-09 | 1.2 | Updated project schedule and administration references |
| 2026-12-10 | 1.3 | Updated folder contents section, pointed to the current design state and linked each How to Use file |
