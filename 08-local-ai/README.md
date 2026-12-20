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

## What I am learning

- How to deploy and test pretrained language and image models locally.
- How model-loading time differs from inference throughput.
- How to isolate problems between a model runtime, local API and application interface.
- How hardware, storage and workflow settings affect local inference.

## Next steps

- Resume from the working Aivelle/Open WebUI configuration, return the connection to the direct Ollama endpoint if still pointed at the diagnostic proxy, and verify stable performance.
- Test persistent conversation memory, voice and knowledge retrieval individually; these are not verified features.
- Verify model storage, offline operation and portability between computers.
- Test document retrieval on a small, non-sensitive sample before adding coursework.
- Save reproducible ComfyUI workflows and compare output changes with controlled settings.

I have not trained a model from scratch, completed a document-retrieval assistant or verified a secure offline deployment. This write-up is based on my setup discussions, reported results and a recovered diagnostic request log. The original workflow exports, screenshots and raw benchmark logs are not included.
