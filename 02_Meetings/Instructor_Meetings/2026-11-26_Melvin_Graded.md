# Melvin Feedback

Graded meeting with software TA

**Date:** 2026-11-26

---

## Summary

- Melvin said the team’s progress was satisfying and asked about deployment; the team described a local Python app and DearPyGui as its leading GUI option.
- He said the team should focus on solidifying error states and transitions, solidifying UI states, correcting Doppler measurements, and creating the test harness.
- He described test evidence as important to showing that the application behaves as intended, and recommended a small UI wireframe.
- The team listed next steps: annotate data, compare results with Danny Green, create UI mockups, compare maximum and mean Doppler methods, and define test cases and thresholds.
- Melvin cautioned that data annotation can be done incorrectly and said a sophisticated UI may not be necessary, though some UI work would be useful.
- He said the team was on the right track.

## Implications

**M4: Final Implementation Plan** includes the December 3 POC demo and the December 11 Progress Report 3. Melvin’s feedback supports presenting evidence from the test cases, explaining what the team learned, and showing its next steps. The team’s UI work and comparison of Doppler methods can inform the final design and demo.

## Action Items

| Person | Action Items |
| --- | --- |
| Baoze | Develop the UI and wireframes. |
| Kyle | No action items assigned from this meeting. |
| Ursula | Compare maximum and mean Doppler velocity methods. |
| Seaya | Develop the UI and wireframes. |

# Agenda

- Say hello
- Give an update on the data we collected
  - Dichom didn't work
  - Doppler waveform reconstructed successfully
  - New UI flow
- Data acquisition update: Kyle figured out error and transition states, all of which we recorded to ensure we can test every edge case. Shoutout See-ya for recording the timestamps at which every error/transition occurred.
- We're now researchers at Mac, not yet inventors. Can get more data from there, but none technically needed at this point.
- Discuss how we have modules for the test cases and a semi-unified framework for running them all
- POC Demo
  - what they want us to talk about in terms of next steps - full layout or general ideas?
  - is feasibility of throwaway tests good enough for feasibility and risk analysis part of rubric
    - spencer and other instructor would be in charge of this, in his opinion, it's better to have a bunch of tests that verify that our application/entire system will behave properly in ways that we describe one-by-one
    - "based on these metrics and these tests, we are confident our app will work".
    - better to have small wireframe for ui
  - how put together do they want things in the demo to be? (code-wise)

---

# Notes

- asked about stuff like where we're deploying, we said just a local python app, dearpygui is our top choice for the gui
- 4 main focuses this term
  - solidifying error states and transitions
  - solidifying ui states
  - correcting how we measure doppler
  - creating testing harness
- next steps
  - annotating data, getting danny green comparisons
  - getting mockups on ui
  - comparing max and mean methods for doppler waveform
  - defining how test cases will work and we'll define thresholds
- our progress is satisfying
- need to be careful about data annotation, it can be done incorrectly quite easily
- may not need a fancy ui for them, so we still need to put some effort and it's good to include but up to us
-
