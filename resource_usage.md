# Resource usage
(authored by agents unless marked 🧑)

Static check 2026-12-23 at 29a001e. Nothing was run for this check. Third-party code (NeMo, Torch, CTranslate2, sherpa-onnx, the NVIDIA runtime) was not audited.

Transcription is heavy on CPU and RAM and light on disk. Treat every run as a heavy job.

## Measured earlier, one whole meeting (AMI ES2004a) on CPU

From `docs/review/file-final-c765026.md` and `docs/review/recognizer-probes-20261014.md`, on a shared server and older commits:

- default multitalker: 234 s, 5.5 GiB peak RAM
- Whisper large-v3: 663 s, 6.3 GiB
- Qwen: 1,062 s, 13.6 GiB; this exceeds the 12 GB that oak allows for all heavy jobs together, so do not run it on oak

## CPU

- `--threads` defaults to 8 for files and 16 for live. Lower it on small or busy machines.
- `--threads` does not reach Nemotron or DiariZen speaker detection. Their thread counts are unknown, so limit cores from outside.
- A live stream keeps using CPU for as long as audio arrives.

## RAM

- The whole recording is decoded into RAM: about 230 MB per hour of audio.
- Recognition runs in chunks (90 s multitalker, 20 s Qwen), so model memory should not grow with length.
- Live input waits in an unbounded queue if recognition falls behind, at about 230 MB per hour of backlog.

## Disk

- A run reads the models and writes two small transcript files.
- First use downloads model weights to the Hugging Face cache. The setup commands also download and unpack archives. `scripts/setup-diarizen.sh` installs a second Torch build. Their total size is unknown.
- `scripts/ami-fixture.py` and `scripts/ami-meeting.py` download meeting audio and keep it.
- No loop that writes repeatedly was found.
