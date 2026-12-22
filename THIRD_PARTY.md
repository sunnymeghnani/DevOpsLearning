# Third-party content

## Lucide icons

The handbook's line icons come from [Lucide](https://github.com/lucide-icons/lucide), an open-source icon set, at version `1.91.0` (tag `1.91.0` of github.com/lucide-icons/lucide). The path data of the icons listed below is copied unchanged into `site_icons.py` and drawn through one hidden inline SVG sprite in the built pages; nothing is fetched from the network at build or read time. Lucide is distributed under the ISC License; the icons it derives from Feather also carry the MIT notice below. Both notices are reproduced in full from the `LICENSE` file at that tag.

The built pages also carry both notices: the full `LICENSE` text below is an HTML comment right before the icon sprite in `index.html` and `artifact.html`, and Home ends with the line "Icons: Lucide (ISC licence)".

Icons used (73). The built pages draw 72 of them; `file-text` is drawn only for a module missing from `build_site.MODULES` (the fallback icon):

`anchor`, `apple`, `app-window`, `arrow-up`, `clipboard-list`, `clock`, `cloud`, `cloud-sun`, `coffee`, `compass`, `construction`, `container`, `cpu`, `database`, `database-backup`, `factory`, `ferris-wheel`, `file-text`, `fire-extinguisher`, `flask-conical`, `gamepad-2`, `globe`, `graduation-cap`, `hammer`, `hard-drive`, `house`, `key-round`, `landmark`, `leaf`, `library`, `life-buoy`, `list`, `list-checks`, `lock`, `lock-keyhole`, `map`, `memory-stick`, `mic`, `package`, `plug`, `puzzle`, `radio-tower`, `refresh-cw`, `repeat`, `rocket`, `sailboat`, `satellite`, `scale`, `scan-eye`, `scan-search`, `scroll-text`, `search`, `server-cog`, `settings`, `shield`, `ship`, `ship-wheel`, `shuffle`, `signal`, `siren`, `sprout`, `square-terminal`, `target`, `telescope`, `terminal`, `timer`, `traffic-cone`, `tree-deciduous`, `trending-up`, `turtle`, `waypoints`, `wrench`, `zap`

### LICENSE (lucide-icons/lucide, tag 1.91.0)

```text
ISC License

Copyright (c) 2026 Lucide Icons and Contributors

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

---

The following Lucide icons are derived from the Feather project:

airplay, alert-circle, alert-octagon, alert-triangle, aperture, arrow-down-circle, arrow-down-left, arrow-down-right, arrow-down, arrow-left-circle, arrow-left, arrow-right-circle, arrow-right, arrow-up-circle, arrow-up-left, arrow-up-right, arrow-up, at-sign, calendar, cast, check, chevron-down, chevron-left, chevron-right, chevron-up, chevrons-down, chevrons-left, chevrons-right, chevrons-up, circle, clipboard, clock, code, columns, command, compass, corner-down-left, corner-down-right, corner-left-down, corner-left-up, corner-right-down, corner-right-up, corner-up-left, corner-up-right, crosshair, database, divide-circle, divide-square, dollar-sign, download, external-link, feather, frown, hash, headphones, help-circle, info, italic, key, layout, life-buoy, link-2, link, loader, lock, log-in, log-out, maximize, meh, minimize, minimize-2, minus-circle, minus-square, minus, monitor, moon, more-horizontal, more-vertical, move, music, navigation-2, navigation, octagon, pause-circle, percent, plus-circle, plus-square, plus, power, radio, rss, search, server, share, shopping-bag, sidebar, smartphone, smile, square, table-2, tablet, target, terminal, trash-2, trash, triangle, tv, type, upload, x-circle, x-octagon, x-square, x, zoom-in, zoom-out

The MIT License (MIT) (for the icons listed above)

Copyright (c) 2013-present Cole Bemis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Anatomy figure kit

The page `figures/linux-server.html` is drawn with the kit of the [anatomy](https://github.com/wheresryan22/anatomy) skill, distributed under the MIT License. `iso-kit.mjs`, `lathe.mjs`, `tube.mjs` and `audit.mjs` are copied unchanged into `figures/linux-server/kit/`; the scene, the text and the page script are the handbook's own. The kit's styles and drawing output are inside the built page, which carries the notice below as an HTML comment. Nothing is fetched from the network.

To rebuild the page after a change: `node figures/linux-server/build.mjs --audit`, then `node figures/linux-server/check.mjs`.

### LICENSE (wheresryan22/anatomy)

```text
MIT License

Copyright (c) 2026 Ryan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
