# Easier Apply for LinkedIn

> _Not affiliated with, endorsed by, or sponsored by LinkedIn Corporation. "LinkedIn" and "Easy Apply" are trademarks of LinkedIn Corporation._

A tiny Chrome extension that makes LinkedIn's Easy Apply actually easy — by auto-unchecking the "Follow [Company]" checkbox that LinkedIn pre-checks on the submission page. No more scrolling down to uncheck before every submit.

## Why

LinkedIn's Easy Apply final page silently opts you in to following every company you apply to. That clutters your feed and adds friction (scroll, uncheck, then submit). This extension removes the friction — the box is unchecked the moment the page renders.

## Install (development)

1. Clone or download this repo.
2. Open `chrome://extensions` (or `edge://extensions`).
3. Enable **Developer mode** (top right).
4. Click **Load unpacked** and select the `easier-apply` folder.
5. Apply to any LinkedIn job via Easy Apply — the follow box is unchecked when you reach the review page.

## Install (Chrome Web Store)

_Coming soon._

## How it works

A content script registers a `MutationObserver` at `document_start`. When LinkedIn injects the Easy Apply review modal, the observer detects the follow checkbox by stable signals (input `id`/`name`/`aria-label` or label text containing "follow") and unchecks it using the native `HTMLInputElement.checked` setter, then dispatches `input` and `change` events so React updates its internal state.

This avoids the common pitfall where `checkbox.checked = false` is silently overwritten on the next React render.

## Privacy

The extension does not collect, transmit, or store any data. It runs entirely client-side on `linkedin.com` and only modifies a single checkbox state. No analytics, no network requests, no permissions beyond the content script match pattern.

Full policy: [PRIVACY.md](PRIVACY.md).

## Project layout

```
easier-apply/
├── manifest.json           # MV3 manifest
├── content.js              # the entire extension (single content script)
├── icons/                  # 16/48/128 px PNGs
├── tools/
│   ├── generate-icons.py   # rebuilds placeholder icons (Pillow)
│   └── build.py            # packages the Web Store upload zip
├── CHANGELOG.md
├── LICENSE
├── PRIVACY.md
└── README.md
```

## Development

The extension is a single content script — no build step, no dependencies.

To regenerate the placeholder icons (requires [Pillow](https://pillow.readthedocs.io/)):

```bash
pip install pillow
python tools/generate-icons.py
```

Replace these icons with branded artwork before submitting to the Chrome Web Store.

To package the extension for upload to the Web Store:

```bash
python tools/build.py
```

The zip lands at `build/easier-apply-v<version>.zip` and contains only the runtime files (manifest, content script, icons).

## Limitations

- The "follow" detection uses a case-insensitive English match. Non-English LinkedIn locales may need a localized term added to the detection list in `content.js`.
- If LinkedIn ever stops pre-checking the box (the desired outcome), the extension will simply no-op.

## License

MIT — see [LICENSE](LICENSE).
