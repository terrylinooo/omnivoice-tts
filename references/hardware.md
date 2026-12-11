# Hardware and backends

`setup --backend auto` is the default. It selects CUDA when NVIDIA and `nvcc` are detected, Vulkan for other detected GPUs, and CPU otherwise. On macOS it selects Metal. Override with `--backend vulkan`, `setup --backend cuda` or `setup --backend cpu`.

For generation, backend selection starts with `--backend`, then the saved backend, `AUDIOCPP_BACKEND`, or `vulkan` (`metal` on macOS). If the script can identify the binary's compiled backend, it uses that backend.

## macOS

Setup builds audio.cpp with its Metal script (`scripts/build_metal.sh`) into `build/macos-metal-release`. Install the tools first:

```bash
xcode-select --install
brew install cmake ffmpeg
```

Or install audio.cpp from Homebrew. Setup then reuses that `audiocpp_cli` and only downloads the model:

```bash
brew tap 0xShug0/audio-cpp
brew trust 0xShug0/audio-cpp
brew install audio-cpp
```

## Measured speed

On Linux with an Intel Core Ultra 5 322 (integrated graphics), audio.cpp Vulkan and the 1.35 GB OmniVoice Q8 GGUF took 8–12 s per line for `say` and `design`, and about 18 s for `clone`. The Qwen3-0.6B-based diffusion model outputs 24 kHz audio.

audio.cpp reports a real-time factor of 0.31–0.35 for OmniVoice on Metal on an Apple M4 Pro.

The upstream Python package uses `pip install omnivoice` and offers the `omnivoice-demo` web demo.

## Paths and overrides

- `OMNIVOICE_TTS_HOME` (alias `OMNIVOICE_HOME`) overrides `~/.local/share/omnivoice-tts`, which holds `audio.cpp/`, `venv-tools/` and `state.json`.
- `AUDIOCPP_HOME` points to an existing checkout. Setup reuses a build for the selected backend with OmniVoice support, or rebuilds it while retaining detected model families.
- `AUDIOCPP_CLI` and `OMNIVOICE_MODEL` override the binary and model paths. `AUDIOCPP_REF` sets the revision for a new checkout (default and benchmark revision `d09b2d78`).
