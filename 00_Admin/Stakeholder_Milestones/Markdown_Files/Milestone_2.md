# Milestone 2: Research & Design Planning

**Due:** 2026-11-06

**Lead:** Kyle

## Purpose

Complete and compile research from Milestone 1 into specific design tasks. Refine the design plan with stakeholder feedback, define the design outputs and a stage-based timeline, and divide responsibilities. Identify any materials or resources needed for prototyping and later development.

## Milestone Deliverables

### Segmentation & Test Harness

- Compare segmentation methods.
- Test fixed-region segmentation on the test dataset.
- Design a general-purpose test harness.

### Throwaway Tests for High-Risk Algorithms

Use small, separate proof-of-concept tests to evaluate uncertain algorithms on the team's recordings. These tests are for learning and design decisions; successful approaches proceed to prototypes in Milestone 3.

The tests cover display-window segmentation, OCR of depth and velocity scales, Doppler waveform extraction, ECG separation and R-peak detection, timeline tracking, longitudinal diameter measurement, and transverse vessel detection.

### UI

- Define UI states (process, edit, pause, cancel, undo).
- Wireframe the UI and begin the Figma overlay.

Iteration 1 is documented in [UI Flow Diagram Iteration 1 - Notes](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Flow_Iteration1_Feedback.md), with the corresponding [UI flow diagram](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Flow_Iteration1.png). The notes capture stakeholder feedback on the general flow, clarify that manual edits adjust the search-area bounding box rather than vessel walls, and list follow-up design actions.

## Throwaway Test Design Decisions

The high-risk algorithm tests and their current design decisions are summarized in [Throwaway Tests: Design Decisions](../../../03_Design/02_Design_Decisions/01_Throwaway_Tests/2026-11-16_Throwaway_Tests_Design_Decisions.md). The summary records the tested approaches, alternatives considered, results, limitations, and open questions. The complete test code and per-test reasoning are in the `README.md` files for each module in the [Capstone-Throwaway-Tests repository](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests).

The summary's key decisions include identifying the display layout with OCR before cropping, restricting scale OCR to fixed per-layout regions, extracting the Doppler envelope as the uppermost detected pixel per column, using a green-dominance mask for ECG, anchoring diameter search at the Doppler cursor, and scoring thresholded contours for circular vessel candidates.

