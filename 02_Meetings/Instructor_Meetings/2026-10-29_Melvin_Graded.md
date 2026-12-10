# Melvin Feedback

First graded meeting with software TA

**Date:** 2026-10-29

---

## Summary

- Melvin said the requirements use vague terms and should define measurable, testable criteria, including pass/fail thresholds for key requirements.
- He asked whether the team had identified the riskiest parts and clarified the processing steps, and encouraged more technical detail.
- He suggested comparing one or two design options and documenting the selection, rationale, and fallback.
- He hoped all team members would present at a future meeting.

## Implications

**M2: Research & Design Planning** includes developing design plans and testing high-risk algorithms. Melvin’s feedback led to revisions planned for Progress Report 2: make requirements quantifiable and verifiable, add technical detail and a high-level timeline to concept development, clarify the preliminary design configuration and testing plan, and shorten the preliminary risk section. The notes do not identify changes to the M2 deliverables. The team updated Progress Report 2 in response: the resubmission (2026-11-12) gives every requirement numeric pass/fail verification criteria.

## Action Items

PR2R = [`5P06_Team12_ProgressReport2_Resubmission.pdf`](../../04_Deliverables/5P06_Team12_ProgressReport2_Resubmission.pdf), resubmitted 2026-11-12. The original submission is [`5P06_Team12_ProgressReport2.pdf`](../../04_Deliverables/5P06_Team12_ProgressReport2.pdf). The TA's rubric feedback on PR2 and the response to it are in [`2026-12-04_PR2_Feedback.md`](../../04_Deliverables/2026-12-04_PR2_Feedback.md).

| Person | Action Item | Status | Outcome |
| --- | --- | --- | --- |
| Baoze | Update Progress Report 2 requirements so each has quantifiable and verifiable numbers. | Done | Updated the progress report to include numbers. PR2R Appendix A: every requirement now has a Verification list with numeric pass/fail criteria (e.g. F.1.7 correct target on ≥ 99% of annotated frames; NF.7.2 median of 10 cold launches ≤ 5 s). |
| Baoze | Email Melvin the DHF repository link, highlighting where Milestones 1 and 2 are and explaining their purpose. | Not recorded | — |
| Baoze | Book future meetings with Melvin. | Done | Met Melvin on [2026-11-12](2026-11-12_Melvin.md) and [2026-11-26](2026-11-26_Melvin_Graded.md). |
| Kyle | Shorten the preliminary risk section in Progress Report 2. | Done | PR2R Preliminary Risk Analysis: health and safety cut to the ultrasound gel allergy risk; the standards list moved to Appendix C, Table C1; the ethics section trimmed. |
| Ursula | Work on M2: Research & Design Planning | Not recorded | — |
| Seaya | Add technical considerations and a very high-level timeline overview to the concept development section of Progress Report 2. | Done | PR2R Concept Generation and Feasibility Analysis: names the approaches ruled out (YOLO object detection, temporal variance) in favour of contour-based window segmentation, and adds the fall timeline (October inputs, November throwaway tests and wireframes, December POC; Appendix B, Figure B1). |
| Seaya | Add specifics to the preliminary design configuration and testing sections, including exactly what will be tested and how. | Done | PR2R Preliminary Design Configuration and Testing: describes the lumen extractor throwaway test (darkness-threshold sweep around the Doppler cursor) and the test harness comparing outputs to Danny Green or technician measurements (Appendix B, Figure B3). |

## Notes

- seaya describes our project
- Flagging that we've used vague terminology in our requirements, they need to be testable.
  - can't just say we'll "handle" something, must define what accurate means, etc.
  - Want a pass/fail threshold for key requirements, like "in at least x% of y"
- A design assignment is what Melvin marks, but for several milestones of our project, diff people from diff directions will mark them
- he asks if we've thought about riskiest parts, what are the processing steps, wants more technicality in what we've been thinking of
- Would be good if we can pick 1 or 2 and compare options together to say what we'll pick at the end, why, and what we'll fall back on if it doesn't work
  - can be tested or can simply describe in a few paragraphs, like "this is what our stakeholder preferred for x reasons" so that we have proper notes on what we're picking and why
- Was hoping that all members would present, says we can do that next time.
