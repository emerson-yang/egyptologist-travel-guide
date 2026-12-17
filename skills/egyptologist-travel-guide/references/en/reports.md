# Portable reports

Use the skill directory as the base and replace TASK with a writable absolute directory outside the installation. A report requires Python and Pillow. HEIC additionally needs pillow-heif or heif-convert. Prefer the original visual input when available. With no runtime, present the same regions inline. Do not promise a generated file without creating it.

```sh
python scripts/field.py --log TASK/time.jsonl mark start
python scripts/field.py --log TASK/time.jsonl prepare TASK/input.heic TASK/view
python scripts/field.py --log TASK/time.jsonl mark first-reply-upper-bound
python scripts/render_photo_report.py TASK/data.json TASK/view/upright.jpg TASK/report.html --log TASK/time.jsonl
python scripts/field.py --log TASK/time.jsonl summary
```

Use a new directory and log for each task. CSV includes interval, elapsed and measured tool seconds. Mark external searches and delivery separately. Overlapping tasks are not additive.

## Input

Provide UTF-8 JSON with lang, title, summary, limits, version, date and regions. Optional background and sources. Each source has title and HTTP(S) url. Each region has a unique ASCII id, upright pixel box [left, top, right, bottom], title, status, text and preferably direction, evidence and sources. Keep uncertainty in the visible text. For detailed work, prepare a separate JSON map of every region ID to a nonempty list of neutral phrases to check in that region. Add --review TASK/review.json. A mention of an unresolved epithet may be appropriate. Never add unsupported readings just to pass. Add --check when Node and Playwright Chromium are available. Otherwise verify with the available browser and disclose limitations.

## Language and voice

For an in-page selector pass --alternate TASK/fr.json once per extra language. Supply complete, translated report data with a distinct lang and identical IDs, region order, boxes and source URLs. Only include translations requested or verified. The renderer embeds the original images once. Reuse evidence and uncertainty. No browser translation or network is required. Without JavaScript only the primary language remains available.

Read aloud speaks the current summary or selected region after a user click. Stop ends playback. A matching local device voice is required. No cloud speech fallback. For a narrated tour use short natural sentences, identify the visual anchor, explain why it matters and state any uncertainty. Avoid speaking raw catalogue codes unless asked. For mobile sharing transfer the complete file and check permissions first.
