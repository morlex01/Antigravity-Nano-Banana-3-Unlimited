# Frequently Asked Questions

### 1. Does this remove Antigravity rate limits?
No. Provider-side rate limits are still enforced.

### 2. Does it unlock unlimited Nano Banana 3 generations?
No. Image generation requires legitimate access to a supported service and its available credits.

### 3. Why call the project Unlimited?
Because the workflow is extensible: use templates, history, and your own authorized tools without locking prompts into one interface.

### 4. Is this an official Google project?
No. Independent community toolkit, no affiliation.

### 5. Does the CLI generate images?
No. It generates reusable image briefs for tools you already use.

### 6. Do I need an API key?
Not for the included CLI. Future optional provider integrations may require one.

### 7. Does this use private or reverse-engineered APIs?
No.

### 8. Is there any telemetry?
No. The CLI makes no network requests.

### 9. What gets saved?
Only local metadata: UTC timestamp, subject, preset, aspect ratio, and your cost estimate.

### 10. Where is history stored?
In `.studio-history.jsonl`, which is ignored by Git.

### 11. Are prompts or image results uploaded?
No, unless you explicitly paste them into a third-party service yourself.

### 12. What happens when the provider reaches its quota?
The provider may refuse more requests. The local CLI will still build prompts, but will not bypass that refusal.

### 13. Can I use another image model?
Yes, by manually pasting the generated brief into a service you are authorized to use.

### 14. Can I customize styles?
Yes. Edit `presets/visual-presets.json`. Keep the four fields: `goal`, `composition`, `lighting`, `details`.

### 15. Does the cost tracker report actual Google billing?
No. You enter an estimate manually.

### 16. Can I run it on Windows or macOS?
Yes, with Python 3.10+ installed.

### 17. Does it install browser extensions or modify Antigravity?
No. It does not touch the Antigravity application or its configuration.

### 18. Can I use generated briefs commercially?
The project code is MIT licensed. Your image provider's usage rights, service terms, and applicable law govern images you create there.

### 19. Is "Nano Banana 3" guaranteed to be an official model/API name?
No. Names and availability must be checked against current official documentation before making provider-specific claims.

### 20. How can I contribute?
Open an issue or pull request with examples, tested improvements, or new compatible presets.
