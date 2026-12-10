# Milestone 4: Final Design State & Implementation Plan

**Created:** 2026-12-10

## Project Summary

This project is designing a standalone image-processing application that analyzes Terason ultrasound recordings and returns vascular measurements for use by PhysioMerge (PM). The current scope is longitudinal vessel diameter, transverse vessel cross-sectional area (CSA), and Doppler mean and maximum velocity, with a graphical interface for reviewing and correcting where measurements are taken. The semester produced feasibility tests and design decisions rather than a complete, validated product. The algorithms described below are throwaway tests: useful evidence about feasible approaches, with limitations that must be addressed in implementation and validation.

The throwaway modules and their READMEs are in the [Capstone-Throwaway-Tests repository](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests). The latest project status notes that frame-to-frame diameter and CSA tracking and an overlay prototype on FMD video were not completed this semester.

## Current Feature Design

### Segment Display Windows

**Purpose.** Identify B-mode and lower spectral Doppler or M-mode windows in each ultrasound frame, and provide B-mode depth scale information for later measurements.

**Current approach.** The [`segment_windows` throwaway test](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests/tree/main/modules/segment_windows) uses OCR on the footer to classify the display mode, configured coordinates for stable regions, and contour detection to find the variable horizontal bounds of the B-mode window. It derives centimeters per pixel from the OCR-read depth and the known depth-tick positions. The module writes window coordinates and scale to `windows.csv`; downstream stages crop the original frames using those coordinates.

**What the test established and what remains.** This combined approach was feasible on the sample layout and avoids saving a separate crop for every frame. It assumes the configured 1024 × 768 Terason layout and legible footer/depth text. The scale calculation still needs validation against known measurements. OCR is currently repeated per frame; reading mode and depth once per unchanged layout stretch could be explored for long recordings.

### Longitudinal Vessel Diameter

**Purpose.** Estimate the vessel's lumen width across a longitudinal view, measured perpendicular to its long axis.

**Current approach.** The [`measure_diameter` throwaway test](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests/tree/main/modules/measure_diameter) detects the green Doppler cursor, fits its beam and insonation lines, and uses their intersection as an anchor for a local search. It sweeps intensity thresholds for dark lumen candidates containing that anchor, then measures the candidate cross-section perpendicular to its principal axis. Where the B-mode scale is available, it converts pixel width to centimeters.

