# Live Media Intelligence (LMI)

An experimental, local-first media analysis toolkit for developers, animators and game QA. It extracts timestamped visual evidence and audio statistics without uploading media.

## Quick start
Requires Python 3.10+, OpenCV and FFmpeg (with ffprobe on PATH).

```sh
pip install -r requirements.txt
python lmi.py recording.mp4 --output report.json
python -m unittest discover -s tests
```

The JSON report contains selected frame timestamps, visual change scores, repeated-frame indicators and audio RMS/peak windows. Scores are heuristics, not semantic judgments. Use only recordings you are authorized to analyze.

## Scope
The initial prototype supports local files only. Live capture, bounded streaming queues, speech transcription, model adapters and semantic animation review are planned, not implemented. No network calls or AI credentials are required. Reports contain derived media metadata and should be treated as potentially sensitive.

## Motivation
- [Google: timestamped storyboards and live video latency](https://developers.google.com/natively-adaptive-interfaces/video/implement-high-leverage-features)
- [Anthropic: prompting and frame-based video analysis](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables)
- [DiVAS: audio-video synchronization](https://studios.disneyresearch.com/app/uploads/2024/05/DiVAS-Video-and-Audio-Synchronization-with-Dynamic-Frame-Rates-Paper.pdf)

## Roadmap
1. Validate timestamps against variable-frame-rate fixtures.
2. Add explicit opt-in live capture with bounded queues and dropped-frame metrics.
3. Add local transcription and provider adapters with explicit outbound consent.
4. Add reproducible animation QA benchmarks and evidence-linked reports.

This project is an early prototype, not a production-ready real-time AI service.
