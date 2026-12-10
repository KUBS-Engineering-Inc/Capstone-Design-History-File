# Current Design State

**Last updated:** 2026-12-10

This is the Design Review discussion document: where the design stands, what changed recently, what's still open and what comes next. It is updated before each instructor meeting. Confirmed project facts are in the [Master Doc](../../01_Background/Established_Information/MasterDoc.md); decisions and their evidence are in the [Decision Log](../../00_Admin/Decision_Log.md) (DL-xxx below).

## Summary

- **Stage:** end of fall design. Every core measurement has a throwaway test showing it is feasible. None is validated or built into the application yet.
- **Scope:** perpendicular diameter (longitudinal), CSA (transverse), Doppler velocity and volumetric flow, with a GUI for reviewing and correcting where measurements are taken, returned to PhysioMerge (PM) as a CSV.
- **Settled:** the measurement approach for each component, the velocity method, the UI flow, how the user corrects results, and the output format direction.
- **Not settled:** accuracy (no ground truth yet), tracking across frames, the exact CSV schema and PM call, and behaviour when the Doppler cursor is missing.
- The design was presented at the Proof of Concept demo on 2026-12-03. Changes since then are listed [below](#recent-changes).

## System Overview

```mermaid
flowchart LR
    A[MP4 video] --> B[Frame extraction]
    B --> C[Window segmentation<br/>and scale reading]
    C --> D[Diameter<br/>longitudinal]
    C --> E[CSA<br/>transverse]
    C --> F[Doppler velocity]
    C -.-> G[ECG<br/>extension]
    D --> H["Flow = mean velocity × area"]
    F --> H
    E --> I[GUI review<br/>ROI correction and flags]
    H --> I
    I --> J[CSV output]
    J --> K[PhysioMerge reader]
```

## Components

**Status:** *Tested* = throwaway test shows feasibility; *Designed* = design agreed, nothing built; *Not started*; *Blocked*.

| Component | Current design | Status | Main open issue | Decisions |
| --- | --- | --- | --- | --- |
| Input and frames | Camtasia MP4 read with OpenCV. Frame time = frame index ÷ frame rate. | Tested | Not confirmed that the Doppler sweep matches frame time. | [DL-063](../../00_Admin/Decision_Log.md#dl-063), [DL-064](../../00_Admin/Decision_Log.md#dl-064) |
| Window segmentation and scales | OCR on the footer identifies the display mode; fixed regions on a 1024 × 768 layout, with contours for the B-mode bounds. Depth scale from the OCR'd depth readout; velocity scale from OCR'd tick labels and a linear fit. | Tested | Depends on one screen layout. Scale conversion not checked against known values. | [DL-067](../../00_Admin/Decision_Log.md#dl-067), [DL-074](../../00_Admin/Decision_Log.md#dl-074), [DL-100](../../00_Admin/Decision_Log.md#dl-100) |
| Diameter | Start from the Doppler cursor anchor, sweep darkness thresholds for the lumen, and measure perpendicular to the lumen axis. The user moves the ROI when the search is in the wrong place; default ROI size will be set in settings. | Tested | Which threshold is accurate; no fallback when the cursor is off or the subject moves; no tracking across frames. | [DL-079](../../00_Admin/Decision_Log.md#dl-079), [DL-094](../../00_Admin/Decision_Log.md#dl-094), [DL-109](../../00_Admin/Decision_Log.md#dl-109) |
| CSA | Sweep thresholds for dark, round regions and score them on shape and bright-wall contrast. Outlined the lumen better than Hough circles. | Tested | Can't tell if a frame is transverse or if it found the right vessel. Outline sits inside the wall, so area may read low. No tracking across frames. | [DL-112](../../00_Admin/Decision_Log.md#dl-112) |
| Doppler velocity | Intensity-weighted mean for mean velocity and flow; max velocity also reported. Weighted mean was within −1.8% and +0.5% of FloWave.US on two clean images. | Tested | Bad-signal images differed by 36–50%. Max envelope and the FloWave.US check are on unmerged branches. | [DL-110](../../00_Admin/Decision_Log.md#dl-110) |
| Flow | Mean velocity × vessel area, time-aligned per sample rather than averaged first. | Not started | Needs diameter tracked across frames. | Master Doc 2.3 |
| ECG (extension) | Green-pixel trace in a fixed region; R-peaks found in each unbroken segment. | Tested | Not time-calibrated; extension only. | [DL-099](../../00_Admin/Decision_Log.md#dl-099) |
| GUI | Local Python app (Dear PyGui is the top choice). Flow: Upload & Setup → Processing → Review Workspace (Select ROI, Manual Override) → Export Ready, with auto-export or review mode. The user corrects the ROI, not the walls, and is shown fixable cases (e.g. two vessels in view). | Designed | Overlay prototype on FMD video not built. | [DL-102](../../00_Admin/Decision_Log.md#dl-102), [DL-103](../../00_Admin/Decision_Log.md#dl-103), [DL-105](../../00_Admin/Decision_Log.md#dl-105), [DL-111](../../00_Admin/Decision_Log.md#dl-111) |
| Output and PM | PM calls our software. It returns a CSV in Danny Green's structure (metadata, header, data) with timestamp, frame, diameter, area, mean and max velocity, read by a new PM reader. Bad data isn't flagged in the CSV. | Blocked | Waiting on PM code access; exact schema and call not defined. | [DL-095](../../00_Admin/Decision_Log.md#dl-095), [DL-096](../../00_Admin/Decision_Log.md#dl-096), [DL-104](../../00_Admin/Decision_Log.md#dl-104) |

Code and READMEs are in [Capstone-Throwaway-Tests](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests). Method details and results are in [Milestone 4](../../00_Admin/Stakeholder_Milestones/Markdown_Files/Milestone_4.md) and the [throwaway test design decisions](../02_Design_Decisions/01_Throwaway_Tests/2026-11-16_Throwaway_Tests_Design_Decisions.md). UI designs are in [`02_UI_Designs/`](../02_Design_Decisions/02_UI_Designs/).

## Validation and Ground Truth

| Measurement | Planned reference | Status |
| --- | --- | --- |
| Diameter | Danny Green software | Not yet compared |
| CSA | Phantom with known dimensions | Taha asked about access (2026-12-07); if none is available, the team will make its own with Leela |
| Velocity | FloWave.US weighted mean | Two clean images checked; not broad validation |
| Scales | Known values | Not yet checked |

- The test harness runs the modules together as a pipeline and compares runs.
- Only Taha operates the ultrasound for now; operator variability doesn't affect our measurements.
- **Risks:** test data comes only from team members (small, narrow sample); ultrasound video is personal health information.

## Recent Changes

Since the POC demo (2026-12-03):

| Date | Change | Decision |
| --- | --- | --- |
| 2026-12-03 | Default ROI width and height will be configurable in settings (future). | [DL-109](../../00_Admin/Decision_Log.md#dl-109) |
| 2026-12-07 | Intensity-weighted mean used for flow; max still reported. | [DL-110](../../00_Admin/Decision_Log.md#dl-110) |
| 2026-12-07 | Flag cases the user can fix during processing; don't flag values that can't be fixed. | [DL-111](../../00_Admin/Decision_Log.md#dl-111) |
| 2026-12-07 | Phantom with known dimensions chosen as the CSA ground truth. | [DL-112](../../00_Admin/Decision_Log.md#dl-112) |

## Open Questions

1. Can we get a phantom, or do we need to make one?
2. Which lumen threshold gives accurate boundaries, and how do we pick it per recording?
3. What should happen when the Doppler cursor is missing or the subject moves?
4. Which of our design inputs are uncertain or conflict with each other? What are the UI/UX risks? (From [PR2 feedback](../../04_Deliverables/2026-12-04_PR2_Feedback.md).)
5. Do clinics use other ultrasound machines or layouts? (Unassigned.)
6. Some requirements and code lag behind recent decisions; see [Gaps and Conflicts](../../00_Admin/Decision_Log.md#gaps-and-conflicts).

## Next Steps

**Validation**
- Annotate recordings and measure each method's accuracy on new data.
- Tune and validate thresholds and error handling.
- Check scale conversion against known values; compare diameter against Danny Green.

**Better ground truth**
- Get a phantom for CSA, or make one with Leela.
- Collect more recordings covering the edge cases in [Milestone 3](../../00_Admin/Stakeholder_Milestones/Markdown_Files/Milestone_3.md#data-cases-to-collect).

**Addressing feedback**
- PR2: identify uncertain and conflicting inputs; analyze UI/UX risks.
- Dr. McDonald (POC demo): show how the ultrasound is specific to the common carotid, so people understand what they're looking at.
- Progress Report 3, due 2026-12-11.

**Build (winter)**
- Track diameter and CSA across frames, then compute flow.
- Build the GUI and the full processing pipeline.
- Finalize the CSV schema and PM call once PM code access is granted.

## Revision History

| Date | Version | Changes |
| --- | --- | --- |
| 2026-12-10 | 1.0 | First version, from the 2026-12-03 POC demo, Milestone 4 and decisions made since |
