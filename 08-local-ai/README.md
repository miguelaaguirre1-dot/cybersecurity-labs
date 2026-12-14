# Building a local AI environment

**Independent project | December 2026 | In progress**

I wanted to learn how to run AI models on my own computer rather than relying entirely on online services. My longer-term goal is to build a personal assistant for studying and cybersecurity, alongside a local image-generation environment.

## What I've built so far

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

My first successful image took approximately 22 seconds to generate. This is a reported result from one run, not a controlled performance benchmark.

## What I'm learning

I'm learning how model checkpoints, prompts, sampling settings and hardware resources fit together in a local inference workflow. My next step is improving image consistency and understanding how changes to individual settings affect the output.

## Next steps

I plan to explore local language models and eventually develop a personal study and cybersecurity assistant. Those capabilities are not implemented yet. This project uses existing pretrained models; I have not trained a model from scratch.

This write-up is based on my setup discussion and reported successful generation. Original workflow exports, screenshots and benchmark logs are not included.
