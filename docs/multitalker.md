# Multitalker recognition
(authored by agents unless marked 🧑)

estimated speaker activity
- Nemotron turns (file default) or DiariZen turns define target and
    competing-speaker masks at encoder frame times
- the file default masks frames whose Nemotron posterior reaches 0.3
    (`--activity-threshold`); DiariZen and live use hard turns, live from
    settled Nemotron turns
- overlapping turns activate both masks
- recognize each estimated speaker separately from the same mono recording
    - batch row = target speaker; texts matched one-by-one passes in
        six timing runs
    - at most 120 s of audio rows per pass:
        a 90-second file chunk runs one speaker per pass,
        a short live window all speakers
    - no enrollment audio, reference text, or
        reference speaker activity enters inference
- no detected turns returns an empty transcript

bounded recognition
- independent 90-second file chunks bound encoder memory
- native RNNT emission offsets produce word times at 80 ms resolution
    - validate offsets against actual encoder length,
        including padded final frames
    - clip valid emission times to the audio chunk bounds
    - estimates are not exact acoustic boundaries or forced alignments
    - 184 exact matched words in
        the first AMI crop had median start delay 0.60 seconds
    - variable delays and
        word ends spanning pauses prevent a justified constant correction
- preserve the target speaker on every recognized word
- sort delivered words by start time for readable output
- absent confidence remains `null`
- English only; Qwen remains available for other languages
- duplicated 180-second audio tests chunk offsets and label preservation
    - this does not establish accuracy on continuous long meetings

installation and provenance
- `uv sync --locked --extra multitalker`
- pinned NeMo source archive avoids its Git-source Torch index settings
- Torch 2.9.1 comes from PyPI; on Linux x86_64 it installs the CUDA runtime
- [model
    card](https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1/blob/8749fc71fd6e2d88ef230159bbf2aea69b524ee1/README.md)
    declares `license_name: nvidia-open-model-license`
    - [NVIDIA Open Model
        License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
- model revision and checkpoint filename are pinned in `multitalker.py`
- measured accuracy and reproduction commands are in
    [validation](validation.md)
