# Building a local AI environment

**Independent project | December 2026 | In progress**

I wanted to learn how to run AI models on my own computer rather than relying entirely on online services. I'm working toward a personal assistant that can help me review my university coursework, certification material and cybersecurity labs, alongside a separate local image-generation workflow.

## Local language model and personal assistant — Aivelle

I ran Qwen3 8B through Ollama and tested its response performance. During the initial test, the long wait made it look as though the process had stalled. A follow-up run was much quicker to load, which helped me understand why startup time and generation speed need to be interpreted separately.

| Metric | First reported run | Follow-up run |
| --- | --- | --- |
| Model loading time | 2 min 21 sec | 3.38 sec |
| Prompt processing | 1,808 tokens/sec | 2,196 tokens/sec |
| Token generation | 62.7 tokens/sec | 58.8 tokens/sec |

These figures were recorded in my setup discussion. They are individual observations, not controlled benchmarks; the exact processing hardware and model storage location for these tests have not been verified.

I also confirmed the Ollama API was reachable with `qwen3:8b`. I initially attempted to use AnythingLLM, but installation errors involving Lemond and llama.cpp prevented that setup from completing. Instead, I continued with Open WebUI connected to Ollama. The model runtime worked independently of the interface, which helped me isolate problems without reinstalling a working runtime.

### Building and troubleshooting the assistant

I created a custom Ollama model configuration called `aivelle-local:latest`, using Qwen3 8B as its base. I configured its identity through a persistent model-level system prompt, then set up its profile and avatar in Open WebUI (0.14.3). This is configuration of an existing model, not training or fine-tuning.

| Component | Configuration |
| --- | --- |
| Model runtime | Ollama, local port 11434 |
| Chat interface | Open WebUI, local port 8080 |
| Model | `aivelle-local:latest` (Qwen3 8B base) |
| Context window setting | 4,096 tokens |
| Temperature | 0.7 |
| Diagnostic proxy | Python, local port 11435 |

When responses through the browser were unexpectedly slow but direct Ollama responses were fast, I investigated the requests sent to Ollama using a local Python logging proxy. The captured requests showed 32 injected tools and approximately 42,790 characters of tool-definition JSON alongside a configured 4,096-token context. Characters are not tokens, but the payload size provided a useful clue. After disabling Builtin Tools in the model profile, a short identity and personality test responded correctly, with approximately two seconds of reported thinking time. This was an individual observation, not an end-to-end latency benchmark.

I also encountered application unresponsiveness during the session and stopped testing. The cause of that issue has not been established, and sustained performance has not been verified.

### December 24–27: startup and memory testing

I created a startup script and desktop shortcut to simplify launching the assistant, although the shortcut still needed a full restart test. I also tested whether Aivelle could recall past conversations. It recognized my name and interests but included unsupported recollections, and the response took several minutes. That was an important lesson: a convincing response is not evidence of durable memory. I need to validate recall against known facts in separate conversations, and test retrieval against source documents.

My goal is to make the assistant portable using my ThinkPad P16s and Samsung T7 Shield external SSD, with the option of using it on my desktop. Portability, offline operation and document retrieval still need to be tested.

## Local image generation

I set up portable ComfyUI on Windows 11 and installed the Animagine XL 3.1 checkpoint. I used an SDXL text-to-image workflow to generate my first anime-style image locally.

| Component | Configuration |
| --- | --- |
| GPU | NVIDIA RTX 3060 Ti, 8 GB VRAM |
| System memory | 64 GB RAM |
| Interface | ComfyUI |
| Model | Animagine XL 3.1 (SDXL-based) |
| Resolution | 832 × 1216 |
| Sampling | Euler ancestral, normal scheduler |
| Steps / CFG | 28 / 7 |

My first successful image took approximately 22 seconds to generate. This was one reported run, not a controlled benchmark.

I've also been exploring pose guidance and image refinement, including SDPose, OpenPose ControlNet, Hand Detailer and RealESRGAN. Improving anatomy and isolating the effects of different workflow nodes are ongoing experiments rather than verified fixes.

### December 26–27: image editing and performance experiments

I separated my Animagine XL/SDXL generation workflow from a FLUX.1 Kontext Dev reference-image editing workflow, rather than combining multiple large model families into one graph. I experimented with quantized GGUF weights on the RTX 3060 Ti's 8 GB VRAM budget.

| FLUX Kontext test | Recorded duration | Approximate wall time per step |
| --- | ---: | ---: |
| 20 sampling steps | 164.30 s | 8.22 s |
| 12 sampling steps | 95.95 s | 8.00 s |

The recovered technical assessment records approximately 4.47 GB GPU memory and 2.18 GB system-memory offload, using a Q4_K_M FLUX Kontext model and Q4_K_M T5 encoder. These are documented observations, not independently reproduced measurements; the calculated wall-time-per-step figures include any run overhead.

I also examined ComfyUI console logs for SDXL generation, FaceDetailer and RRDBNet upscaling. Individual completed runs ranged from 38.54 to 521.30 seconds. One logged run with Qwen-based prompt expansion took 76.97 seconds; the logs did not establish which single component explained the entire difference. I'm learning to isolate graph branches and compare comparable workloads instead of treating every run as the same benchmark.

The global reference-image editing graph is in place. Precision masking and preserving full source resolution are still being worked on; a latent mask experiment produced an unwanted gray/noisy output, and the composite-mask test had not been wired through to the saved image at the last recovered checkpoint. I also received approval to access SAM 3.1 for future segmentation experiments. Download, installation and integration have not been verified.

## What I am learning

- How to deploy and test pretrained language and image models locally.
- How model-loading time differs from inference throughput.
- How to isolate problems between a model runtime, local API and application interface.
- How hardware, storage, model quantization and workflow settings affect local inference.
- How to evaluate model recall, distinguish unsupported claims from evidence, and use logs to investigate multi-stage GPU workflows.

## Next steps

- Resume from the working Aivelle/Open WebUI configuration, return the connection to the direct Ollama endpoint if still pointed at the diagnostic proxy, and verify stable performance.
- Test persistent conversation memory, voice and knowledge retrieval individually; these are not verified features.
- Verify model storage, offline operation and portability between computers.
- Test document retrieval on a small, non-sensitive sample before adding coursework.
- Test the startup shortcut and record cold versus warm end-to-end response time.
- Complete and validate mask compositing, then preserve original-resolution image regions; evaluate SAM 3.1 separately after confirming its installation.
- Save reproducible ComfyUI workflows and compare output changes with controlled settings. Aivelle-to-ComfyUI API orchestration remains planned.

I have not trained a model from scratch, completed a document-retrieval assistant or verified a secure offline deployment. This write-up is based on my setup discussions, reported results and a recovered diagnostic request log. The original workflow exports, screenshots and raw logs are not published here; additional ComfyUI console-log timings and reported workflow measurements were reviewed for this update.
