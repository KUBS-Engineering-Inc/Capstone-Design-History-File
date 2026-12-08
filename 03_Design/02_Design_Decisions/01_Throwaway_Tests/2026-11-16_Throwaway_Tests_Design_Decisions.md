# Throwaway Tests: Design Decisions

**Date:** 2026-11-16

**Source:** module READMEs in [Capstone-Throwaway-Tests](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests) (`modules/<module>/README.md`)

> **Full details are in the related repository.** The throwaway test code and each test's complete design decisions live in [Capstone-Throwaway-Tests](https://github.com/KUBS-Engineering-Inc/Capstone-Throwaway-Tests), in each module's `README.md` (Design Decision section). This document is a summary; read the module READMEs for the full reasoning and instructions for running each test.

---

## Why Throwaway Tests

In Milestone 2, the highest-risk algorithms were tested first with throwaway code so that problems requiring a design change would be found in fall rather than winter ([Fall Work Breakdown](../../../00_Admin/Project_Plan/2026-10-02_Fall_Work_Breakdown.md#milestone-mapping)).

- Each test is a small, separate module that checks whether one approach is feasible on our own recordings. The goal is to learn what works, not to write production code.
- All tests use classical image processing (OpenCV, and Tesseract for OCR). Machine learning was ruled out for now because it needs labelled training data that we don't have.
- Every module has a README with "How to Run," "What it Does," and "Design Decision" sections. This document summarizes the Design Decision sections.

## Reading This Document

The tests form part of a processing pipeline rather than a set of unrelated programs:

```mermaid
flowchart LR
    V[Ultrasound recording] --> F[Extract frames]
    F --> S[Identify display windows]
    S --> O[Read depth and velocity scales]
    S --> D[Doppler waveform and ECG]
    S --> L[Diameter or vessel detection]
    O --> A[Convert pixels to measurement units]
    D --> A
    L --> A
```

- **B-mode** is the main two-dimensional ultrasound image used to visualize the vessel and vessel walls.
- **Spectral Doppler** is the graph below the B-mode view that shows blood velocity over time.
- **M-mode** is a time-versus-depth ultrasound display that can appear as one of the selectable lower windows.
- **Lumen** is the open interior of a blood vessel; the **wall** is the tissue surrounding that interior.
- **Longitudinal view** shows a vessel along its length and is used for perpendicular diameter measurements.
- **Transverse view** shows a vessel crosswise and is used for cross-sectional area (CSA) measurements.
- **OCR** is optical character recognition: software that reads text or numbers from an image.
- **Contour** is a detected outline around a connected region in an image.
- **Hough circle detection** searches for circular edges instead of directly outlining a vessel lumen.
- **Threshold** is an image brightness cutoff used to classify pixels as part of the target or as background.
- **Pixel coordinate** identifies a location in an image. A pixel count is not yet a centimetre or velocity measurement until the image scale is calibrated.

The overall goal is to process a recording and extract diameter or CSA, blood velocity, blood flow and ECG timing for the GUI and PhysioMerge. The throwaway tests show which building blocks are feasible; they do not establish that the complete workflow is validated.

## Overview

| Test | Module | Task | Owner | Main decision |
| --- | --- | --- | --- | --- |
| Segment display windows | `segment_windows` | F7 | Seaya | Identify the layout with OCR, then crop with fixed coordinates and contour detection |
| Read the scales (OCR) | `scale_ocr` | D1, L1 | Kyle | OCR only inside fixed regions for each layout |
| Doppler waveform and envelope | `doppler_waveform` | D2 | Ursula | Use grayscale thresholding and a brightness-weighted mean for each column |
| ECG trace and R-peaks | `ecg` | D3 | Ursula | Use a green-dominance mask and `find_peaks` to find R-peak candidates |
| Perpendicular diameter | `measure_diameter` | L3, L4 | Seaya | Search for the lumen at the Doppler cursor instead of detecting vessel walls |
| Circular vessel detection | `detect_circular_vessels` | T1 | Baoze | Sweep contour thresholds and score shape and wall contrast rather than use Hough circles |
| Frame extraction | `extract_frames` | — (supports the others) | Baoze | Save original frames using their video index as the file name |

Not covered yet: the Doppler timeline test (D4) has no module in the repo.

---

## Segment Display Windows (F7)

### Purpose

**What:** Identify the ultrasound display layout and isolate the useful parts of one screen recording frame.

**Why:** A frame may contain a B-mode image, Doppler or M-mode graph, sidebar, footer and other interface elements. Cropping the correct regions lets later tests analyze ultrasound data without unrelated text and overlays.

### Method

OCR reads the footer to identify the display mode, such as B-only, spectral or M-mode. Regions that remain in the same location use configured pixel coordinates.

The B-mode box is found with contour detection because its width changes with depth. The crop's top and bottom are aligned with known depth ticks. The depth read by OCR is then used to calculate centimeters per pixel.

The module checks that the input matches the configured 1024 × 768 Terason layout. It writes window coordinates to an output file instead of saving a crop for every frame. Optional crops and an annotated preview remain available for inspection.

### Result

The test confirmed that layout identification should happen before cropping. Fixed coordinates work for stable regions, while contour detection is needed for the changing B-mode region.

Temporal variance between frames was rejected because window sizes and positions change between display modes. A YOLO model was rejected because it requires manually labelled training data.

Frames are skipped rather than assigned an estimated result if their mode or depth cannot be read. The coordinate output uses full-frame pixel positions and includes the B-mode depth and centimeters-per-pixel value.

### Takeaway

The display layout should determine how regions are selected. Stable regions can use fixed coordinates, and variable regions such as the B-mode box require image-based detection.

### Next steps

Validate the depth-scale calculation against known measurements. Decide whether downstream modules should receive bounding-box coordinates or saved crop images. Handle suboptimal data (covered OCR regions). Output reference coordinates. Proxy/scale the window size to handle different video sizes and scale to the expected size.

## Read the Scales with OCR (D1, L1)

### Purpose

**What:** Read the depth and velocity scales shown in a frame.

**Why:** The pixel measurements produced by the image-processing tests must be converted into physical time or velocity units. Searching the whole screen could confuse ultrasound features and interface text with scale labels.

### Method

Separate fixed OCR regions are used for each layout. For example, the depth scale uses a different region in spectral view and B-mode-only view. Spectral view also includes a velocity axis.

The OCR scanner runs only on the cropped regions instead of the whole frame. It tries several OCR modes, rejects tick readings that do not fit the scale, predicts missing labels and refits the relationship between velocity value and image row.

The fit is linear: velocity in cm/s is the fitted slope multiplied by the full-frame row plus a fitted offset. The sign reflects scale direction. The normal scale is negative toward lower rows, while an inverted display can have a positive sign.

### Result

The test read depth and velocity scales on both sample frames. The depth result agreed with the “Depth 4 cm” settings readout.

The depth scale covered about half the screen height in spectral view and the full height in B-mode-only view. For the same 0–4 cm scale, this was about 72 pixels per centimeter in spectral view and 146 pixels per centimeter in B-mode-only view.

### Takeaway

OCR should run in fixed, layout-specific regions instead of searching the entire screen.

### Next steps

Implement continuous scale tracking because the operator may change the depth setting during a recording.

## Doppler Waveform and Envelope (D2)

### Purpose

**What:** Detect the spectral Doppler waveform and produce an intensity-weighted series.

**Why:** The Doppler graph must be converted from an image into time-series data for velocity analysis. This test determines whether thresholding can isolate the waveform before time, scale and physical-unit conversion are implemented.

### Method

The test converts the lower Doppler graph to grayscale and applies thresholding because the trace is bright or gray on a dark graph. A 2 × 2 morphological opening removes isolated speckles.

For each graph column, the test calculates the brightness-weighted mean row. Brighter waveform pixels have more influence on the resulting y-coordinate. This is an intensity-weighted series, not the uppermost pixel or a validated peak-velocity envelope.

Only gaps of up to five columns are interpolated. Longer gaps and edge gaps remain marked as missing. Detected, interpolated and missing columns are tracked separately.

The output is in full-frame pixel coordinates. The test does not determine time, cm/s values, systole or diastole.

### Result

The test produced an intensity-weighted waveform series in pixel coordinates. It did not perform conversion to time or velocity.

The output distinguishes detected, interpolated and missing columns. The summary reports the detected, interpolated and missing column counts.

### Takeaway

Grayscale thresholding can separate the spectral trace from the dark graph. The brightness-weighted mean is a feasible middle-of-distribution representation, but it is not equivalent to the upper envelope or peak velocity.

### Next steps

- Compare the waveform and resulting velocity with Danny Green and the validated test dataset.
- Combine this result with scale tracking and Doppler timeline detection to convert pixels to time and physical velocity.
- Determine whether upper, middle and lower envelope representations are needed for the project outputs.

## ECG Trace and R-Peaks (D3)

### Purpose

**What:** Isolate the ECG trace and identify candidate R-peaks.

**Why:** R-peaks can provide timing references for aligning ECG events with vessel measurements. ECG processing is a bonus capability and is not required for the core measurement scope.

### Method

The test applies a green-dominance mask to the ECG region. A pixel must exceed a green threshold and have a green value greater than its red and blue values.

The ECG is accepted only if at least 70% of columns contain green pixels.

The ECG series is median-filtered and inverted so upward spikes become maxima. `find_peaks` is then used with limits for prominence, spacing and width, and candidate peaks are refined on the unsmoothed series.

Peaks are processed within separate unbroken trace segments, so a gap or sweep refresh bar cannot join two beats. Missing columns are not interpolated.

### Result

The test found candidate R-peaks from image data. The result is not clinically validated.

The intended two-peak safeguard is defined but is not yet enforced in the code.

The module returns pixel coordinates and candidate counts. It does not convert candidate positions to time or heart rate.

### Takeaway

A green-dominance mask can isolate the trace, and `find_peaks` can produce candidate R-peaks.

### Next steps

Enforce the two-peak safeguard and compare detected peaks against a clinically validated reference.

## Perpendicular Diameter (L3, L4)

### Purpose

**What:** Estimate perpendicular vessel diameter near the Doppler cursor.

**Why:** Directly detecting continuous vessel walls was unreliable because the walls vary in appearance and can have irregular boundaries. The test investigates whether the lumen provides a more robust target.

### Method

The Doppler cursor is used as a search anchor. The insonnation line and beam are fitted, and their intersection identifies the measurement location.

A threshold sweep is used to observe how candidate lumen measurements change with intensity.

### Result

No usable result is returned for an image when the cursor or a plausible lumen candidate is not found.

Masking the beam and taking the midpoint of remaining strokes was inaccurate for small cursors. Fitting the lines and calculating their intersection gave a better anchor.

The threshold sweep showed that candidate measurements change substantially with the intensity threshold.

The prototype may return several candidates because it reports one result for each threshold that finds an acceptable region.

### Takeaway

The lumen is a larger and potentially more robust measurement target than continuous vessel walls. However, threshold selection and boundary interpretation remain unresolved.

### Next steps

- Compare lumen-based and wall-based measurements using more data and define an error metric before selecting a threshold.
- Compare candidate thresholds against existing edge-detection methods and an angle-corrected ground-truth measurement.
- Research blood-flow direction calculation techniques.
- Define behavior for poor frames, missing cursors and vessels that leave the image.

## Circular Vessel Detection (T1)

### Purpose

**What:** Locate a circular vessel opening in a transverse ultrasound view.

**Why:** Transverse views require cross-sectional area measurements. The test determines whether contours can separate the lumen from other dark or circular structures.

### Method

The test compares Hough circles and contour detection on the same frames.

It sweeps threshold levels from 10 to 90 because a single darkness cutoff may miss part of the lumen or merge it with nearby tissue. Candidate contours are scored on shape and wall contrast. A bright wall surrounding a dark lumen is preferred over an arbitrary round region.

The test treats colour flow as lumen and removes on-screen overlays. Ovals are accepted if their aspect ratio is at least 0.4. Images are resized to a fixed 300-pixel working size.

Contour candidates are filtered for circularity, aspect ratio, solidity, contrast and overlap. The implemented score combines shape measures and wall contrast and ranges from 0 to 1.

### Result

Hough circles located the vessel but locked onto the bright wall instead of the lumen. They did not pass the lumen-based checks on the sample frames.

Contour detection outlined the lumen in a transverse artery sample with a score of 0.84.

The detected outline sits slightly inside the true wall, so measurements read small. Small round structures in longitudinal views can also pass as candidates with scores around 0.6. The current results are in pixels.

### Takeaway

Contour detection with threshold sweeping and wall-contrast scoring is more suitable than Hough circles for this task. Candidate outlines need further validation before pixel sizes are converted into physical measurements.

### Next steps

- Validate detected boundaries against known cross-sectional measurements and test arteries and veins separately.
- Confirm whether the selected frame is transverse before performing CSA calculations.
- Decide whether manual tracing should serve as the ground truth for CSA validation.

## Frame Extraction (supporting)

### Purpose

**What:** Extract individual frames from ultrasound recordings for the image-processing tests.

**Why:** This is the first step in the software pipeline, so downstream modules can process individual frames.

### Method

The test uses OpenCV, which is already used by the other modules.

Frames are named by their original video index, for example `frame_000030.jpg`. Time can be calculated from index divided by frame rate.

When sampling at a lower rate, frames are skipped rather than interpolated. JPEG is the default format because it is about three times smaller than PNG. PNG is available when exact pixels are required.

The module can extract every frame or select a frame rate or time range. The vessels pipeline currently uses approximately one frame per second.

### Result

The test produced real, source-traceable images. JPEG and PNG options support both storage efficiency and exact-pixel analysis.

### Takeaway

Frame extraction should preserve the original frame index and avoid creating synthetic frames.

### Next steps

- Use the original frame index and frame rate consistently across all tracking and measurement modules.
- Decide whether one frame per second is sufficient for diameter, CSA and flow tracking or whether denser sampling is needed for pulse-related changes.

---

## Revision History

| Date       | Version | Changes                                                                            |
| ---------- | ------- | ---------------------------------------------------------------------------------- |
| 2026-11-16 | 0.1     | Initial summary of throwaway test design decisions from the module READMEs         |
| 2026-11-16 | 0.2     | Noted that the full design decisions and test code are in Capstone-Throwaway-Tests |
| 2026-12-03 | 0.3     | Restructured each test with Purpose, Method, Result, Takeaway and Next step         |
