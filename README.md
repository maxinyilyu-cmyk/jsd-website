# JSD Manufacturing website

Website files for Chengdu Jinshangde Mould Technology Development Co., Ltd. and Chengdu Jinshangjin Intelligent Technology Co., Ltd. (jsdmanufacturing.com).

## What is in this repository

| Folder | Contents | How to use it |
| --- | --- | --- |
| `wordpress/` | `jinshangde-wordpress-pages.xml`: six pages (Home, Capabilities, Industries, Quality, About, Get a Quote) as WordPress blocks. `build.py` regenerates the file. | WordPress: Tools → Import → WordPress → upload the .xml. Pages import as drafts. |
| `static-site/` | `index.html`: a one-page version of the homepage in plain HTML and CSS. | Open in a browser to preview, or upload to any web host. |
| `design-canvas/` | The original design draft made in Claude (`Main.dc.html`, `canvas.json`). | Reference only. |

## Still to fill in

Text in **[square brackets]** needs real information from the factory: certifications, machine sizes and tonnage, tightest tolerances, lead times, quote reply time and the company email address. Materials, CNC operations and surface finishes were filled in from the product sheets of December 2026. Each "[REAL PHOTO]" or "[ADD REAL PHOTO]" marks where a real workshop photo goes.

Use real photos only. Several images in the company materials carry a "豆包AI生成" (Doubao AI generated) watermark, including the CNC product sheets and earlier workshop photos; they should not be shown to customers as the actual factory or actual parts. The CAD renders of fan blades and housings can be used once the factory confirms the customers allow it.

## Notes

- Website copy uses US spelling ("mold", "molding"); the legal company name keeps "Mould".
- The quote form in `static-site/index.html` is a layout only and does not send anything. On WordPress, build it with the Forminator plugin.
