---
slug: ww3-gpu-1-0-1-release
title: "ww3-gpu 1.0.1 release"
date: 2026-12-23
tags: [waves, benchmarks, cuda, open-science]
---

[ww3-gpu 1.0.1](https://github.com/h0ffmann/ww3-gpu/releases/tag/v1.0.1) is out. On large grids, the GPU can now split the work of averaging wave data across rows. The order of the Fortran calculations stays the same.

## What’s done

I ran the global model for one simulated hour on a 0.25° grid. I ran each version three times. All six files for significant wave height matched byte for byte.

The median time was 98.772 seconds on one RTX 4090 and 1,845.114 seconds on 32 CPU threads. That’s an 18.68× speedup after excluding cooling pauses. [See the measurements](https://github.com/h0ffmann/ww3-gpu/blob/v1.0.1/notebooks/profiling/global-heavy.tsv).

## What’s next

The next step is to run the full WAVEWATCH III regression suite. The global test checked one output for one forcing cycle. It leaves other outputs and test cases to verify.

---

[marola](https://doi.org/10.5281/zenodo.23224155) · [ww3-gpu](https://doi.org/10.5281/zenodo.23221351) · [picasso](https://doi.org/10.5281/zenodo.23311208) · [Closed Source](https://doi.org/10.5281/zenodo.23333656) · [marola-bench](https://doi.org/10.5281/zenodo.23352633) · [Nashkell](https://doi.org/10.5281/zenodo.23356739)
