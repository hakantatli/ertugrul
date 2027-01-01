# The Founding Cut — Ertugrul Production Repository

Production scripts, ComfyUI MiniMax-H3 Ref2VA prompts, episode analyses, narration scripts, manifests, character/location image references, thumbnails, and YouTube SEO packages for the *Ertugrul* series (`bolum1` root docs + `bolum2` through `bolum9`).

## Tracked Contents

- Root series files: `karakter-rehberi.md`, `ertugrul-bolum1-*.md`, `flow-prompts*.txt`, `seslendirme-*.txt/.md`, `youtube-seo-paketi.md`, channel branding assets, and `generate-voice*.mjs`.
- Per-episode folders (`bolum2/` .. `bolum9/`):
  - Python render, mixing, splitting, and prompt-compilation scripts (`*.py`).
  - TTS and dialogue generation scripts (`*.mjs`).
  - Analyses, scripts, prompts, SEO packages, and narration texts (`*.md`, `*.txt`, `*.json`).
  - Normalized character and location image references (`refs/*.png`, `refs/*.jpg`) and thumbnails (`thumbnails/*.jpg`).

## Excluded Contents

- Secrets (`.env.local`), `node_modules/`, and Python bytecode (`__pycache__/`).
- Rendered videos (`*.mp4`, `*.mov`, `*.mkv`, `*.webm`), model weights (`*.safetensors`, `*.pth`), and regenerable render/QA caches (`Sahne/`, `mix_work*/`, `ytsafe_work/`, `audio_audit/`, `check_frames/`, `last_frames/`).
- Uncompressed audio assets (`*.wav`, `*.mp3`, `*.flac`, `*.m4a`, ~794 MB across `bolum2`–`bolum9`); kept locally on disk and reproducible via each episode's `generate_*.mjs` scripts.
- Unrelated workspaces in the parent folder (`petunia_bolum1/`, `amerika-kurulus/`, `selahaddin/`, `osmanli/`, `music/`).

## Episode 9+ Pipeline Defaults

- UNet: `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`
- Turbo LoRA: `minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors` (`8 step`, `euler`/`simple`, `MiniMaxH3SigmaShift(12.0, 3.0)`)
- LoRA stack: `Cinematic.safetensors@0.40` + `h3-realism-people-t2v-i2v-r2v.safetensors@0.45` (+ `Bunny_weapon_combatV1.safetensors@0.30` on combat scenes)
- Resolution: `1024x576` native + post-production FFmpeg `scale=1280:720:flags=lanczos+accurate_rnd,cas=strength=0.22:planes=1,setsar=1`
- Extend transitions: Raw latent chaining via `ComfyUI-H3-Motion-Context` (`MiniMaxH3MotionContext`, `context_length="22"`, `audio_context_length=18`, `geiru_drop=False`, `match_tail=True`)
