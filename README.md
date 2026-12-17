# SiteReady Website Audit (Dify tool plugin)

Give your agent or workflow a launch checklist for any public website. One tool, **Audit website**, returns a prioritized Markdown fix list:

- **TLS certificate**: expiry, hostname, chain, key strength, TLS versions
- **Security headers** and cookie flags, with a letter grade
- **Redirects**: http/https, www, chains, loops, canonical tag
- **Email spoofing protection**: SPF, DKIM, DMARC
- **AI crawler access**: what `robots.txt` blocks, sitemap, `llms.txt`

## Setup
Install the plugin. No API key or account is needed.

## Usage
- **Agent**: add the tool, then ask "Audit example.com and tell me what to fix first".
- **Workflow / Chatflow**: add the *Audit website* node, set `Domain`, and optionally `What to check`. The report is in the node's `text` output. Schedule the workflow to watch certificate expiry or DMARC on your domains.

## Requirements and limits
- Your Dify instance needs outbound HTTPS access to `siteready.marginnotes.me`.
- Free limit: 20 audits per day per calling IP address. On Dify Cloud, many users can share an IP address, so the limit can be reached sooner.
- Public domains only. Private and internal addresses are refused.

## Source, support, privacy
- Source: https://github.com/wiks-sq/dify-siteready
- Server source (MCP): https://github.com/wiks-sq/siteready-mcp
- Contact: https://github.com/wiks-sq/dify-siteready/issues
- Privacy: [PRIVACY.md](PRIVACY.md)

---

Free and open source. If it saves you time, you can [buy me a coffee](https://buymeacoffee.com/wikssq) ☕
