# Practical creative workflows

## Workflow A: consistent character turnaround

1. Choose the `character-sheet` preset.
2. Describe the same clothing, anatomy, and accessories clearly.
3. Use `3:2` or `16:9` when multiple views need room.
4. Generate a brief and paste into your image creation tool.
5. Evaluate silhouette and cross-view consistency before attempting more renders.

```bash
python3 studio.py --preset character-sheet --subject "hooded desert mechanic, blue scarf, brass prosthetic arm" --aspect-ratio 3:2 --output character.txt
```

## Workflow B: product campaign

1. Start with `product-shot`.
2. Freeze product identity and lighting.
3. Vary only background, camera angle, or props per iteration.
4. Use local history to compare estimated costs.

## Workflow C: cinematic storyboard

1. Start with `cinematic`.
2. Describe scene geometry and subject movement.
3. Reuse a consistent palette and camera vocabulary for consecutive frames.
4. Review each frame for continuity before using it as a reference for the next.

## Workflow D: social visuals

1. Start with `thumbnail` and a single visual idea.
2. Reserve space for headlines instead of asking the image model to reproduce precise text.
3. Add typography in a design editor to ensure correctness.
4. Export in the platform's required size.

## Limit management checklist

- Be specific in the first prompt.
- Save strong prompts and re-run only when necessary.
- Avoid accidental duplicate requests.
- Inspect provider dashboards for real usage and limits.
- Never distribute authentication tokens or attempt to evade provider policies.
