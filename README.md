# IEEE MBITS Student Branch Website

Official website for the **IEEE Student Branch at Mar Baselios Institute of Technology and Science (MBITS)**, Kothamangalam, Kerala — [ieeembits.com](https://ieeembits.com).

## Pages

| Page | Description |
| --- | --- |
| `index.html` | Landing page with hero, about section, animated stats, IEEE benefits marquee, join CTA, FAQ, and contact section. |
| `execom.html` | Office Bearers directory with filter tabs for the Student Branch and its chapters/affinity groups (IEEE MBITS SB, SPS SBC, CS SBC, WIE AG, CASS SBC, Sensors Council) and interactive profile modals. |
| `events.html` | Activities & events grid dynamically populated and sorted by date via `script.js`. |
| `gallery.html` | Masonry photo gallery loaded via `gallery-script.js`. |
| `join.html` | Membership & support page featuring an embedded document flipbook and a support request form. |
| `flipbook.html` | Standalone viewer/flipbook for `join.pdf`. |

## Tech Stack

- **Frontend:** HTML5, CSS3 (`style.css`), vanilla JavaScript (`script.js`, `gallery-script.js`)
- **Typography & Icons:** Google Fonts (`Orbitron`, `Exo 2`, `Rajdhani`, `Space Grotesk`) and Font Awesome 6.4
- **Backend / Serverless Function:** Cloudflare Pages Function (`functions/api/send-email.js`) sending support form submissions via the [Resend](https://resend.com/) API
- **SEO & Metadata:** Open Graph, Twitter Card, canonical URL, and JSON-LD `Organization` structured data

## Project Structure

```text
.
├── index.html                  # Home page
├── execom.html                 # Office bearers page
├── events.html                 # Activities & events page
├── gallery.html                # Photo gallery page
├── join.html                   # Join / support page
├── flipbook.html               # Support document flipbook viewer
├── style.css                   # Main stylesheet
├── script.js                   # Shared UI logic, execom modal, events, benefits, chatbot (optional)
├── gallery-script.js           # Gallery rendering logic
├── functions/
│   └── api/
│       └── send-email.js       # Cloudflare Pages Function for the support form (Resend)
├── events/                     # Event posters and images
├── execom/                     # Office bearer portraits
├── gallery/                    # Gallery photos
├── logo/                       # Society and chapter logos
├── IEEE MBITS.png              # Student Branch logo & favicon
├── join.pdf                    # Support / membership document
├── .dev.vars.example           # Example environment variables for local Wrangler testing
└── google6e3a065ba2411ef4.html # Google Search Console verification file
```

## Local Development

### Static Preview

Since this is a static HTML/CSS/JS site, you can serve the root directory with any local HTTP server:

```bash
# Using Python
python -m http.server 8000

# Or using Node.js
npx serve .
```

Then open `http://localhost:8000` in your browser.

### Testing the Support Form API Locally

The support request endpoint (`POST /api/send-email`) runs as a Cloudflare Pages Function.

1. Copy `.dev.vars.example` to `.dev.vars` (gitignored) and fill in your credentials:
   ```env
   RESEND_API_KEY=re_xxxxxxxxxxxxxxxxxxxxxxxxx
   RESEND_FROM_EMAIL=IEEE SB MBITS <noreply@ieeembits.com>
   TO_EMAILS=ieeesbmbits@gmail.com,ieeesbmbits@mbits.ac.in
   ```
2. Run locally with Wrangler:
   ```bash
   npx wrangler pages dev .
   ```

## Deployment & Environment Variables

When deploying to **Cloudflare Pages**, configure the following variables/secrets under **Settings → Variables and Secrets**:

| Variable | Required | Description |
| --- | --- | --- |
| `RESEND_API_KEY` | Yes | API key for the Resend email service. |
| `RESEND_FROM_EMAIL` | No | Sender address (defaults to `IEEE SB MBITS <noreply@ieeembits.com>`). |
| `TO_EMAILS` | No | Comma-separated recipient addresses (defaults to `ieeesbmbits@gmail.com,ieeesbmbits@mbits.ac.in`). |

## Optional AI Chatbot

`script.js` includes an `initAIChatbot()` helper configured with a placeholder `GEMINI_API_KEY` and `gemini-2.0-flash`, while its markup in `index.html` is currently commented out. Do not commit real API keys to client-side code; proxy requests through a server/Pages Function if enabling it in production.

## Contact

- **Website:** https://ieeembits.com
- **Email:** ieee.mbits@gmail.com
- **Instagram:** [@ieee_mbits](https://www.instagram.com/ieee_mbits)
- **LinkedIn:** [IEEE MBITS](https://www.linkedin.com/company/ieee-mbits)
- **YouTube:** [@ieeembits](https://www.youtube.com/@ieeembits)
