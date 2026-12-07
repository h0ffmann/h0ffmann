---
title: "ww3-gpu is ready to shine!"
date: 2026-12-06
tags: [waves, benchmarks, cuda, open-science]
status: ready
---

I’m sharing the first 24-hour result from ww3-gpu, my WAVEWATCH III project
with advice from Pedro Veras Guimarães, PhD. The project uses Kokkos to run
parts of the wave model on a graphics processor. We check the saved model
outputs against Fortran as the port grows.

On the first wind member, resident CUDA took **6.020 seconds** on an RTX
4090. NOAA Fortran took **75.020 seconds** with 32 OpenMP threads on an
Intel Core i9-14900. That is a **12.46× speedup**, using the median of three
runs for each build. The forecast used a 241 × 41 grid at 0.25° and constant
wind at 8 m/s.
[Run details and raw timings](https://github.com/h0ffmann/ww3-gpu/blob/985c1f7b4af288435d572233dbf88c4ba5f43ac8/docs/log/2026-12-06-quarter-degree-24h-cuda-spot.md).

The CUDA and Kokkos OpenMP files matched byte for byte. NOAA and Kokkos
also agreed in every common numeric field. Their NetCDF headers recorded
different build switches. The full five-member comparison and strict
regression matrix are still pending.
[Output checks and the benchmark chart](https://github.com/h0ffmann/ww3-gpu/pull/439).

With Codex assistance on the benchmark, output comparisons and figures.
