# Hosting review only

Both JSON files describe individual, disabled Cloudflare rules. The static website does not load them. They are not ruleset replacements. No zone credentials or deployment steps are included.

| File | Phase | Scope |
| --- | --- | --- |
| [https.draft.json](https.draft.json) | http_request_dynamic_redirect | Plain HTTP on the exact apex host. Use a fixed HTTPS host, preserve path and query. |
| [html.draft.json](html.draft.json) | http_response_headers_transform | HTTPS HTML on the apex host, excluding platform association paths. Replace conflicting values rather than appending duplicates. |

The HTML meta policy covers local styles, images and fonts, and denies scripts, forms and network connections. The HTTP policy also blocks framing. HSTS has a short trial lifetime and no subdomain directive. An explicit HSTS header, even a short one, does not remove the .app registry preload.

## Before a separately authorised change

1. Review existing redirects, response rules and origin certificates. Confirm both origin and edge support HTTPS with valid certificates. Check for mixed content, redirect loops and injected scripts. Review the GitHub Pages Enforce HTTPS option separately. Avoid duplicate rules and never replace an existing ruleset.
2. Check rule syntax, account capabilities and response ordering in the provider. Validate in an isolated test environment first. Review the root, English, privacy, terms, deletion, error pages and their existing extensionless paths. Confirm email links, the language switch, keyboard controls and navigation from both apps.
3. Check that a plain HTTP test request with a path and non-sensitive query stays on the same host and preserves both. Confirm that HTTPS requests do not loop. Check that the HTML response has one effective policy and cannot be framed. Verify the two HTTPS association URLs return their original JSON directly and that images and fonts still load.
4. Keep a copy of the existing settings. If a separately approved test fails, revert only its new rules. Consider the HSTS lifetime before increasing it.

References are the [GitHub Pages HTTPS guide](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https), [Cloudflare redirect rule format](https://developers.cloudflare.com/rules/url-forwarding/single-redirects/create-api/), [response header rule format](https://developers.cloudflare.com/rules/transform/response-header-modification/create-api/) and [MDN on frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors).
