# MXI

Mathematics x Intelligence.

[Website](https://mxiteam.github.io/)

## MXI-RoboICL

The article at `MXI-RoboICL/index.html` is a static HTML, CSS, and browser-JavaScript
page. The homepage's **MXI-RoboICL** project links to `./MXI-RoboICL/`.

The existing GitHub Pages configuration publishes `main` from the repository
root. After merging and the normal Pages deployment, the article is available at
<https://mxiteam.github.io/MXI-RoboICL/>. No separate application server, build step,
package installation, or deployment service is needed.

The article's images, fonts, Three.js modules, robot meshes, motion data, English
captions, and 1080p/4K films are included under `assets/`. All runtime asset paths
are relative to this repository; the page does not depend on a personal website
or external CDN. The interactive illustrations run in the browser with WebGL.

## SimWorld research article

The homepage project links to `/simworld/` (English) and `/simworld/zh/` (Chinese). The article shares the homepage logo, typography, and persisted light/dark theme. The homepage particle animation and other projects are unchanged.

Edit `simworld/editorial/content.json` and run `python3 simworld/editorial/build.py` to regenerate both languages. Article styles are in `simworld/article.css`; the interactive figure styles are scoped in `simworld/diagram.css`. Media provenance and the archived leaderboard snapshot are recorded in `simworld/SOURCE_MANIFEST.json`.

Preview with `python3 -m http.server 18769 --bind 127.0.0.1` from this directory.
