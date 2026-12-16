# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Career change into AI engineering. By the end, build an agent.

## Placement
- Date: 2026-11-14
- Score: 6/10 (Math & Statistics 2/2, Classical ML 1/2, Deep Learning 1/2, NLP & Transformers 0/2, Applied AI 2/2)
- Entry point: Phase 7: Transformers Deep Dive
- Pace: ~5 h/week

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Do | 10 |
| 1 | Math Foundations | Do | 32 |
| 2 | ML Fundamentals | Do | 32 |
| 3 | Deep Learning Core | Review | 15 |
| 4 | Computer Vision | Skip | -- |
| 5 | NLP — Foundations to Advanced | Review | 30 |
| 6 | Speech & Audio | Skip | -- |
| 7 | Transformers Deep Dive | Do | 14 |
| 8 | Generative AI | Do | 14 |
| 9 | Reinforcement Learning | Do | 13 |
| 10 | LLMs from Scratch | Do | 26 |
| 11 | LLM Engineering | Do | 19 |
| 12 | Multimodal AI | Do | 65 |
| 13 | Tools & Protocols | Do | 76 |
| 14 | Agent Engineering | Do | 55 |
| 15 | Autonomous Systems | Do | 20 |
| 16 | Multi-Agent & Swarms | Do | 28 |
| 17 | Infrastructure & Production | Do | 34 |
| 18 | Ethics, Safety & Alignment | Do | 31 |
| 19 | Capstone Projects | Do | 620 |
| | **Total (Review + Do)** | | **1134** |

Phase 5 is marked Review rather than Skip because NLP & Transformers scored 0/2.
Phases 0-2 changed to Do on 2026-12-14: the learner chose to work through Book Vol 1 (Foundations) in full before the placement entry point. Hours are the sum of each lesson's `**Time:**` estimate.

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-12-14 | 00/01-dev-environment | 3/3 | Ran verify.py with system python3 vs .venv; found per-interpreter packages. Needed a smaller example to get the version-digits parsing question. |
| 2026-12-14 | 00/02-git-and-collaboration | 2/3 | Forked via `gh repo fork --remote`, pushed `my-progress` but forgot `-u`; fixed tracking. Missed why checkpoints go in .gitignore. |
| 2026-12-16 | 00/03-gpu-setup-and-cloud | 2/3 | No NVIDIA GPU (Ryzen 7 5700U, CPU torch). Wrote own learning-artifacts/00-03-gpu-setup/cpu_bench.py: 5000x5000 matmul ~0.60 s; predicted 2 s and a faster 2nd run (no warm-up gap on CPU). fp16 math solid. Missed nvidia-smi. |
| 2026-12-16 | 00/04-apis-and-keys | 2/3 | Got fail-fast (SDK raises vs raw prints+returns) and why a pushed key must be revoked. Kept key out of chat; set it via `read -s -x` in own terminal. Real call blocked by $0 balance, skipped (has used the API before). Missed 429 rate limit. |
| 2026-12-16 | 00/05-jupyter-notebooks | 2/3 | Got cell-order state (40 vs 20) and Restart & Run All. Exercise 1 in learning-artifacts/00-05-jupyter: typed `100_1000`/`100_0000` before `100_000`; final 4.58 ms vs 487 μs (~9.4x). First split notebook vs script by what code does, not stage of work. Picked "%timeit = line, %%time = whole notebook". Saw `!pip` hit system pip in a uv venv. |

## Review queue
- 00/02-git-and-collaboration: why `.pt`/`.pth`/`.safetensors` belong in .gitignore (size, regenerable; not secrets/fixtures) (recalled correctly in warm-up 2026-12-16)
- 00/03-gpu-setup-and-cloud: `nvidia-smi` is the command that shows NVIDIA GPU status (picked a non-existent torch.cuda.list_devices()) (recalled correctly in warm-up 2026-12-16)
- 00/04-apis-and-keys: rate limit returns HTTP 429, client must wait and retry (picked "queued automatically") (recalled correctly in warm-up 2026-12-16)
- 00/05-jupyter-notebooks: `%timeit` runs many loops and averages, `%%time` runs the cell once (picked "%timeit = single line, %%time = whole notebook")
