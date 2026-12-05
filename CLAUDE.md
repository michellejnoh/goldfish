# Goldfish — how to work on it
- Edit **src/index.html** (readable source) and **src/sw.js**. Never edit the root index.html / ko.js / sw.js by hand: they are built.
- Build: `python3 tools/build.py` (add `--three` only when the page starts using a new `THREE.*` class; add it to tools/three-entry.js first).
- The build moves the Korean table to ko.js, minifies the page, stamps BUILD into the page, version.json and the service worker.
