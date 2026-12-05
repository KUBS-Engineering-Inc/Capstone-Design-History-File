# Preliminary Gantt Chart
**Revision Date:** 2026-12-05


## How to Read This
- B = Baoze, K = Kyle, S = Seaya, U = Ursula. Tasks with no initials belong to everyone. Owners are as assigned in Milestone 0.

## Legend

```mermaid
%%{init: {'theme': 'base', 'gantt': {'topAxis': false},
  'themeCSS': '.section { opacity: 1; } .tick { display: none; }',
  'themeVariables': {
  'sectionBkgColor': '#e6e6e6', 'altSectionBkgColor': '#ffffff', 'sectionBkgColor2': '#e6e6e6',
  'taskBkgColor': '#a3d9f8', 'taskBorderColor': '#3182bd',
  'activeTaskBkgColor': '#fdd835', 'activeTaskBorderColor': '#f9a825',
  'doneTaskBkgColor': '#3182bd', 'doneTaskBorderColor': '#3182bd',
  'critBkgColor': '#ef9a9a', 'critBorderColor': '#c62828',
  'taskTextColor': '#000000', 'taskTextDarkColor': '#000000',
  'taskTextOutsideColor': '#000000'
}}}%%
gantt
    title Legend
    dateFormat YYYY-MM-DD
    axisFormat %b
    todayMarker off

    section Status
    Done on time                            :done, lg1, 2026-01-01, 30d
    Done late [Late]                        :crit, done, lg2, 2026-01-01, 30d
    Done early [Early]                      :done, lg3, 2026-01-01, 30d
    In progress                             :active, lg4, 2026-01-01, 30d
    In progress, past planned end [Late]    :crit, active, lg5, 2026-01-01, 30d
    Not started, past planned end [Late]    :lg10, 2026-01-01, 30d
    Dropped [Dropped]                       :crit, lg6, 2026-01-01, 30d
    Planned, not started                    :lg7, 2026-01-01, 30d
    Not in original plan [Added]            :lg8, 2026-01-01, 30d
    Deadline, meeting or milestone end      :milestone, lg9, 2026-01-15, 0d
```

## Timeline

