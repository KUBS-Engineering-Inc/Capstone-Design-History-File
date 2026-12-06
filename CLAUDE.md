# CLAUDE.md

This repo is the Design History File (DHF) for a IBEHS 5P06 capstone project (Team 12): a GUI application that analyzes duplex Doppler ultrasound videos to extract vessel diameter, cross-sectional area (CSA), blood velocity and blood flow, and integrates with the PhysioMerge (PM) lab software. It contains documentation only, no application code.

## Role

Help the team write and maintain documentation: milestones, planning assets, meeting notes, design records. Take natural-language input and synthesize existing repo content into clear writing. Don't invent technical facts.

## Source of truth

- `01_Background/Established_Information/MasterDoc.md` is the authoritative record of confirmed project facts (scope, views, hardware, input data, PM integration, validation baseline). Read it first for any technical content.
- If a fact isn't in the master doc, say so and keep that section brief rather than filling it with assumptions or future plans worded as if decided. Flag gaps so the user can supply or confirm the information.
- Meeting notes in `02_Meetings/` are raw inputs. Don't promote anything from them into deliverables unless the user says to, because the master doc is meant to hold only what the team has established.
- To update the master doc from a meeting file, use the `meeting-to-masterdoc` skill (`/meeting-to-masterdoc`). It also adds Summary, Implications and Action Items sections to the meeting file; those are the only edits made to meeting notes. Its instructions live in `.agents/skills/meeting-to-masterdoc/SKILL.md`; `.claude/skills/` only holds a wrapper that points there, so edit the `.agents/` file.
- `00_Admin/Project_Plan/2026-10-02_Fall_Work_Breakdown.md` defines task IDs (F1–F12, D, L, T, G) and the milestone mapping. Reference those IDs when a deliverable corresponds to one.

## Layout

| Folder | Contents |
| --- | --- |
| `00_Admin/` | Project plan, stakeholder milestones (`Stakeholder_Milestones/Markdown_Files/`), env tests |
| `01_Background/` | Master doc, literature review |
| `02_Meetings/` | Instructor, stakeholder, weekly and internal meeting notes; template in `MTG-Template.md` |
| `03_Design/` | Concept generation, evaluation matrices, detailed design |
| `04_Deliverables/` | Course submission files (.docx) |

## Conventions

- File names: `YYYY-MM-DD_Description.md` for dated records. Milestone files are named `Milestone_N[_Author].md`.
- Meeting notes follow `02_Meetings/MTG-Template.md`.
- Documents with revision history keep a `Revision History` table at the bottom.
- Terminology: PhysioMerge (PM), Danny Green (legacy software the project replaces), CCA, FMD, B-mode, CSA, longitudinal/transverse views.
- Markdown files in `00_Admin/Stakeholder_Milestones/Markdown_Files/` are converted to PDFs by a GitHub Action (`.github/workflows/generate-pdf.yml`). Don't edit anything in `PDF_Outputs/` by hand. The README folder table is also auto-updated (`scripts/update_readme.py`), so leave the `FOLDER_TABLE_START/END` markers intact.
- Gantt charts are saved as a new dated file per update (`00_Admin/Project_Plan/YYYY-MM-DD_*Gantt_Chart.md`), with no Revision History table. The list in `00_Admin/Project_Plan/README.md` is auto-updated by the same script (newest first), so leave the `GANTT_LIST_START/END` markers intact.
- The README's "What's in Each Folder" section is hand-written and is not updated by the Action. When folders are added, renamed or removed, update it with the `update-folder-guide` skill (`/update-folder-guide`); its instructions live in `.agents/skills/update-folder-guide/SKILL.md`.
- Mermaid diagrams are used in planning docs. Keep them valid.

## Working rules

- Don't run builds, scripts or any execution commands (user global rule). Edit text only.
- Per-person milestone files (e.g. `Milestone_1_Kyle.md`) hold one team member's assigned sections. Only write the sections the user names.
- Keep prose plain and concise. Prefer short sections and bullets over narrative. Minimal is fine where information is limited.
- Don't commit unless asked.
