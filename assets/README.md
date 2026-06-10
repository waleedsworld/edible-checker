# Demo assets

Media captured from the app running locally.

| File | What it shows |
| ---- | ------------- |
| `demo.gif` | The full flow: home screen, image selected with preview, analyzing, and the verdict popup. |
| `screenshot.png` | A single still of the verdict popup. |

## How these were captured

The Flask app was started locally and driven with a headless browser
(Chromium). The frames come from the real, unmodified UI in
`templates/index.html`.

The sample image is a simple rendered apple, and the verdict text shown is a
representative example — the capture runs without a live `GROQ_API_KEY`, so the
`/analyze` response is a stand-in rather than a real model call. Everything else
(layout, styling, upload preview, loading state, popup) is the genuine app.
