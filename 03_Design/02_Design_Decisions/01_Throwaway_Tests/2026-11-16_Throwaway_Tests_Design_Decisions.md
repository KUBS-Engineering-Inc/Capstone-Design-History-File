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

## Overview

| Test | Module | Task | Owner | Main decision |
| --- | --- | --- | --- | --- |
| Segment display windows | `segment_windows` | F7 | Seaya | Identify the layout with OCR, then crop with fixed coordinates and contour detection |
| Read the scales (OCR) | `scale_ocr` | D1, L1 | Kyle | OCR only inside fixed regions for each layout |
| Doppler waveform and envelope | `doppler_waveform` | D2 | Ursula | Use grayscale thresholding and select the uppermost pixel in each column |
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

### Result

The test confirmed that layout identification should happen before cropping. Fixed coordinates work for stable regions, while contour detection is needed for the changing B-mode region.

Temporal variance between frames was rejected because window sizes and positions change between display modes. A YOLO model was rejected because it requires manually labelled training data.

### Takeaway

The display layout should determine how regions are selected. Stable regions can use fixed coordinates, and variable regions such as the B-mode box require image-based detection.

### Next steps

- Validate the depth-scale calculation against known measurements. 
- Decide whether downstream modules should receive bounding-box coordinates or saved crop images.

## Read the Scales with OCR (D1, L1)

### Purpose

**What:** Read the depth and velocity scales shown in a frame.

**Why:** The pixel measurements produced by the image-processing tests must be converted into physical time or velocity units. Searching the whole screen could confuse ultrasound features and interface text with scale labels.

### Method

Separate fixed OCR regions are used for each layout. For example, the depth scale uses a different region in spectral view and B-mode-only view. Spectral view also includes a velocity axis.

The OCR scanner runs only on the cropped regions instead of the whole frame.

### Result

The test read depth and velocity scales on both sample frames. The depth result agreed with the “Depth 4 cm” settings readout.

The depth scale covered about half the screen height in spectral view and the full height in B-mode-only view. For the same 0–4 cm scale, this was about 72 pixels per centimeter in spectral view and 146 pixels per centimeter in B-mode-only view.

### Takeaway

OCR should run in fixed, layout-specific regions instead of searching the entire screen.

### Next steps

- Implement continuous scale tracking because the operator may change the depth setting during a recording.

## Doppler Waveform and Envelope (D2)

### Purpose

**What:** Detect the Doppler waveform and identify its upper envelope.

**Why:** The upper boundary is needed for later velocity analysis. This test determines whether thresholding can reliably identify the waveform before time and velocity conversion are implemented.

### Method

The test converts the image to grayscale and applies thresholding because the trace is bright on a dark background. A 2 × 2 opening removes speckle.

For each image column, the test records velocity in three main ways:
1. Intensity-Weighted Velocity
- Assume uniform insonation & linear intensity mapping.
2. 1/2 Maximum Velocity
- Assumes Axisymmetric parabolic veocity profile.
- Assumes Doppler detects centerline (parabola max).
3. Midpoint Velocity
- Assymes symmetric spectral distribution & unidirectional flow of RBCs.

Only gaps of up to five columns are interpolated. Longer gaps and edge gaps remain marked as missing. Detected, interpolated and missing columns are tracked separately.

### Result

The test produced thre envelope series represented in pixel coordinates. It did not perform conversion to time or velocity.

### Takeaway

Grayscale thresholding is sufficient for the current trace, the methods can be compared against verified open source software resources like FloWave for error calculation. 

### Next steps
- Run Danny Green's software with same data to compare its values, the throwaway tests, and FloWave values for accuracy. 
- Combine this result with scale tracking and Doppler timeline detection to convert pixels to time and velocity.

## ECG Trace and R-Peaks (D3)

### Purpose

**What:** Isolate the ECG trace and identify candidate R-peaks.

**Why:** R-peaks can provide timing references for aligning ECG events with vessel measurements. ECG processing is a bonus capability and is not required for the core measurement scope.

### Method

The test applies a green-dominance mask to the ECG region. A pixel must exceed a green threshold and have a green value greater than its red and blue values.

The ECG is accepted only if at least 70% of columns contain green pixels.

The ECG series is median-filtered and inverted so upward spikes become maxima. `find_peaks` is then used with limits for prominence, spacing and width, and candidate peaks are refined on the unsmoothed series.

