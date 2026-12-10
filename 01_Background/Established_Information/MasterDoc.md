# Blood Flow Analysis Software: Project Documentation & Source of Truth

## 1. Background

### 1.1 Project Overview

The objective of this capstone project is to develop a graphical software application (GUI) for analyzing duplex Doppler ultrasound recordings to extract quantitative measurements of blood vessels and blood flow. The software will process ultrasound videos from a local folder, utilizing image-processing techniques for edge detection and signal processing for waveform analysis.

### 1.2 View Specifications

The software processes ultrasound recordings in two primary views, treating each video independently:

- **View 1 - Longitudinal:**
  - **Appearance:** Blood vessel appears as an elongated structure.
  - **Input Data:** B-mode and Doppler recordings.
  - **Measurements:** Perpendicular distance between vascular walls (vessel diameter). Doppler analysis to obtain blood velocity.
  - **Calculations:** Volumetric blood flow.
  - **Target:** Arterial blood vessels.
- **View 2 - Transverse:**
  - **Appearance:** Blood vessel appears as a circular structure/opening.
  - **Input Data:** B-mode recording only (Handle cases with no Doppler).
  - **Measurements:** Vessel-wall edge detection to determine cross-sectional area (CSA).
  - **Target:** Both arterial and venous blood vessels. CSA edge detection is fundamentally the same for both, but the test harness must test arteries and veins separately.
- **Multiple Vessels in View:** An artery and vein both visible is treated as noisy data. The software estimates which vessel is the target, and the operator can switch to the other. Metrics are calculated for both vessels so switching targets is seamless (computation is light enough to do both).

### 1.3 Scope & Extensions

- **Core Scope:** Full GUI with automated analysis of ultrasound video and manual human edits/refinements (with revision history keeping the original machine result). Must capture perpendicular diameter, blood velocity, blood flow, and CSA.
- **System Integration:** Integrate with custom vascular AI lab software (PhysioMerge) to replace the existing "Danny Green" software pipeline.
- **Use Cases:** Scan types such as Flow-Mediated Dilation (FMD) and cerebral blood flow (CBF) are use cases of the core measurements, not separate features.
  - **Baseline vs Protocol Scans:** A baseline scan is a regular recording with no intervention. A protocol scan includes an intervention (e.g. FMD, oxygen deprivation, cycling, rowing). The software does not need to know which type a video is, but results must be valid for both.
  - **FMD:** Requires diameter, velocity, and flow.
  - **CO₂ Studies:** CO₂ is a prominent vasodilator. Hypercapnia (increased CO₂) and hypocapnia (decreased CO₂) studies change vessel diameter over time (vessels get bigger with hypercapnia).
- **Potential Extensions / Bonus Capabilities:**
  - Batch processing (not required by the stakeholder).
  - ECG processing using Pan-Tompkins algorithm to find R peaks (Explicitly marked as a bonus).
  - Intima-media thickness (vascular wall thickness) calculations.
  - M-mode support.
    - Available in both transverse and longitudinal views.
    - M-mode and B-mode have different functionality; each needs its own analysis.
    - Regular M-mode has no Z marker.
  - Middle envelope support for Doppler to classify monophasic, biphasic, and triphasic signals.
  - Calculation of morphological data from Doppler waveforms.
  - DICOM input support (far-future extension, including use of DICOM metadata).
    - DICOM currently records only the last 10 seconds, so it is not usable for now. Taha will ask Dr. Baraa whether the full video can be saved.
    - The Terason can save recordings as DICOM files under a patient file (e.g. TTSA_001). Raw data is stored as metadata.
    - Recordings are saved as a series of B-mode frames and exported as a cine loop. DICOM viewers show them frame by frame.
    - DICOM toolboxes exist for MATLAB, R, Python and ImageJ.
    - Comparing DICOM and MP4 recordings from the same session would show how much resolution is lost in the Camtasia recording.

### 1.4 Disciplinary Focus

- **Software Engineering:** UI/UX design, requirements gathering for ultrasound data-processing workflows, handling user interactions, and responsive design.
- **Data Processing:** Research and apply image and signal processing algorithms to extract meaning from videos and Doppler waveforms.
- **Integration & Documentation:** Python integration with existing lab software, and thorough software documentation for requirements, feedback, and development stages.

---

## 2. Established Technical Facts (Agentic Extraction Format)

### 2.1 Hardware & Environment Constraints

- **Network:** Strictly Offline (System will never be hooked up to the internet).
- **Target Hardware:** NVIDIA rtxA5000 GPU and Xeon w-2245 CPU, 32 GB RAM.
- **Fallback Hardware:** Must support fallback for lower-end systems.
- **Language/Framework:** Python-based integration.
- **Deployment:** Local Python application.
- **Video Library:** OpenCV for now (research standard). Move to PyAV only if we later need its finer control over FFmpeg or libraries unavailable in OpenCV.

### 2.2 Input Data Specifications

