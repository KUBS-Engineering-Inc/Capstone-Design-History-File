# Gantt Chart
**Date:** 2026-12-05

## How to Read This
- B = Baoze, K = Kyle, S = Seaya, U = Ursula. Tasks with no initials belong to everyone. Owners are who actually did the work.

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
    title Team 12 Capstone Plan
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    tickInterval 1week
    todayMarker on

    section Course Deadlines
    PR1 Prep                        :pr1p, 2026-09-25, 7d
    PR1                                     :milestone, pr1, 2026-10-02, 0d
    PR2 Prep                        :pr2p, 2026-10-16, 7d
    PR2                                     :milestone, pr2, 2026-10-23, 0d
    Advisor Meeting 1 Prep                :gam1p, 2026-10-27, 2d
    Graded Advisor Meeting 1                :milestone, gam1, 2026-10-29, 0d
    PR2 Returned                            :milestone, pr2r, 2026-11-03, 0d
    PR2 Revision [Added]                    :done, pr2v, 2026-11-03, 2026-11-12
    PR2 Resubmitted                         :milestone, pr2s, 2026-11-12, 0d
    DHF 1 Returned                          :milestone, dhf1r, 2026-11-14, 0d
    DHF Fixes [Added]                       :done, dhf1f, 2026-11-14, 2026-11-20
    DHF 1 Feedback                          :milestone, dhf1b, 2026-11-20, 0d
    Advisor Meeting 2 Prep                :gam2p, 2026-11-24, 2d
    Graded Advisor Meeting 2                :milestone, gam2, 2026-11-26, 0d
    POC Demo Prep                         :pocp, 2026-11-26, 7d
    DHF Revision [Added]                    :active, dhf2v, 2026-11-25, 2026-12-05
    POC Demo                                :milestone, poc, 2026-12-03, 0d
    POC Debrief and PR3 Prep                :pr3p, 2026-12-07, 4d
    PR3                                     :milestone, pr3, 2026-12-11, 0d

    section Meetings
    Taha Prep                               :tp1, 2026-09-26, 2d
    Taha (Stakeholder)                      :milestone, tm1, 2026-09-28, 0d
    Taha Prep                               :tp2, 2026-10-03, 2d
    Taha (Stakeholder)                      :milestone, tm2, 2026-10-05, 0d
    Advisor Prep                            :ap1, 2026-10-06, 2d
    Dr. McDonald (iBio Advisor)             :milestone, mc1, 2026-10-08, 0d
    Taha Prep                               :tp3, 2026-10-24, 2d
    Taha (Stakeholder)                      :milestone, tm3, 2026-10-26, 0d
    Taha Prep                               :tp4, 2026-11-07, 2d
    Taha (Stakeholder)                      :milestone, tm4, 2026-11-09, 0d
    Advisor Prep                            :ap2, 2026-11-10, 2d
    Dr. McDonald (iBio Advisor)             :milestone, mc2, 2026-11-12, 0d
    Melvin (Software Advisor)               :milestone, mo1, 2026-11-12, 0d
    Taha Prep                               :tp5, 2026-11-21, 2d
    Taha (Stakeholder)                      :milestone, tm5, 2026-11-23, 0d

    section Internal Meetings
    Milestone Task Assignment               :milestone, im1, 2026-10-02, 0d
    Graded Advisor Meeting 1 Planning       :milestone, im2, 2026-10-28, 0d
    PR2 Revision Planning                   :milestone, im4, 2026-11-04, 0d
    Capstone Work Session                   :milestone, im9, 2026-11-07, 0d
    DHF Fix Planning                        :milestone, im5, 2026-11-15, 0d
    Edge Validation and UI Planning         :milestone, im3, 2026-11-26, 0d
    Demo Work and DHF Task Assignment       :milestone, im6, 2026-11-28, 0d
    Final Demo Timings and Recordings       :milestone, im7, 2026-12-02, 0d
    Final Demo Practice                     :milestone, im8, 2026-12-03, 0d
    Plan Winter Semester                    :milestone, im10, 2026-12-11, 0d

    section Milestones
    M0 Timeline & Project Planning (S)      :done, m0, 2026-09-26, 2026-10-02
    M0                                      :milestone, m0e, 2026-10-02, 0d
    M1 Preliminary Research & Design Inputs (U, K) :done, m1, 2026-10-03, 2026-10-23
    M1                                      :milestone, m1e, 2026-10-23, 0d
    M2 Research & Design Planning (K, U)    :done, m2, 2026-10-24, 2026-11-06
    M2                                      :milestone, m2e, 2026-11-06, 0d
    M3 Component Prototyping & Design Outputs (B) :done, m3, 2026-11-07, 2026-11-20
    M3                                      :milestone, m3e, 2026-11-20, 0d
    M4 Final Implementation Plan (S) [Late] :crit, active, m4, 2026-11-21, 2026-12-05
    M4                                      :milestone, m4e, 2026-12-04, 0d

    section Research
    Doppler Ultrasound Research (B)         :done, r1, 2026-10-16, 2026-10-23
    Danny Green Software Research (U)       :done, r2, 2026-10-16, 2026-10-23
    PhysioMerge Integration Research (K)    :done, r3, 2026-10-16, 2026-10-23
    Image Processing Tools Research (S)     :done, r4, 2026-10-16, 2026-10-23
    Alternative Software Research [Added]   :done, r5, 2026-10-16, 2026-10-26
    FloWave.US and Doppler Mean Velocity Research [Added] :done, r6, 2026-11-09, 2026-11-19

    section Requirements and Data
    Image Processing Requirements (B)       :done, q1, 2026-10-03, 2026-10-23
    Hardware Constraints (K)                :done, q2, 2026-10-03, 2026-10-23
    Preliminary Test Dataset and Ground Truth (B) :done, q3, 2026-10-03, 2026-10-23
    Enumerate Required Test Cases (K) [Added] :done, q7, 2026-11-19, 2026-11-24
    Record Error and Transition States [Added] :done, q8, 2026-11-23, 2026-11-24
    Validation Test Plan (B)                :done, q4, 2026-10-03, 2026-10-23
    Brainstorm Segmentation Methods (S)     :done, q5, 2026-10-03, 2026-10-23
    Test Harness Requirements [Dropped]     :crit, q6, 2026-10-03, 2026-10-23

    section Segmentation and Test Harness
    Compare Segmentation Methods (S)        :done, s1, 2026-10-24, 2026-11-06
    Frame Extraction Tool (B) [Added]       :done, s0, 2026-11-03, 2026-11-04
    Fixed Region Segmentation Throwaway Test (S) [Late] :crit, done, s2, 2026-11-07, 2026-11-10
    View Classification Throwaway Test (B) [Added] :done, s7, 2026-11-08, 2026-11-09
    Throwaway Test READMEs [Added]          :done, s8, 2026-11-16, 2026-11-18
    Test Harness Design (B)                 :done, s3, 2026-10-24, 2026-11-06
    Automatic Region Detection Prototype (S) [Dropped] :crit, s4, 2026-11-07, 2026-11-20
    Implement and Verify Test Harness (B) [Early] :done, s5, 2026-10-31, 2026-11-20
    Output Interface (B)                    :done, s6, 2026-11-07, 2026-11-20

    section Doppler
    Scale OCR Throwaway Test (K) [Late]     :crit, done, d1, 2026-11-07, 2026-11-17
    Waveform and Envelope Throwaway Test (U) [Late] :crit, done, d2, 2026-11-09, 2026-11-17
    ECG and R-Peak Throwaway Test (U) [Late] :crit, done, d3, 2026-11-09, 2026-11-17
    Timeline Throwaway Test (B) [Dropped]   :crit, d4, 2026-10-24, 2026-11-06
    Velocity and Pulsatility Metrics (U, B) [Late] :crit, active, d5, 2026-11-07, 2026-12-05
    Envelope Method Comparison (U) [Added]  :done, d6, 2026-12-02, 2026-12-04
    FloWave.US Envelope Cross-Check (B) [Added] :done, d7, 2026-12-02, 2026-12-03

    section Longitudinal View
    Depth Scale OCR Throwaway Test (K) [Late] :crit, done, l1, 2026-11-07, 2026-11-17
    Artery Wall Detection Throwaway Test (S) [Late] :crit, done, l2, 2026-11-09, 2026-11-10
    Angle-Corrected Diameter Throwaway Test (S) [Late] :crit, done, l3, 2026-11-09, 2026-11-10
    Isolate Ultrasound Cursor (S, B) [Dropped] :crit, l4, 2026-11-07, 2026-11-20
    Track Diameter Across Frames (S) [Late] :l5, 2026-11-07, 2026-11-20

    section Transverse View
    Circular Vessel Detection Throwaway Test (B) [Late] :crit, done, t1, 2026-11-08, 2026-11-10
    Vessel Detection and CSA (B) [Early]    :done, t2, 2026-11-05, 2026-11-08
    Track CSA Across Frames (B) [Late]      :t3, 2026-11-07, 2026-11-20

    section GUI and PhysioMerge
    UI Requirements                         :done, g1, 2026-10-03, 2026-10-23
    PhysioMerge Recon (K) [Late]            :g2, 2026-10-03, 2026-10-23
    PhysioMerge Integration Spec (K) [Late] :crit, done, g3, 2026-10-03, 2026-10-27
    Output Requirements                     :done, g4, 2026-10-03, 2026-10-23
    Request PhysioMerge Code [Added]        :done, g9, 2026-10-23, 2026-10-27
    Taha Tests Danny Green Software [Added] :done, g10, 2026-10-23, 2026-10-27
    Define UI States (S)                    :done, g5, 2026-10-24, 2026-11-06
    UI Flow Wireframes (B, S) [Late]        :crit, done, g6, 2026-11-07, 2026-11-26
    Figma Overlay (B, S) [Dropped]          :crit, g7, 2026-10-24, 2026-11-20
    Excalidraw UI Mockups (B, S) [Added]    :done, g11, 2026-11-26, 2026-12-03
    Overlay Prototype on FMD Video (B) [Late] :g8, 2026-11-07, 2026-11-20

    section Final Implementation Plan
    Finalize Doppler Design (U, K) [Late]   :p1, 2026-11-21, 2026-12-04
    Finalize B-Mode Design (S, K, B) [Late] :p2, 2026-11-21, 2026-12-04
    Finalize UI (B) [Late]                  :p3, 2026-11-21, 2026-12-04
    Finalize PhysioMerge Integration [Late] :p4, 2026-11-21, 2026-12-04
    Compile Final Design Document [Late]    :p5, 2026-11-21, 2026-12-04
    Compile Final Presentation and Demo [Late] :p6, 2026-11-21, 2026-12-04
    Evaluate Project Extensions [Late]      :p7, 2026-11-21, 2026-12-04