### Result

The test found candidate R-peaks from image data. The result is not clinically validated.

The intended two-peak safeguard is defined but is not yet enforced in the code.

### Takeaway

A green-dominance mask can isolate the trace, and `find_peaks` can produce candidate R-peaks.

### Next steps

- Enforce the two-peak safeguard and compare detected peaks against a clinically validated reference.

## Perpendicular Diameter (L3, L4)

### Purpose

**What:** Estimate perpendicular vessel diameter near the Doppler cursor.

**Why:** Directly detecting continuous vessel walls was unreliable because the walls vary in appearance and can have irregular boundaries. The test investigates whether the lumen provides a more robust target.

### Method

The Doppler cursor is used as a search anchor. The insonnation line and beam are fitted, and their intersection identifies the measurement location.

A threshold sweep is used to observe how candidate lumen measurements change with intensity.

### Result

Masking the beam and taking the midpoint of remaining strokes was inaccurate for small cursors. Fitting the lines and calculating their intersection gave a better anchor.

The threshold sweep showed that candidate measurements change substantially with the intensity threshold.

### Takeaway

The lumen is a larger and potentially more robust measurement target than continuous vessel walls. However, threshold selection and boundary interpretation remain unresolved.

### Next steps

- Compare lumen-based and wall-based measurements using more data and define an error metric before selecting a threshold.
- See literature for existing edge detection software that processes ultrasounds videos, and test similar techniques.
- Research blood flow direction calculation technqiues and compare to current PCA approach.
- Discuss edge cases / sub optimal data handling. 

## Circular Vessel Detection (T1)

### Purpose

**What:** Locate a circular vessel opening in a transverse ultrasound view.

**Why:** Transverse views require cross-sectional area measurements. The test determines whether contours can separate the lumen from other dark or circular structures.

### Method

The test compares Hough circles and contour detection on the same frames.

It sweeps threshold levels from 10 to 90 because a single darkness cutoff may miss part of the lumen or merge it with nearby tissue. Candidate contours are scored on shape and wall contrast. A bright wall surrounding a dark lumen is preferred over an arbitrary round region.

The test treats colour flow as lumen and removes on-screen overlays. Ovals are accepted if their aspect ratio is at least 0.4. Images are resized to a fixed 300-pixel working size.

### Result

Hough circles located the vessel but locked onto the bright wall instead of the lumen. They failed the lumen checks on 0 of 4 sample images.

Contour detection outlined the lumen in a transverse artery sample with a score of 0.84.

The detected outline sits slightly inside the true wall, so measurements read small. Small round structures in longitudinal views can also pass as candidates with scores around 0.6. The current results are in pixels.

### Takeaway

Contour detection with threshold sweeping and wall-contrast scoring is more suitable than Hough circles for this task. Candidate outlines need further validation before pixel sizes are converted into physical measurements.

### Next steps

- Validate detected boundaries against known cross-sectional measurements and test arteries and veins separately.

## Frame Extraction (supporting)

### Purpose

**What:** Extract individual frames from ultrasound recordings for the image-processing tests.

**Why:** First step in software pipeline so downstream modules can process individual frames. 

### Method

The test uses OpenCV, which is already used by the other modules.

Frames are named by their original video index, for example `frame_000030.jpg`. Time can be calculated from index divided by frame rate.

When sampling at a lower rate, frames are skipped rather than interpolated. JPEG is the default format because it is about three times smaller than PNG. PNG is available when exact pixels are required.

### Result

The test produced real, source-traceable images. JPEG and PNG options support both storage efficiency and exact-pixel analysis.

### Takeaway

Frame extraction should preserve the original frame index and avoid creating synthetic frames.

### Next steps

- Use the original frame index and frame rate consistently across all tracking and measurement modules.

---

## Revision History

| Date       | Version | Changes                                                                            |
| ---------- | ------- | ---------------------------------------------------------------------------------- |
| 2026-11-16 | 0.1     | Initial summary of throwaway test design decisions from the module READMEs         |
| 2026-11-16 | 0.2     | Noted that the full design decisions and test code are in Capstone-Throwaway-Tests |
| 2026-12-03 | 0.3     | Restructured each test with Purpose, Method, Result, Takeaway and Next step         |