- **Ultrasound Machine:** Terason uSmart 3300 with a linear probe. Depth ranges from 2 cm to 12 cm.
- **Current Recording Method:** Videos are screen recordings made with Camtasia, not exported from the ultrasound machine. MP4 (Camtasia) is the input format for now; see DICOM under 1.3.
- **Format:** Constant frame rate ultrasound video files (approx. 6 GB for 30 mins, 12 GB per person).
- **Screen Layout:**
  - **B-mode:** Always on. It is the main video image.
  - **Bottom Graph:** Always appears in the same location (bottom left). Its presence means pulse wave (Doppler) or M-mode is active. Text on the graph identifies which mode is active; there may also be a text indicator at the bottom of the screen.
  - **Right Sidebar:** Always present. Shows probe info, depth, and the machine's current insonnation angle (the probe's beam angle, not relative to the vessel wall). Also shows BPM when ECG is active. Its text can be read via OCR.
- **Visual Markers:**
  - **Scale:** Depth/scale is dynamic and may be changed **mid-video** by the operator. The software must continuously read/track this via OCR. Scale might also be inverted (negative on top).
    - Scales always appear in the same location, so the software searches fixed regions of interest for them rather than the whole frame.
    - The depth scale is on the right side of the B-mode image.
    - The bottom graph scale applies to the Doppler waveform only. ECG has no scale.
  - **Color Scale:** Red = blood flow/pulse (artery), Blue = slower/different direction (vein).
  - **ROI Indicator ('Z' marker):** Appears whenever something with velocity is being measured. Search (BFS) for vessel walls around this marker.
    - Long vertical line: the Doppler beam.
    - Two parallel lines: the sample region. The Doppler signal is read between these lines at that depth.
    - Diagonal dotted line (completing the 'Z'): the insonnation angle. It should be parallel to the vessel wall.
    - The marker is not always present. When missing, the software must find the region of interest itself.
  - **Graphs:** Bottom graph contains Doppler (White line) and ECG (Green line).
- **Noise/Artifacts:** Recordings include patient movement (coughing, laughing, hyperventilating during hypoxia studies), mid-video depth changes, flickering, and the image occasionally going off-screen.

### 2.3 Image & Signal Processing Rules

- **Scale & Time Tracking:** Computer vision (OCR) required to dynamically track depth gradient scale and track the timeline from timestamps.
- **Tracking:** Must analyze dynamically looking forward in time across frames; the analyzed area shifts.
- **Edge Detection Requirements:**
  - Ultrasound image (vessel walls in both longitudinal and transverse views).
  - Bottom graph (waveforms & envelopes).
- **Angle Correction:** Arteries are sloped. Vertical pixel distance is incorrect for diameter; the algorithm must calculate angle-corrected diameter (must be parallel to the Doppler flow line).
- **insonnation Angle:** Calculate the insonnation angle relative to the vessel walls.
- **Waveform Extraction:** Extract the Doppler waveform and two envelopes: the intensity-weighted mean and the max. A lower envelope is not required for now.
- **Flow Calculation:** Volumetric flow = mean velocity × vessel area.
  - Current lab method: take the max envelope, assume a parabolic velocity profile so the mean is half the peak, then multiply by area.
  - The parabolic assumption breaks down at bifurcations and when the view changes.
  - **Mean velocity method (for now):** intensity-weighted mean, where brighter (higher-intensity) pixels count more. It replaces max envelope ÷ 2 for flow; max velocity is still reported. It was recommended by Dr. Baraa, lead professor of the Vascular AI Lab, and was checked against FloWave.US's weighted mean in the throwaway tests: on two clean test images it differed by −1.8% and +0.5%, while max ÷ 2 read 36–42% low.
  - Diameter over time and velocity are time-aligned and then multiplied, not averaged separately (e.g. over 3 minutes) and then multiplied.
- **Event Identification:** Identify systole (pulse up/peak) and diastole. Separate the ECG to detect R peaks.
- **Pulsatility Index:** (systolic − diastolic) / mean.
- **UI States:** The interface must handle states for process, edit, pause, cancel, and undo.
- **Playback Controls:** Full user control of video playback, including pause, fast forward and playback speed. Speed must not depend on CPU speed (a Danny Green limitation; see 2.6).
  - How manual adjustments will work is not yet decided.

### 2.4 Physiological & Anatomical Rules

- **Artery Characteristics:** High pressure, does NOT collapse when pressure is applied, sharper waveform peaks.
- **Vein Characteristics:** Low pressure, collapses under pressure, smoother waveform, giant jumble of noise in Doppler.
- **Anatomical Targets:** Focus on Common Carotid Artery (CCA).
- **Avoidance Zones:** Avoid imaging the bifurcation (split into interior and exterior carotid artery).
- **Hemodynamics (Windkessel Effect):** Large arteries absorb kinetic energy as elastic energy, reintroducing it later. CCA flow pattern differs from brain flow pattern.
- **Biphasic Model:** The system must account for positive and negative signal flipping (e.g., -120 at the top).

### 2.5 System Integration (PhysioMerge / PM)

