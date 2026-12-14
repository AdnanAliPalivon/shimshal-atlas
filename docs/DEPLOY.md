# Deploying Shimshal Atlas

The app is a folder of static files (`app/dist/` after `npm run build`). It needs no server, database or paid API. Hosting it publicly is the owner's decision and uses the owner's own account, so the owner keeps control of the domain and data.

## Where it is published now

**GitHub Pages**, from the public repository `AdnanAliPalivon/shimshal-atlas-site`, which holds only the built website. This source repository stays private.

Address: https://adnanalipalivon.github.io/shimshal-atlas-site/

To publish a new version:

```bash
cd app
npm run publish    # builds, runs the data tests, and pushes dist/ to the site repository
```

GitHub Pages updates within a minute or two.

## Other options (all have a free tier that fits this app)

| Host | Cost for this app | Notes |
|---|---|---|
| **Cloudflare Pages** | Free | Unlimited bandwidth on the free plan, fast in South Asia. Connect the GitHub repo (build command `cd app && npm ci && npm run build`, output `app/dist`) or upload `dist/` with `npx wrangler pages deploy app/dist`. |
| **Netlify** | Free (100 GB/month) | Drag-and-drop `dist/` or connect the repo with the same settings. |
| **GitHub Pages** | Free for public repositories; needs a paid plan for private ones | This repository is private, so Pages would need GitHub Pro or a separate public repo for the built site. |

The pictures total about 37 MB and the app shell about 1 MB, so traffic stays well inside free limits.

## Checklist before going live

1. `cd app && npm ci && npm test && npm run build && npx playwright test`
2. Deploy `app/dist/` to the chosen host over HTTPS (required for install and offline use).
3. On an iPhone: open the address in Safari → Share → Add to Home Screen. Open it from the home screen, browse a few pages, switch to aeroplane mode and check that those pages still open.
4. On Android: Chrome offers "Install app" from the menu.

## Updating

Change the catalogue in `data/`, then rebuild and redeploy. Installed copies pick up the new version the next time they are opened online.
