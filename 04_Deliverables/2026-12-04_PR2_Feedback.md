# Progress Report 2: Feedback and Response

**Deliverable:** Progress Report 2 – Design Inputs (M1)
**Graded by:** IBEHS TA (rubric). Separate from Melvin's feedback at the [2026-10-29 graded meeting](../02_Meetings/Instructor_Meetings/2026-10-29_Melvin_Graded.md).
**Final result (2026-12-04):** Pass. Rubric 15 / 20. Overall feedback: "feedback addressed".

## Submissions

| Date | File | Notes |
| --- | --- | --- |
| 2026-10-23 | Notes PDF | Uploaded on the due date; not the report. |
| 2026-10-25 | [`5P06_Team12_ProgressReport2.pdf`](5P06_Team12_ProgressReport2.pdf) | Original report. 1 day late. |
| 2026-11-12 | [`5P06_Team12_ProgressReport2_Resubmission.pdf`](5P06_Team12_ProgressReport2_Resubmission.pdf) | Revised after the rubric feedback and Melvin's feedback. |

The schedule (returned, revision, resubmitted) is in [`2026-12-05_Gantt_Chart.md`](../00_Admin/Project_Plan/2026-12-05_Gantt_Chart.md) under Course Feedback.

## Rubric Feedback

The comments refer to the original report (e.g. the traceability table and page length, both changed in the resubmission).

| Criterion | Score | TA comment |
| --- | --- | --- |
| Updated problem framing | 3 / 4 | No significant changes; the original needs statement is good to move forward with. |
| Design inputs and traceability | 3 / 4 | Well done using a table to show traceability and priority. Are there points of uncertainty in these inputs? Do any inputs conflict? |
| Concept development and preliminary analysis | 3 / 4 | Add detail on the concept generation process. How will feasibility be validated? What analysis is being done, and what questions does it answer? Was the supervisor consulted on the design process? How can ideas be ruled out without building a prototype? |
| Preliminary risk and compliance scan | 3 / 4 | Are there UI/UX risks (e.g. could the UI design affect user compliance)? Good point about the diversity of the dataset. |
| Written communication and evidence | 3 / 4 | Over the page limit; make the writing more concise. |

## How Feedback Was Addressed

Section names refer to the resubmission.

| Feedback | Status | Response |
| --- | --- | --- |
| Uncertainty in inputs; conflicting inputs | Not addressed | Not covered in the resubmission. Known conflicts since then are listed in the [Decision Log](../00_Admin/Decision_Log.md#gaps-and-conflicts). |
| How will feasibility be validated? | Addressed | Concept Generation and Feasibility Analysis: feasibility validated through discussion, research and throwaway testing. |
| What analysis, and what questions does it answer? | Partly | Preliminary Design Configuration and Testing: lumen extractor threshold sweep as an example, and the test harness against a ground truth (Appendix B, Figure B3). |
| Was the supervisor consulted? | Addressed | Concept Generation and Feasibility Analysis: design refined through bi-weekly stakeholder consultations with Taha. |
| Ruling out ideas without a prototype | Addressed | Concept Generation and Feasibility Analysis: YOLO object detection and temporal variance ruled out analytically, in favour of contour-based window segmentation. |
| UI/UX risks | Weakly | Ethical Concerns: one line stating UI/UX concerns are minimal. No UI/UX risk analysis. |
| Over the page limit | Addressed | Body cut from 9 pages to about 4; requirements, figures and standards moved to appendices. |

## Open Items

- Identify uncertain and conflicting design inputs.
- Analyze UI/UX risks, including how the UI could affect user compliance.

## Revision History

| Date | Version | Changes |
| --- | --- | --- |
| 2026-12-10 | 1.0 | Recorded the PR2 rubric feedback and how the resubmission addressed it |