- **Architecture Goal:** Transition from `Video -> Danny Green -> CSV -> PM` to a setup where PM utilizes our software.
- **Interaction Model:** The software will operate as a standalone service. PhysioMerge will call the software (e.g., via CLI), execute commands, and provide the data as necessary. The exact calling mechanism is not yet decided.
- **Existing PM Capabilities to Leverage:** Real-time CSV building, morphology calculations (per cardiac cycle), measurements (mean, systole, diastole), data deletion/filtering for messy signals, error correction via PM's `check` command.
- **Invocation:** PM calls our software. We are not called as a package or imported by PM. We act as a black box that takes input and returns output, so other systems could use us the same way.
- **Output Format:** PM expects a CSV with metadata at the top and the biometric data below, so this is what we return when PM calls us. Danny Green's output follows this structure: top-level metadata, then a header row, then the data rows. The exact format is not yet defined.
- **PM Reader File:** PM reads each system's output through a Python reader file that defines how to read that system's data. We add a new reader file with the configuration for our output CSV, so PM can use the output once it exists. This is separate from how PM calls our software.
- **Bad Data:** Process bad data as if it were good ("do what you can"). Don't flag it in the output; we output our best guess and PM's existing bad-data processing decides what to do with it.
  - During processing, we still flag cases for the user to check where choosing what should be measured makes the result accurate (e.g. two vessels in view, or the search is in the wrong place), so they can fix them manually.
  - Values that can't be fixed that way (e.g. edge detection finds nothing) are not flagged.
- **Video Source:** Our application is not concerned with where the video comes from.
- **New PM Commands:** If we need a command PM doesn't have, we contribute it directly to PM so everyone benefits. This is expected to be very unlikely, since PM already covers what we need.
- **Deleted Data:** PM automatically cleans messy data and records whether data was deleted as a true/false flag in the file metadata. PM keeps the log of what was deleted so it can be reviewed later and is never lost. We receive this field and do not log deletions ourselves.
- **Data Sent to PM:** Diameter, CSA, Doppler, and ECG. Error checking is already handled by PM.
- **Code Ownership:** The university now owns PhysioMerge. Taha is no longer the code owner; PM code access goes through MILO.
- **IP & Supervision:**
  - McMaster University will officially consider the team "Inventors" (a university term with formal meaning) of our software, which is separate from PM.
  - As of 2026-11-26, the team reported being researchers at McMaster, but not yet recognized as "Inventors."
  - Any work that applies to PM is done with Taha, under his supervision.
  - The team signs a form stating it did not invent PM.

### 2.6 Validation & Testing Baseline

- **Requirement Verification:** Each requirement must include quantifiable and verifiable criteria.
- **Legacy Software Comparison:** Outputs will be tested against the "Danny Green" software.
  - _Note on Danny Green:_ Written in Fortran ("4tran"), capable of perpendicular diameter measurement, but **cannot** do cross-sectional area (CSA).
  - The CD box at the top of Danny Green does not display accurate values.
  - Users adjust the vessel bound in real time while frames keep playing. Playback speed depends on CPU speed and cannot be controlled, and there is no pausing. The lab needs this improved.
  - Users choose the ROI that is analyzed but have no control over vessel wall detection.
  - Liz knows the Danny Green software.
- **Test Data:** A specific test dataset with a ground truth is being designed. The UI prototype will initially be tested specifically on Flow-Mediated Dilation (FMD) video.
- **CSA Ground Truth:** A phantom with known dimensions.
  - As of 2026-12-07, Taha has asked about access to a phantom and is waiting on a response.
  - If one isn't available, the team will make its own with Leela.
- **Operator:** Only Taha operates the ultrasound for now. Operator variability (inter- or intra-operator) doesn't affect our measurements.
- **Ethics & Data Access:** A proposal to add the team to Taha's study has been submitted to HiREB (Hamilton Integrated Research Ethics Board). The team is expected to be officially on the study by 2026-11-30. After that, the team can use data from other participants and publish (e.g. at undergrad conferences). Until then, nothing can be published.
- **Data Collection:** Team members can take part as subjects and as experimenters. Taha runs the experiment; helpers run the tilt table or the charting software. Sessions are booked through the lab calendar, 6am to noon.

---

## 3. Additional Details (May Become Relevant)

- **Focus Marker:** A pink marker on the right side of the ultrasound video shows the focus, i.e. the depth with the most focus. Relevance to our analysis is unclear.
- **Doppler Gate Size:** The Doppler sample gate (cursor) can be made very small. Taha has not tested how small.
- **Ultrasound Expertise:** Dr. Baraa is the lab's most experienced ultrasound user.
- **Applications Beyond Research (per Taha, 2026-12-07):** Not in scope.
  - Faster clinical scans. Technicians currently measure artery width by hand with the scanner's annotation tools, calculate CSA assuming a perfect circle, and annotate velocity manually over only a few waves, all with a mouse or trackball.
  - AI/ML training data. Turning clinical video into tabular data (with PhysioMerge) gives cleaner, more physiologically meaningful training data without human judgement errors.
  - Time savings. Automation frees technicians to see more patients and makes large backlogs of ultrasound videos workable.
