#!/usr/bin/env python3
"""Retired. This script is behind the live site and once wrote the wrong legal name.

Do not regenerate pages from it. The source of the public site is:

    tools/bodies.py   page copy
    tools/chrome.py   shared head, navigation, and footer
    assets/site.css
    assets/site.js

Write the HTML with:

    python3 tools/render.py

Hand edits to the generated HTML will be overwritten the next time render.py runs.
Edit the files above instead. Legal page bodies stay in privacy.html, terms.html,
cookies.html, accessibility.html, and sms-alerts.html. render.py keeps those
bodies and only refreshes the chrome.
"""
import sys

sys.stderr.write(
    "tools/build.py is retired and will not write files.\n"
    "Edit tools/bodies.py and run: python3 tools/render.py\n"
)
sys.exit(1)
