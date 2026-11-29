#!/usr/bin/env python3
"""Render the Markdown specification as an HTML page in the Pages artifact, not in the Git tree."""
import argparse
import html
import pathlib

import markdown2

REPOSITORY = 'https://github.com/josephgardner/retoob-feeds'
# The specification is a long-form reading surface, independent of the feed directory palette.
STYLE = """
:root {
  color-scheme: dark;
  background: #15181e;
  color: #e6edf3;
  --blue: #8ab4ff;
}
header { border-bottom-color: #657184; }
header > a:first-child { color: inherit; }
a:focus-visible { outline-color: #8ab4ff; }
header > a:first-child:focus-visible { background: transparent; }
main { max-width: 820px; overflow-wrap: anywhere; }
main h2 { margin-top: 2.5em; }
main p, main li { line-height: 1.6; }
table { border-collapse: collapse; margin: 1em 0; display: block; overflow-x: auto; }
th, td { border: 1px solid #657184; padding: 6px 10px; text-align: left; vertical-align: top; }
main code { color: #e6edf3; background: #28323f; border-radius: 4px; padding: 1px 4px; }
main a[id] { scroll-margin-top: 1rem; }
main a[id]:target code { outline: 2px solid var(--blue); outline-offset: 2px; }
main pre { color: #e6edf3; background: #1c232d; border: 1px solid #657184; padding: 14px; overflow-x: auto; }
main pre code { color: inherit; background: transparent; padding: 0; }
"""


def render(source, output, site_root="../"):
    root = html.escape(site_root, quote=True)
    text = source.read_text()
    title = text.splitlines()[0].lstrip('# ').strip()
    body = markdown2.markdown(text, extras=['tables', 'fenced-code-blocks', 'header-ids'])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
                      '<meta name="viewport" content="width=device-width,initial-scale=1">'
                      '<title>' + html.escape(title) + '</title>'
                      '<link rel="icon" href="' + root + 'favicon.svg" type="image/svg+xml" sizes="any">'
                      '<link rel="stylesheet" href="' + root + 'viewer.css">'
                      '<style>' + STYLE + '</style><header>'
                      '<a href="' + root + '"><img src="' + root + 'retoob-wordmark-dark.svg"'
                      ' alt="Retoob feed directory" width="166" height="36"></a>'
                      '<a href="' + REPOSITORY + '">GitHub repository</a>'
                      '</header><main>' + body + '</main></html>\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=pathlib.Path, required=True)
    p.add_argument('--output', type=pathlib.Path, required=True)
    p.add_argument('--site-root', default='../', help='URL from this page to the feed directory')
    args = p.parse_args()
    render(args.source, args.output, args.site_root)
