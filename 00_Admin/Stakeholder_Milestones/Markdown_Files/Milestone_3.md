# Milestone 3: Component Prototyping & Design Outputs

**Created:** 2026-11-21

## Milestone 3 Focus

Milestone 3 work shifted from the original plan in [Milestone 0](Milestone_0.md#milestone-3-component-prototyping--design-outputs). Many of the planned algorithm spikes were completed during Milestone 2, so this milestone focused on identifying data needed to test the system, iterating on the UI flow, and refining the Doppler trace method using feedback and comparison work.

## Data Cases to Collect

The following cases identify recordings or frames the team wants in its test data, especially for testing error handling and transitions. They extend the initial test dataset and ground-truth work planned earlier.

### Desired Error and Edge Cases

- Cursor or important on-screen items obscured by the mouse: scale lines and numbers, vessel center and wall, Z line, Doppler waveform, or ECG.
- Vessel absent or offscreen, blurry, or shown alongside multiple possible vessels; include different focus levels and positions.
- Good transverse vessel view.
- Unclear Doppler spectra, including out-of-focus signals and very large peaks.
- Depth changes, minimum and maximum depth, and Doppler scale changes.
- Z marker far from the measurement area, Z cursor off-target, or Z cursor shown in white.
- Insonation angle not parallel to the vessel wall.
- Structures that resemble the target vessel, such as the jugular or thyroid.
- DICOM video containing all three display modes, and M-mode.

### Existing Abnormal Cases

- Patient laughing or coughing.
- Thin vessels, including Ursula's arm image with smaller veins than the neck vessels.
- ECG absent.
- Colour present on the vessel during Doppler imaging.

### View Transitions

Cover transitions between B-mode only, B-mode with spectral Doppler, and M-mode:

- B-mode only ↔ B-mode with spectral Doppler.
- B-mode only ↔ M-mode.
- B-mode with spectral Doppler ↔ M-mode.

Where possible, pair an error case with at least half of the transitions. For example, the display mode and scale may change at the same time.

## UI Flow: Iteration 2

The UI flow was iterated after the first design and stakeholder feedback. The Iteration 2 design is embedded below.

![UI Flow Diagram Iteration 2](../../../03_Design/02_Design_Decisions/02_UI_Designs/UI_Flow_Iteration2.png)

## Doppler Trace Method

The initial throwaway-test approach traced the maximum (uppermost) detected pixel in each column. The team reconsidered that approach after feedback on how to estimate mean blood velocity. Ursula also explored a half-of-maximum approach, alongside other ways to represent the trace.

The current decision is to use the **intensity-weighted mean row** of the Doppler signal in each column as the mean-velocity trace. Brighter pixels contribute more to the mean. The maximum trace remains a separate output; mean velocity and flow use the weighted mean. The decision and its rationale are recorded in [DL-110 in the Decision Log](../../../00_Admin/Decision_Log.md#dl-110), and the approaches tried are tracked in the [Doppler Waveform section of the Iteration Log](../../../00_Admin/Iteration_Log.md#doppler-waveform).

In a cross-check against FloWave.US on two clean sample images, the weighted mean differed from FloWave.US's weighted mean by −1.8% and +0.5%; max-envelope divided by two read 36–42% low in the initial comparison. Results on bad-signal and streaked images differed substantially, so those cases remain important for evaluating the method. The comparison details and limitations are in DL-110 and the Iteration Log.

## Course Deliverables

1. A graded advisor meeting was scheduled for November 26, with Dr. McDonald, Dr. Smith, and Mohamad. The agenda was due November 19.
2. The POC demo was planned for December 3–10, with December 3 used as the target date for corresponding work. The planned demo includes image-processing tool results on initial FMD data and the UI prototype and PhysioMerge integration vision.
