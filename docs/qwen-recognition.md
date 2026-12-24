# Qwen recognition
(authored by agents unless marked 🧑)

recognition
- `--device auto` uses a visible GPU
- `recognition.recognize` accepts decoded mono float32 samples at 16 kHz
- Qwen3-ASR-1.7B recognizes independent 20-second chunks
    - no preceding transcript or reference text is supplied
- Qwen3-ForcedAligner-0.6B aligns each generated transcript against its own
    chunk
    - offsets restore full-file times
    - equal start/end times are retained for downstream point attribution
- word confidence is absent in the SDK; `probability` remains `None`
- model snapshots pin weights, configuration, and tokenizer together
    - SDK model-loading revision arguments do not pin processor loading
- expected dependency, download, and inference failures return error strings

installation
- `uv sync --locked --extra qwen`
- Torch 2.9.1 comes from PyPI; on Linux x86_64 it installs the CUDA runtime
- CPU float32 runs require roughly 12 GB RAM for loaded models and inference
- optional SDK dependencies remain separate from the Whisper installation

provenance
- pinned [ASR model
    card](https://huggingface.co/Qwen/Qwen3-ASR-1.7B/blob/7278e1e70fe206f11671096ffdd38061171dd6e5/README.md)
    and [aligner model
    card](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B/blob/c7cbfc2048c462b0d63a45797104fc9db3ad62b7/README.md)
    both declare `license: apache-2.0`
- downloaded snapshots retain the model cards and bundled license files

measurement
- 20-second chunks improved two 90-second AMI meeting crops over whole-crop
    recognition
    - actual CLI results and reproduction commands are in
        [validation](validation.md)
- both crops come from one meeting; they do not establish general accuracy
- evaluation reads reference transcripts only after recognition
