# Troubleshooting

- **Missing `audiocpp_cli`, missing model, or build without OmniVoice.** Run `setup` to show the plan, then `setup --yes` after approval. Use `doctor --json` for machine-readable status and `setup --json` for the plan.
- **Missing Vulkan headers or `glslc`.** Install Vulkan headers and shaderc, or set `VULKAN_SDK=/path/to/sdk` after unpacking the SDK. Setup adds its `include`, `lib` and `bin` to `CPATH`, `LIBRARY_PATH` and `PATH`.
- **OpenCC is missing.** Setup installs `opencc-python-reimplemented` in `venv-tools/` if no system command or Python module is available.
- **Only raw WAV.** Install ffmpeg for post-processing.
- **Voice changes between takes.** Reuse the seed from `manifest.json` or use `design` or `clone`.
- **Misread words or unsupported language.** See [text and languages](text-and-languages.md).

## GPU_NOT_VISIBLE

If the GPU works in a normal terminal, the agent's sandbox may be hiding it. Approve the same command outside the sandbox when asked, or switch to CPU with `setup --backend cpu --yes` after reviewing the plan.

For a persistent Codex rule, run `python3 scripts/omnivoice_tts.py codex-rule` from the skill directory. The command below uses the default install path.

```sh
python3 ~/.agents/skills/omnivoice-tts/scripts/omnivoice_tts.py codex-rule
```

The rule allows this script to run outside the sandbox without prompting. Review the output, save it as `~/.codex/rules/omnivoice-tts.rules` and restart Codex.