```mermaid
%%{init: {'theme': 'base', 'gantt': {'topAxis': true, 'useWidth': 1800, 'useMaxWidth': false, 'leftPadding': 160},
  'themeCSS': '.section { opacity: 1; }',
  'themeVariables': {
  'sectionBkgColor': '#e6e6e6', 'altSectionBkgColor': '#ffffff', 'sectionBkgColor2': '#e6e6e6',
  'taskBkgColor': '#a3d9f8', 'taskBorderColor': '#3182bd',
  'activeTaskBkgColor': '#fdd835', 'activeTaskBorderColor': '#f9a825',
  'doneTaskBkgColor': '#3182bd', 'doneTaskBorderColor': '#3182bd',
  'critBkgColor': '#ef9a9a', 'critBorderColor': '#c62828',
  'taskTextColor': '#000000', 'taskTextDarkColor': '#000000',
  'taskTextOutsideColor': '#000000'
}}}%%
gantt
    title Team 12 Capstone Plan (Preliminary)
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    tickInterval 1week
    todayMarker on

    section Course Deadlines
    PR1 Prep                        :pr1p, 2026-09-25, 7d
    PR1                                     :milestone, pr1, 2026-10-02, 0d
    PR1 Prep                        :pr1p, 2026-10-16, 7d
    PR2                                     :milestone, pr2, 2026-10-23, 0d
    Advisor Meeting 1 Prep                :gam1p, 2026-10-27, 2d
    Graded Advisor Meeting 1                :milestone, gam1, 2026-10-29, 0d
    Advisor Meeting 2 Prep                :gam2p, 2026-11-24, 2d
    Graded Advisor Meeting 2                :milestone, gam2, 2026-11-26, 0d
    POC Demo Prep                         :pocp, 2026-11-26, 7d
    POC Demo                                :milestone, poc, 2026-12-03, 0d
    POC Debrief and PR3 Prep                :pr3p, 2026-12-07, 4d
    PR3                                     :milestone, pr3, 2026-12-11, 0d

    section Meetings
    Taha (Stakeholder)                      :milestone, tm1, 2026-09-28, 0d
    Taha (Stakeholder)                      :milestone, tm2, 2026-10-05, 0d
    Taha (Stakeholder)                      :milestone, tm3, 2026-10-26, 0d
    Taha (Stakeholder)                      :milestone, tm4, 2026-11-09, 0d
    Taha (Stakeholder)                      :milestone, tm5, 2026-11-23, 0d
    Dr. McDonald (iBio Advisor)             :milestone, mc1, 2026-10-08, 0d
    Dr. McDonald (iBio Advisor)             :milestone, mc2, 2026-11-12, 0d
    Mohamad (Software Advisor)              :milestone, mo1, 2026-11-12, 0d

    section Milestones
    M0 Timeline & Project Planning          :m0, 2026-09-26, 2026-10-02
    M0                                      :milestone, m0e, 2026-10-02, 0d
    M1 Preliminary Research & Design Inputs :m1, 2026-10-03, 2026-10-23
    M1                                      :milestone, m1e, 2026-10-23, 0d
    M2 Research & Design Planning           :m2, 2026-10-24, 2026-11-06
    M2                                      :milestone, m2e, 2026-11-06, 0d
    M3 Component Prototyping & Design Outputs :m3, 2026-11-07, 2026-11-20
    M3                                      :milestone, m3e, 2026-11-20, 0d
    M4 Final Implementation Plan            :m4, 2026-11-21, 2026-12-04
    M4                                      :milestone, m4e, 2026-12-04, 0d

    section Research
    Doppler Ultrasound Research (B)         :r1, 2026-10-03, 2026-10-23
    Danny Green Software Research (U)       :r2, 2026-10-03, 2026-10-23
    PhysioMerge Integration Research (K)    :r3, 2026-10-03, 2026-10-23
    Image Processing Tools Research (S)     :r4, 2026-10-03, 2026-10-23

    section Requirements and Data
    Image Processing Requirements (S)       :q1, 2026-10-03, 2026-10-23
    Hardware Constraints (B)                :q2, 2026-10-03, 2026-10-23
    Test Dataset with Ground Truth (B, U, K) :q3, 2026-10-03, 2026-10-23
    Validation Test Plan (U)                :q4, 2026-10-03, 2026-10-23
    Brainstorm Segmentation Methods (S)  :q5, 2026-10-03, 2026-10-23
    Test Harness Requirements             :q6, 2026-10-03, 2026-10-23

    section Segmentation and Test Harness
    Compare Segmentation Methods (S)        :s1, 2026-10-24, 2026-11-06
    Fixed Region Segmentation Throwaway Test (S) :s2, 2026-10-24, 2026-11-06
    Test Harness Design (U, S)              :s3, 2026-10-24, 2026-11-06
    Automatic Region Detection Prototype (S) :s4, 2026-11-07, 2026-11-20
    Implement and Verify Test Harness (S, U) :s5, 2026-11-07, 2026-11-20
    Output Interface (B)                    :s6, 2026-11-07, 2026-11-20

    section Doppler
    Scale OCR Throwaway Test (K)            :d1, 2026-10-24, 2026-11-06
    Waveform and Envelope Throwaway Test (U) :d2, 2026-10-24, 2026-11-06
    ECG and R-Peak Throwaway Test (U)       :d3, 2026-10-24, 2026-11-06
    Timeline Throwaway Test (B)             :d4, 2026-10-24, 2026-11-06
    Velocity and Pulsatility Metrics (U, B) :d5, 2026-11-07, 2026-11-20

    section Longitudinal View
    Depth Scale OCR Throwaway Test (K)      :l1, 2026-10-24, 2026-11-06
    Artery Wall Detection Throwaway Test (S) :l2, 2026-10-24, 2026-11-06
    Angle-Corrected Diameter Throwaway Test (S) :l3, 2026-10-24, 2026-11-06
    Isolate Green Placement Box (S, B)      :l4, 2026-11-07, 2026-11-20
    Track Diameter Across Frames (S)        :l5, 2026-11-07, 2026-11-20

    section Transverse View
    Circular Vessel Detection Throwaway Test (B) :t1, 2026-10-24, 2026-11-06
    Vessel Detection and CSA Prototype (K, B) :t2, 2026-11-07, 2026-11-20
    Track CSA Across Frames (B)             :t3, 2026-11-07, 2026-11-20

    section GUI and PhysioMerge
    UI Requirements                       :g1, 2026-10-03, 2026-10-23
    PhysioMerge Recon (K, B)                :g2, 2026-10-03, 2026-10-23
    PhysioMerge Integration Spec (K, B)     :g3, 2026-10-03, 2026-10-23
    Output Requirements                   :g4, 2026-10-03, 2026-10-23
    Define UI States (B)                    :g5, 2026-10-24, 2026-11-06
    Wireframes and Start Figma Overlay (B, S) :g6, 2026-10-24, 2026-11-06
    Finish Figma Overlay (B)                :g7, 2026-11-07, 2026-11-20
    Overlay Prototype on FMD Video (B)      :g8, 2026-11-07, 2026-11-20

    section Final Implementation Plan
    Finalize Doppler Design (U, K)          :p1, 2026-11-21, 2026-12-04
    Finalize B-Mode Design (S, K, B)        :p2, 2026-11-21, 2026-12-04
    Finalize UI (B)                         :p3, 2026-11-21, 2026-12-04
    Finalize PhysioMerge Integration      :p4, 2026-11-21, 2026-12-04
    Compile Final Design Document         :p5, 2026-11-21, 2026-12-04
    Compile Final Presentation and Demo   :p6, 2026-11-21, 2026-12-04
    Evaluate Project Extensions           :p7, 2026-11-21, 2026-12-04
```
