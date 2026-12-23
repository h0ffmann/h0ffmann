# Matheus Hoffmann

I’m a staff SWE and MLE based in Brazil. I build backend and data systems, put machine learning models into production, and work on open-source ocean forecasting. I run Piabrota AI Studio and contribute to marola-dev.

<p align="center"><sub><a href="https://github.com/h0ffmann/h0ffmann/blob/main/llms.txt">llms.txt</a>: an index of my work for language models · CV: <a href="pdf/Matheus_Hoffmann_CV_2026-11.pdf">English (PDF)</a>, <a href="pdf/Matheus_Hoffmann_CV_2026-11.ja.pdf">日本語・簡易版 (PDF)</a></sub></p>

<p align="center"><i>And what is good, Phaedrus,<br/>And what is not good—<br/>Need we ask anyone to tell us these things?</i></p>

<p align="center"><sub>Robert M. Pirsig, <i>Zen and the Art of <del>Motorcycle</del> code Maintenance</i> (1974), the epigraph on its opening page</sub></p>

**Open-source work and research**

- [ww3-gpu 1.0.1](https://github.com/h0ffmann/ww3-gpu/releases/tag/v1.0.1) accelerates WAVEWATCH III with Kokkos and CUDA. Three heavy global 0.25° trials with the full 50 × 36 spectrum gave **18.68× compute-only speedup** over MetOcean 7.14 at 32 threads: 98.772 s versus 1,845.114 s, excluding cooling. All six native wave-height outputs matched byte for byte. [Wall and compute timings](https://github.com/h0ffmann/ww3-gpu/blob/v1.0.1/docs/media/global-heavy-times.png) · [Preprint](https://aixiv.online/abs/2611.01104)
- [Contextual bandits](https://github.com/h0ffmann/proof/tree/main/contextual-bandits) explores decision algorithms that adapt to context, with experiments in Lean 4, Z3, and Agda. [Preprint](https://aixiv.online/abs/2611.01105)
- [marola-dev](https://github.com/marola-dev) develops open-source tools for ocean and water science in Brazil. [Research record](https://doi.org/10.5281/zenodo.23224155)
- [Personal website](https://hffmnn.piabrota.art/) and [XERJ Corpus Hub contributions](https://hub.xerj.org/contributors/h0ffmann).

<!-- cv:skip -->
**Outside work**

- **read** [goodreads profile](https://www.goodreads.com/user/show/206337057-piabrota)
- **hear** [GREAT RESET on Spotify](https://open.spotify.com/playlist/2hsuqvhCouatM8DtmKKl7U?si=YvcpoXApQv-t0BuEm2iLDg), feat @aracyla
- **dive** 6 NAUI/PADI scuba diving courses.
- **swim** 4 open-water marathons (2 Oceanman events and 2 VIN stages).
<!-- cv:end -->

**Piabrota AI Studio**

- [Wave forecasts](https://wave.piabrota.art) powered by ww3-gpu. Version 1.0.1 includes batch and XYP3 scheduling optimizations. It has 344 C++/Kokkos translations among 1,023 routines, with 91 connected to WW3. [Zenodo record](https://zenodo.org/records/24130909)
- [Studio homepage](https://piabrota.art)
- [room.piabrota.art](https://room.piabrota.art): PC only, a 3D room - three.js, 3d model, ambience. [idea](https://felixrieseberg.com)
- [metrics.piabrota.art](https://metrics.piabrota.art): homelab (3) metrics
- [grid.piabrota.art](https://grid.piabrota.art): unstructured grids of the Brazilian coast - wind/temp now, swell later
- [skills.piabrota.art](https://skills.piabrota.art): collection of agent skills
- `hermes.piabrota.art`: private Hermes Agent (FOSS) instance
- `rig.piabrota.art`: private OpenRig (FOSS) instance
- Partnerships or white-label requests: whitelabel [at] piabrota.art

**Technical skills and background**

- Software development: 10+ years. Mostly Scala for backend and data; Python for ML and Airflow.
- 2015: LIOC, ocean instrumentation lab. FPGA signal processing in [LabVIEW](https://github.com/h0ffmann/legacy-CSUB) (low code) for Brazilian Navy underwater communication
- 2016: Real-time GPS boat tracking over [2G](https://github.com/h0ffmann/boat-tracker), with mobile phone chips
- 2017: [StoneCo](https://www.stoneco.com.br/), during its IPO. Churn prediction with XGBoost, to replace Bayesian networks
- 2018: a model that recommends a mobile carrier from ping history. Flink  - during alpha stage -  detects events; Python scores
- 2019: a pre-seed startup. [We made an instant transfer between banks](https://www.cnnbrasil.com.br/economia/seu-bolso/meu-dinheiro/guiabolso-se-antecipa-ao-pix-com-transferencias-bancarias-instantaneas/). It launched in August 2020, before Pix. A company bought us; then Pix made the product unnecessary
- \[UK\] 2020: an early startup based in [London](https://www.ycombinator.com/companies/broad), in overseas banking. I worked mainly on the Scala backend and the FX APIs
- \[US\] 2021: a California startup. [Semantix](https://valor.globo.com/empresas/noticia/2023/01/05/semantix-compra-a-startup-americana-elemeno-em-sua-primeira-aquisicao-internacional.ghtml) bought it
- \[US\] 2022: promoted to Lead [MLOps](https://github.com/elemeno-ai/elabs-mlflow), consulting for Americanas (B2W, Brazil). ML environments with Kubernetes and Kubeflow
- \[US\] 2023 to 2024: fraud prevention on Databricks. L5 engineer and Subject Matter Expert of a loss forecasting product. I reported to the CFO. "Values VIP: Tenacious" award, [February 2024](https://www.linkedin.com/in/mhoffmannbr/overlay/Honor/296067482/treasury/?profileId=ACoAABRG_1kBEWvIwVR2h1bvBys5jFmEBGGv4rw)
- \[UK\] 2025: ML/MLOps in [TV](https://www.itv.com), rearchitect audience timeseries forecasts for 4 channels, >100 models run by day, indirect contract w/ TXP/UK. SageMaker, MWAA, S3, MLflow, XGBoost and symbolic AI
- \[UK\] 2026: I redesigned, with DS Lead, all 34 long-term models (2 channels × 17 demographics) as hierarchical heuristic rules. I took them to production on AWS. I resigned on early September 2026
- \[BR\] 2026 ww3-gpu: 1.0.1: 18.68× compute-only speedup over MetOcean 7.14 at 32 threads on the heavy global benchmark.

I’m open to new roles. Contact me at `mhoffmannfs [at] gmail.com`.

<!-- cv:skip -->
<p align="center">
  <img src="media/git-wrapped-h0ffmann-2026-headline-wide.png" alt="2026 Git Wrapped for h0ffmann: 7,029 commits, a 58-day streak, and 56 stars" width="540">
</p>
<!-- cv:end -->

<!-- cv:skip -->

<!-- cv:end -->
