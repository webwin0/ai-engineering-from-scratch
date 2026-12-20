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
| 0 | Setup & Tooling | Done | 10 |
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
| 2026-12-16 | 00/06-python-environments | 3/3 | Explored own .venv (pyvenv.cfg, symlinked uv Python, sys.path without system dist-packages). Did not know how `which`/PATH work; then found in fish that activate.fish puts .venv/bin first in PATH. Ran env_setup.sh: all PASS, torch 2.15.0+cpu (CUDA False), explained 3.12.3 system vs 3.12.16 venv. Exercises 2-4 left for later. |
| 2026-12-16 | 00/07-docker-for-ai | 3/3 | Docker not installed; learner chose concept-only, exercises (docker build, flask port, devel vs runtime size) deferred. Thought a container shows an older kernel (`uname -r` in ubuntu22.04 image); it shows the host kernel. Got layer cache order, volumes vs pip install inside --rm container, Compose service name as hostname. |
| 2026-12-17 | 00/08-editor-setup | 3/3 | VS Code 1.148 already there; installed missing extensions (10/13, skipped yaml/toml/containers). Merged settings selectively (kept fish + tabSize 2, dropped global formatOnSave); advised `"[python]": {"editor.tabSize": 4}` and scrollback 10000. Pylance flagged a str arg, Black formatted on save. Did not know where Pylance runs under Remote SSH; got it (remote, next to files and venv) after a smaller step. Exercise 4 skipped: already uses Remote SSH with 6 hosts. |
| 2026-12-17 | 00/09-data-management | 3/3 | Ran code/data_utils.py in .venv (rotten_tomatoes 8530 rows; 500-row sample CSV 59,539 B vs Parquet 41,350 B). Did not see why tuning on test inflates accuracy until the exam-ticket analogy. make_splits: first got test_size=0.9, fixed to 0.2/0.5 after a hint; asked what a seed is, then got reproducible splits. Asked why Parquet is smaller: shown RLE on label (1500 B to 55 B) and Snappy on text. |
| 2026-12-18 | 00/10-terminal-and-shell | 3/3 | Uses fish 3.7: bash `for ... done` and the bash functions in shell_aliases.sh do not run there. Got stderr bypassing `>` and `|`, but `> a.log 2>&1` vs `2>&1 > b.log` only made sense after a step-by-step table (2>&1 copies where stdout points now). Installed tmux, ran 3 panes, detached/reattached (counter ran ahead). Got `ssh -L 7000:localhost:6006`. Exercise 3: first awk without grep, then `tail \| grep`, fixed to `grep \| tail \| awk`. Exercises 2 (aliases in fish) and 4 left for later. |
| 2026-12-18 | 00/11-linux-for-ai | 3/3 | Already on Ubuntu 24.04, so skipped nav/apt basics. Read rwxrwxr-x as 775 and predicted `sudo ./hi.sh` fails without any x bit while `bash hi.sh` works; fixed hi.sh with chmod +x (664 to 775). du on ~/.cache: guessed google-chrome as largest (1.9G), correct; said only "wrong order" for plain sort, shown 2G < 900M lexically. kill -9: said checkpoint is lost, but did not give the SIGTERM-first order until shown. |
| 2026-12-19 | 00/12-debugging-and-profiling | 3/3 | Lost on the 2.3026 = -ln(1/10) loss question and on the NaN chain until loss/backward/step were explained; asked what a tensor is (no PyTorch basics yet). Then predicted batch 3 stays NaN (scratchpad nan_chain.py) and put detect_nan between backward and step. Got n^3 = 125x with randn inside the Timer; under cProfile read tottime 0.602 as the matmul (= own cpu_bench 0.60) and the 0.272 gap as randn. TensorBoard, tracemalloc, VS Code debugger (exercises 3-5) left for later. |
| 2026-12-19 | 00/13-python-for-ai-engineering | 1/2 | Got aliasing (`backup = weights`) but said "values are copied"; shown `x is y` is True for ints, rebinding vs mutation. Fixed mutable default as `bucket or []`: missed `=None` (TypeError) and that `[]` is falsy, so `or` drops a caller's empty list. Missed `if x % 2` truthiness ([4, 16] then [1, 9, 25]); comprehensions and dataclasses were new. Thought the check inside a generator fires at the call; real run showed it fires at the first `for`. Lost on train-only standardizer until the mean 2.0 vs 4.0 example; nearest centroid and squared_distance new, explained on 4 toy points. Quiz: picked [2, 1] for add(1); add(2) (append order). NumPy 0.95 ms vs 40.39 ms. Exercises 1-5 left for later. |

## Review queue
- 00/02-git-and-collaboration: why `.pt`/`.pth`/`.safetensors` belong in .gitignore (size, regenerable; not secrets/fixtures) (recalled correctly in warm-up 2026-12-16)
- 00/03-gpu-setup-and-cloud: `nvidia-smi` is the command that shows NVIDIA GPU status (picked a non-existent torch.cuda.list_devices()) (recalled correctly in warm-up 2026-12-16)
- 00/04-apis-and-keys: rate limit returns HTTP 429, client must wait and retry (picked "queued automatically") (recalled correctly in warm-up 2026-12-16)
- 00/05-jupyter-notebooks: `%timeit` runs many loops and averages, `%%time` runs the cell once (picked "%timeit = single line, %%time = whole notebook") (recalled correctly in warm-up 2026-12-16)
- 00/13-python-for-ai-engineering: mutable default `def add(item, bucket=[])` returns `[1, 2]` after add(1); add(2), since `append` adds at the end (picked [2, 1]); also `[]` is falsy, so use `if bucket is None`, not `bucket or []`