**What the test established and what remains.** Searching for the lumen from a cursor anchor was more promising than detecting continuous vessel walls across the image, which were unreliable in variable ultrasound imagery. The threshold sweep exposes candidate differences but does not establish which threshold is accurate. The current widths are not validated physical diameters; the OCR-derived scale is also unvalidated. More representative recordings, a defined error metric and comparison of lumen versus wall detection are needed. Tracking diameter over frames remains future work. The team also decided that the user should be able to adjust the ROI around the cursor anchor when the search area is misplaced (see [DL-109](../../../00_Admin/Decision_Log.md#dl-109)).

### Transverse Vessel Detection and CSA

**Purpose.** Find a vessel lumen in transverse B-mode and estimate its cross-sectional area.

**Current approach.** The [`detect_circular_vessels` throwaway test](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests/tree/main/modules/detect_circular_vessels) removes colour overlays, searches across a sweep of darkness thresholds, scores plausible contours using shape and wall-ring contrast, and keeps the strongest candidate. The contour area is the current pixel-area estimate; conversion requires the B-mode depth scale.

**What the test established and what remains.** On the sample frames, the contour approach outlined the lumen more faithfully than Hough circles, which included the bright wall and failed the lumen checks on the comparison set. The transverse artery scored 0.84; a longitudinal frame also produced a small false candidate at 0.61. The outline tends to sit inside the true wall, so area can be low, and round dark structures in longitudinal views can pass. Results are not validated physical CSA. The proposed reference is a phantom with known dimensions, which the team still needs to obtain (see [DL-112](../../../00_Admin/Decision_Log.md#dl-112)). CSA tracking across frames also remains future work.

### Doppler Waveform and Mean Velocity

**Purpose.** Extract the spectral Doppler signal and estimate mean and maximum velocity for later flow calculation.

**Current approach.** The [`doppler_waveform` throwaway work](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests/tree/main/modules/doppler_waveform) thresholds the grayscale Doppler region, removes small speckles, and tracks waveform pixels by column. The original uppermost-pixel maximum trace was revised after feedback: mean velocity, and therefore flow, now uses the intensity-weighted mean row, where brighter pixels contribute more. Maximum velocity is retained as a separate output. Short internal gaps can be interpolated; longer and edge gaps remain missing. The selected mean-velocity decision is recorded in [DL-110](../../../00_Admin/Decision_Log.md#dl-110).

**What the tests established and what remains.** In a cross-check against FloWave.US on two clean sample images, the weighted mean differed by −1.8% and +0.5%; max-envelope divided by two was 36–42% low in the comparison recorded in DL-110. Bad-signal images had much larger differences (36–50%), so more varied data and validation are needed. The comparison code and FloWave.US cross-check were on unmerged branches according to the Decision Log. Do not treat the cross-check as broad validation.

## UI Designs

The team produced UI wireframes through Iteration 2. The Iteration 2 flow diagram is currently available in [the UI design folder](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Flow_Iteration2.png). It has also been added below:
![UI Flow Iteration 2](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Flow_Iteration2.png)

This iteration is what guided the first GUI wireframes:
![UI Wireframe Iteration 1](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Wireframe_Iteration1.png)



The designs incorporate the idea that users correct the search location/ROI and review flagged cases; they do not assume manual drawing of vessel walls. A full overlay prototype on FMD video was not completed this semester.

## Extensions and Further Exploration

These capabilities extend the core measurement workflow and should be treated as future work unless otherwise stated.

- **Angle between the Doppler insonation line and vessel wall.** The diameter throwaway test fits the cursor's insonation line and the lumen's principal axis (PCA), so it provides ingredients for estimating their relative angle. The current test measures a candidate cross-section perpendicular to the lumen axis; it does not yet establish a robust angle-correction method on representative recordings. This needs additional data and validation before use as a reliable measurement.
- **ECG trace and R-peak extraction.** The [`ecg` throwaway test](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests/tree/main/modules/ecg) detects green pixels in a fixed ECG region, tracks the trace by column, and finds image-based R-peak candidates with filtering and peak constraints. This supports feasibility for rendered ECG extraction, but it is not clinically validated. Its two-peak acceptance safeguard is defined in configuration but not enforced, and the output remains in image coordinates without time calibration.
- **Longitudinal diameter and transverse CSA tracking.** Both measurement modules currently work per image/frame. Tracking vessel identity and measurements over time, including movement and physiological change, remains uncompleted.
- **Robustness and validation.** Expand test recordings to cover the cases listed in [Milestone 3](Milestone_3.md#data-cases-to-collect), establish measurement ground truth and error metrics, and validate scale conversion and detection limits.
- **Additional processing ideas.** ECG-derived timing and Doppler waveform morphology could support cardiac-cycle metrics. DICOM input and broader protocol coverage are possible later extensions; current input scope is Camtasia MP4 (see [DL-093](../../../00_Admin/Decision_Log.md#dl-093)).

## PhysioMerge Integration

The intended integration is for PM to invoke our analysis as a standalone, command-driven tool. It would pass an ultrasound video to our code, run it from its own proxy folder, and ingest our output CSV through a PM reader. The CSV is the agreed direction; the exact schema and invocation details still need to be finalized.

The team is currently waiting for direct access permissions for the PhysioMerge source code. Discussions with Taha provided enough information to assess the basic workflow and feasibility: PM is command-driven, and a "proxy" folder can call our program and read its CSV output. This is a design understanding based on those discussions, not a completed integration or code-level verification. The existing [PhysioMerge integration specification in Milestone 1](Milestone_1.md#physiomerge-integration-spec) records the division of responsibility and remaining interface questions.

## Semester-End Open Work

- Validate depth and velocity scale conversion against known values.
- Establish ground truth and error metrics for diameter and CSA; obtain the planned CSA phantom.
- Test the algorithms on more recordings and on the edge cases identified for the dataset.
- Track diameter and CSA across frames and validate time-aligned measurements.
- Complete Doppler metric design and integration details; confirm the state of weighted-mean and maximum outputs in the shared code.
- Add the Iteration 2 wireframe images manually and develop/test the FMD overlay prototype.
- Finalize the CSV schema, command invocation and PM reader/integration path with the available PhysioMerge access.
