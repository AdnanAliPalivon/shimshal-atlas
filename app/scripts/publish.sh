#!/usr/bin/env bash
# Builds the atlas and publishes ONLY the built website (dist/) to the public site repository,
# which GitHub Pages serves. The source repository, research notes and raw catalogue stay private.
#
# Usage (from app/):  npm run publish
set -euo pipefail
cd "$(dirname "$0")/.."

SITE_REPO="${SITE_REPO:-https://github.com/AdnanAliPalivon/shimshal-atlas-site.git}"
SRC_COMMIT="$(git rev-parse --short HEAD)"

npm run build
npx vitest run --reporter=dot

# Safety: the public site must not contain raw catalogue files or research notes.
if find dist -name '*.md' -o -name '*-sources.json' -o -name 'registry.json' | grep -q .; then
  echo "Refusing to publish: dist contains research files." >&2; exit 1
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp -R dist/. "$TMP/"
touch "$TMP/.nojekyll"   # serve files as they are
cd "$TMP"
git init -q -b main
git add -A
git -c user.name="Shimshal Atlas publisher" -c user.email="publisher@users.noreply.github.com" \
  commit -qm "Publish atlas (source ${SRC_COMMIT})"
git push -q --force "$SITE_REPO" main
echo "Published source ${SRC_COMMIT} to ${SITE_REPO}"
