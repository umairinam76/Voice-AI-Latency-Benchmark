# Voice AI Latency Benchmark

A lightweight, reproducible Python 3.10+ analyzer of paired first-audio readiness and complete audio body timestamps. It reports means, median, nearest-rank p95, paired savings and the ratio-of-means reduction. It does not make provider calls or record audio. Author: Umair Inam.

## Run

```bash
python benchmark.py --self-test
python benchmark.py --demo
python benchmark.py measurements.csv
```

Input CSV (example values are **synthetic**):
```csv
scenario,first_audio_ms,complete_body_ms
greeting-1,100,400
booking-2,250,500
```

Each row must represent two milestones from the same request. Duplicate scenarios, missing samples, nonfinite values and impossible timestamp order are rejected. Record the model, provider, region, version, hardware, prompts, measurement boundary and sample count separately. Compare paired samples, retain failures, and do not equate audio-data availability with audible playback or full phone-conversation latency. Small-sample p95 is descriptive, not a service-level guarantee.

The public [BookVoice performance report](https://github.com/umairinam76/bookvoice-ai-agentplace/blob/main/docs/performance-report.md) contains the original six-pair experiment (216 ms first usable sample versus 1,223 ms complete body on average). This analyzer's demo numbers are not those measurements; obtain actual CSV from the linked report and normalize column names using its methodology.

Six synthetic checks are included. Compare independent repetitions rather than claiming improvement from an uncontrolled provider comparison.

## Connect with the maintainer

[Professional portfolio](https://umair-portfolio-brown-one.vercel.app/) · [Technical publications](https://umair-portfolio-brown-one.vercel.app/blog) · [Case studies](https://umair-portfolio-brown-one.vercel.app/case-studies) · [LinkedIn](https://www.linkedin.com/in/umair-inam-b1a064158/) · [Upwork](https://www.upwork.com/freelancers/~01d25155cf2184ac9c) · [CodeSync Labs](https://www.codesynclabsdev.com/) · [ReachFlyAI](https://reachflyai.com/) · [Discuss a project](https://calendly.com/umairinam76/30min)

Report issues with synthetic data or propose improvements. Do not share private customer information.