```

## Changes Since Last Gantt Chart
Compared with the [Preliminary Gantt Chart](2026-10-02_Preliminary_Gantt_Chart.md):

- **Throwaway tests ran late.** Planned for M2 (Oct 24 to Nov 6); actually built Nov 7 to Nov 17, overlapping M3.
- **No prototypes yet.** M3 planned prototypes for each component; the work stayed at throwaway-test level. Vessel detection and CSA was done early, as part of the M2 throwaway tests. Test harness implementation started early, in the middle of M2, and was refined through M3.
- **Late, still to do:** Velocity and pulsatility metrics (in progress). Tracking diameter across frames, tracking CSA across frames and the overlay prototype on the FMD video (not started).
- **M4 not started.** None of the Final Implementation Plan tasks have started, so M4 is running past its Dec 4 end.
- **PhysioMerge recon not done.** We have not received the PhysioMerge code yet, so recon is incomplete. We requested the code, and Taha tested Danny Green's software, between M1 and M2. The integration spec (K) was finished Oct 26, just after M1.
- **UI design changed approach.** Wireframes ran late; for M3 we used the [UI flow shorthand](https://signalvnoise.com/posts/1926-a-shorthand-for-designing-ui-flows) instead. Figma was dropped. UI mockups were made in Excalidraw from Graded Advisor Meeting 2 (Nov 26) to the POC demo (Dec 3).
- **Dropped:** Timeline throwaway test (B). Test harness requirements. Automatic region detection prototype (S). Isolating the ultrasound cursor (S, B; previously "Isolate Green Placement Box"). Figma overlay (B, S).
- **Owner changes:** Image processing requirements, S to B. Hardware constraints, B to K. Test dataset and ground truth, B, U and K to B. Validation test plan, U to B. Test harness design and implementation, U and S to B. Defining UI states, B to S. Vessel detection and CSA, K and B to B. PhysioMerge recon and integration spec, K and B to K.
- **Added:** Alternative software research. FloWave.US and Doppler mean velocity research, following Dr. Baraa's input at the 2026-11-09 meeting. Enumerating the specific test cases needed (K, in M3), and recording the error and transition states at the 2026-11-23 Taha meeting. Frame extraction tool (B), view classification throwaway test (B), throwaway test READMEs, envelope method comparison (U), FloWave.US envelope cross-check (B).
- **Advisors:** Software advisor/TA changed from Mohamad to Melvin.
- **PR2 returned.** PR2 came back as a fail on Nov 3. We met to plan the revision and resubmitted on Nov 12.
- **DHF returned twice.** First on Nov 14; we made fixes and got further feedback on Nov 20. DHF revision has been ongoing since Nov 25, with fix tasks assigned at the Nov 28 internal meeting.
- **Meetings:** Added prep time before each stakeholder and advisor meeting, and a row for internal team meetings.
