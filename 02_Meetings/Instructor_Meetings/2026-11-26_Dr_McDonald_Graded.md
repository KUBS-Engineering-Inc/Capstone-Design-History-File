# Dr. McDonald Feedback

Graded meeting with McDonald

**Date:** 2026-11-26

---

## Summary

- The team reported that it could not capture DICOM recordings, had reconstructed the Doppler waveform successfully, and had a new UI flow.
- Kyle had identified error and transition states for testing; the team recorded them, with Seaya recording their timestamps.
- The team said it had modules for test cases and a semi-unified framework to run them.
- The team reported researcher status at McMaster but said it was not yet recognized as “Inventors.” It could obtain more data, though none was technically needed at that point.
- Dr. McDonald said the POC demo should cover the team’s progress, findings, and next steps from January to April, with emphasis on the proposed solution and feasibility risks.
- He said a video showing the team’s work and its output would help explain progress; he was satisfied with a clear account of what the team learned and its next steps.
- He said repeating background information would be fine for him and that he could defer questions to Dr. Smith.
- Dr. McDonald said the work looked good.

## Implications

**M4: Final Implementation Plan** includes the POC demo on December 3 and Progress Report 3 on December 11. Dr. McDonald’s feedback suggests showing a concrete output, explaining what the team learned, and presenting a credible January-to-April plan, including the proposed solution and feasibility risks. The reported test modules, edge and transition cases, and reconstructed Doppler waveform can inform the final design and demo. The team could not capture DICOM recordings, so the current design is based on MP4 input unless stakeholders or supervisors provide an update.

## Action Items

| Person | Action Items |
| --- | --- |
| Baoze | Prepare POC demo content. |
| Kyle | Prepare POC demo content. |
| Ursula | Prepare POC demo content. |
| Seaya | Prepare POC demo content. |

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
    - mostly interested in "here's where we're at, here's the next steps / what we've figured out and need to do from jan to april".
    - proposed solution and feasibility risk analysis are more interesting to him
  - is feasibility of throwaway tests good enough for feasibility and risk analysis part of rubric
    - he's looking for what we've done, a video that captures something and gives some output
    - risk in software is quite different than medical devices, so in that sense, it's out of his scope a bit
    - if he knows what we did, what we learned, and next steps, he's happy
  - how put together do they want things in the demo to be? (code-wise)
  - seaya: we've had a few meetings and you know what we've done, so are we presenting to both of you as if you know nothing about our project?
    - it's okay if it sounds repetitive to McDonald
    - he's happy to defer anything to Smith if needed

---

# Notes

- baoze said we're "sliming" the image process. "we're excited to slime it down", he says
- "looks good"
