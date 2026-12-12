# ProxyLane Skills

[![skills.sh](https://skills.sh/b/ProxyLane/skills)](https://skills.sh/ProxyLane/skills)
[![tests](https://github.com/ProxyLane/skills/actions/workflows/tests.yml/badge.svg)](https://github.com/ProxyLane/skills/actions/workflows/tests.yml)

Practical agent skills from [ProxyLane](https://proxylane.dev?utm_source=github&utm_medium=referral&utm_campaign=agent-skills&utm_content=readme) for proxies, scraping and browser automation. `web-scraping` and `proxy-setup` work with any proxy provider (you supply the endpoint and credentials privately); `proxylane-mcp` and `proxylane-api` connect a ProxyLane account directly to your agent.

| Skill | Ask your agent | What it does |
| --- | --- | --- |
| [`web-scraping`](skills/web-scraping/SKILL.md) | “Scrape these product pages through my proxy.” “Why does this site return 403?” | Picks the cheapest tool that works (Scrapling, Crawl4AI, Patchright, Camoufox, HeadlessX), wires the proxy, classifies every page and escalates one change at a time |
| [`proxy-setup`](skills/proxy-setup/SKILL.md) | “Set up my residential proxy in Python and verify the exit IP.” | Configures HTTP or SOCKS5 for curl and Requests, verifies the exit and diagnoses 407s, timeouts and TLS errors |
| [`proxylane-mcp`](skills/proxylane-mcp/SKILL.md) | “Connect ProxyLane MCP and set up 20 checked sticky sessions for Octo Browser.” | Connects `https://proxylane.dev/mcp` over OAuth 2.1, verifies Scamalytics fraud scores (`max_score: 25`), exports antidetect/URL fleets and quotes static Native ISP IPs |
| [`proxylane-api`](skills/proxylane-api/SKILL.md) | “Give each of my 5 offices 100 GB.” “Who is running out of traffic?” | Runs a ProxyLane account through its API: traffic balance, a sub-user per office, teammate or client, moving GB, proxy lists and usage reports |

## Install

```sh
npx skills add ProxyLane/skills --skill web-scraping
npx skills add ProxyLane/skills --skill proxy-setup
npx skills add ProxyLane/skills --skill proxylane-mcp
npx skills add ProxyLane/skills --skill proxylane-api
```

For Codex, globally: add `--agent codex -g -y`.

## web-scraping

[![The cheapest tool that works, climb only when a verdict says so](assets/web-scraping-ladder.png)](skills/web-scraping/SKILL.md)

The skill keeps a scraper on the cheapest rung that returns the data, because a browser costs more traffic than a request and residential traffic is billed per GB. Two bundled scripts use the standard library for HTTP(S); SOCKS checks need the optional `requests[socks]` package:

- [`proxy_doctor.py`](skills/web-scraping/scripts/proxy_doctor.py) checks a proxy before anything depends on it: exit IP, country, timezone, network owner, and whether a sticky session holds. It prints the `timezone_id` and `locale` a browser on that session should use, and never prints credentials.
- [`verdict.py`](skills/web-scraping/scripts/verdict.py) names every fetched page `ok`, `captcha`, `block`, `empty` or `error`, with the vendor when it recognizes one (Cloudflare, DataDome, PerimeterX, Akamai, Imperva, AWS WAF, Google). A challenge page is never saved as data.

```sh
# Load PROXY_URL privately with the provider's documented session template first
python3 skills/web-scraping/scripts/proxy_doctor.py --session job01 --probes 4 --interval 15
python3 skills/web-scraping/scripts/verdict.py page.html --status 200 --expect "Add to cart"
```

Per-tool references cover current releases: [Scrapling 0.4.15](skills/web-scraping/references/scrapling.md), [Crawl4AI 0.9.4](skills/web-scraping/references/crawl4ai.md), [Patchright 1.63.0](skills/web-scraping/references/patchright.md), [Camoufox 0.5.8](skills/web-scraping/references/camoufox.md) and [HeadlessX 2.1.2](skills/web-scraping/references/headlessx.md). The Scrapling, Crawl4AI, Patchright and Camoufox examples were run through a residential sticky session on 2026-10-07; the HeadlessX page is checked against its source.

The doctor refuses system proxy bypass rules that would send a probe directly. Geo endpoints (`ipinfo.io`, with `ipwho.is` as fallback) see the exit IP; a geo response estimates location and network owner, and a few matching probes do not guarantee future sticky stability.

The skill keeps clear limits: public data or accounts the user controls, polite rates, and no CAPTCHA-solving services. When two engines and two exits are both challenged, it stops and reports.

## proxy-setup

[![Proxy setup, made clear](assets/proxy-setup-cover.png)](skills/proxy-setup/SKILL.md)

Start with one verified proxy connection, then use it in your application. The skill collects the connection details without asking for passwords in chat, chooses rotating or sticky behavior, verifies one small request with curl or Python Requests, and walks the first failure to its cause. Full instructions: [`SKILL.md`](skills/proxy-setup/SKILL.md).

## proxylane-mcp

Connect `https://proxylane.dev/mcp` over Streamable HTTP + OAuth 2.1 in Claude Code, Codex or Cursor with no API keys in chat. The agent checks `get_account`, resolves valid location codes with `residential_list_locations`, pre-checks every sticky session via `residential_check_connection` (`ok: true`, `max_score: 25`, UDP/WebRTC parity), and exports connections in `octo`, `adspower`, `dolphin` or `url` format — or quotes and exports static Native ISP IPs with explicit confirmation before any spend or mutation. Full instructions: [`SKILL.md`](skills/proxylane-mcp/SKILL.md).

## proxylane-api

For any ProxyLane account. Create a key in the dashboard under **Settings** → **API keys** (or **API** in the sidebar), load it as `PROXYLANE_API_KEY`, and the agent can check and buy traffic, open a sub-user for each office, teammate or client, move GB between the balance and sub-users, pause or delete sub-users, generate proxy lists and report usage. The bundled [`proxylane.py`](skills/proxylane-api/scripts/proxylane.py) uses the standard library, sends idempotency keys for every purchase or traffic move, and never prints the API key. The agent asks before it spends the balance or deletes a sub-user. Full instructions: [`SKILL.md`](skills/proxylane-api/SKILL.md).

The former `proxylane-reseller` skill now points here; its `PROXYLANE_RESELLER_KEY` still works.

## Development

```sh
python3 -m unittest discover tests
```

Tests run offline against fixtures. Issues and pull requests are welcome; a failing page with the tool version, the verdict and steps to reproduce helps most.

[Website](https://proxylane.dev?utm_source=github&utm_medium=referral&utm_campaign=agent-skills&utm_content=readme) · [Documentation](https://docs.proxylane.dev?utm_source=github&utm_medium=referral&utm_campaign=agent-skills&utm_content=readme) · [MCP server](https://proxylane.dev/mcp-access?utm_source=github&utm_medium=referral&utm_campaign=agent-skills&utm_content=readme) · [skills.sh](https://skills.sh/ProxyLane/skills)

## License

Skill instructions, scripts and examples: [MIT](LICENSE). ProxyLane branding remains the property of ProxyLane.
