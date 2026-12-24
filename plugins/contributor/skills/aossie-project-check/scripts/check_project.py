#!/usr/bin/env python3
"""Check a project against AOSSIE's project requirements, without running any of its code.

Reads the requirement tables from Info/ProjectRequirements.md, checks what a machine can verify, and
prints a draft ProjectStatus.md. Everything else is left as "Not checked", with a hint, for the
agent or person who completes the report. Python standard library only.

  python3 check_project.py --path . --repo AOSSIE-Org/PictoPy --types desktop,web --url https://...

It only reads files and sends GET requests (GitHub's API, links in the README, the given site).
Set GITHUB_TOKEN to avoid GitHub's low limit for anonymous requests; it is sent to api.github.com
only.
"""
import argparse
import datetime
import html
import html.parser
import ipaddress
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REQUIREMENTS = "https://raw.githubusercontent.com/AOSSIE-Org/Info/main/ProjectRequirements.md"
TYPES = {  # project type -> prefixes of the requirement IDs that apply
    "web": ["WEB"], "contracts": ["SC"], "dapp": ["DAPP", "WEB"], "mobile": ["MOB"],
    "desktop": ["DESK"], "library": ["PKG"], "server": ["SRV"], "p2p": ["P2P"],
    "llm": ["LLM"], "bot": ["BOT"],
}
ALWAYS = ["BRAND", "REPO", "CODE", "TEST", "AUDIT", "SEC", "LAUNCH"]
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", "out", "target", ".venv", "venv",
             ".next", ".svelte-kit", ".dart_tool", "Pods", "coverage", "__pycache__"}
MAX_FILES, MAX_BYTES, MAX_LINKS, TIMEOUT = 50_000, 1_000_000, 80, 15
MET, NOT_MET, UNCHECKED, PERSON = "Met", "Not met", "Not checked", "Needs a person"
TODO = re.compile(r"\bTODO\b|\{repo\}")
SAAS = re.compile(r"walletconnect|reown|web3modal", re.I)


def cell(text):
    """Make untrusted text safe for one Markdown table cell."""
    text = re.sub(r"[^\x20-\x7e\u00a0-\u024f]", " ", str(text))
    text = text.replace("|", "/").replace("`", "'").replace("<", "(").replace(">", ")")
    return re.sub(r"\s+", " ", text).strip()[:300]


# --- network ---------------------------------------------------------------------------------

def is_public(url):
    """True if the URL is http(s) and all its addresses are public (no localhost or LAN)."""
    try:
        parts = urllib.parse.urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            return False
        port = parts.port or (443 if parts.scheme == "https" else 80)
        found = socket.getaddrinfo(parts.hostname, port, type=socket.SOCK_STREAM)
        return bool(found) and all(ipaddress.ip_address(f[4][0].split("%")[0]).is_global for f in found)
    except (ValueError, OSError):
        return False


class PublicRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not is_public(newurl):
            raise urllib.error.URLError("redirect to a non-public address")
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new and urllib.parse.urlsplit(newurl).hostname != urllib.parse.urlsplit(req.full_url).hostname:
            new.remove_header("Authorization")
        return new


OPENER = urllib.request.build_opener(PublicRedirects)


def get(url, headers=None):
    """Return (status, text). Status 0 means that there was no answer."""
    if not is_public(url):
        return 0, "address not found or not public"
    try:
        url = urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~")
        req = urllib.request.Request(url, headers={"User-Agent": "aossie-project-check", **(headers or {})})
        with OPENER.open(req, timeout=TIMEOUT) as r:
            return r.status, r.read(MAX_BYTES).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # timeouts, TLS and protocol errors: all mean "no answer"
        return 0, str(e)


def api(path):
    """GET from GitHub's API. Returns (status, data)."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    status, text = get("https://api.github.com/" + path, headers)
    try:
        return status, json.loads(text) if status == 200 else None
    except ValueError:
        return 0, None


# --- files -----------------------------------------------------------------------------------

class Project:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.files, self.truncated = [], False
        for folder, dirs, names in os.walk(self.root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(names):
                path = Path(folder, name)
                if path.is_symlink() or not path.is_file():
                    continue
                if len(self.files) >= MAX_FILES:
                    self.truncated = True
                    return
                self.files.append(path.relative_to(self.root).as_posix())

    def read(self, rel):
        with open(self.root / rel, "rb") as f:
            return f.read(MAX_BYTES).decode("utf-8", "replace")

    def find(self, pattern):
        rx = re.compile(pattern, re.I)
        return [f for f in self.files if rx.search(f)]

    def top(self, name):
        return next((f for f in self.files if f.lower() == name.lower()), None)


class Head(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.icons, self.title, self._in_title = {}, [], "", False

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "meta":
            self.meta[(a.get("property") or a.get("name") or "").lower()] = a.get("content", "")
        elif tag == "link" and "icon" in a.get("rel", "").lower():
            self.icons.append(a.get("href", ""))
        self._in_title = tag == "title" and not self.title

    def handle_data(self, data):
        if self._in_title:
            self.title += data

    def handle_endtag(self, tag):
        self._in_title = False


# --- checks: each stores results[ID] = (status, evidence) ------------------------------------

def check_files(p, res):
    brand = [f for f in p.files if re.match(r"(public/)?brand/", f, re.I)]
    svgs = [f for f in brand if re.search(r"logo.*\.svg$", f, re.I)]
    res["BRAND-01"] = (UNCHECKED, f"{svgs[0]} exists; check that it is this project's own logo and real vector art") \
        if svgs else (NOT_MET, "no logo SVG in brand/")
    icons = p.find(r"(favicon|apple-touch-icon|icon-?\d+).*\.(ico|png|svg)$|ic_launcher|appicon")
    res["BRAND-02"] = (UNCHECKED, f"{icons[0]} exists; check that it is not the framework's default icon") \
        if icons else (NOT_MET, "no favicon or icon files found")
    doc = next((f for f in brand if f.lower().endswith("/brand.md")), None)
    if doc:
        text = p.read(doc)
        res["BRAND-03"] = (UNCHECKED, f"{doc} has colors; check that they are the project's") \
            if re.search(r"#[0-9a-f]{6}\b", text, re.I) else (NOT_MET, f"no colors in {doc}")
        res["BRAND-04"] = (UNCHECKED, f"{doc}: read the typography section") \
            if re.search(r"font|typograph|typeface", text, re.I) else (NOT_MET, f"no typography in {doc}")
        res["BRAND-05"] = (NOT_MET, f"TODOs left in {doc}") if TODO.search(text) else \
            (UNCHECKED, f"{doc} exists; check that it covers logo, icons, colors and typography")
    else:
        for i in ("BRAND-03", "BRAND-04", "BRAND-05"):
            res[i] = (NOT_MET, "no Brand.md in brand/")
    res["BRAND-06"] = (UNCHECKED, f"brand folder with {len(brand)} files; check that nothing is missing") \
        if brand else (NOT_MET, "no brand/ folder")

    readme = p.top("README.md")
    if readme:
        text = p.read(readme)
        todos = [n for n, line in enumerate(text.splitlines(), 1) if TODO.search(line)]
        res["REPO-01"] = (NOT_MET, f"{len(todos)} lines with TODO or {{repo}}, first: {readme}:{todos[0]}") \
            if todos else (MET, f"no TODO in {readme}")
        res["REPO-02"] = check_links(p, readme, text)
        images = re.findall(r"!\[[^\]]*\]\(([^)\s]+)|<img[^>]*src=[\"']([^\"']+)", text)
        logos = [a or b for a, b in images if re.search("logo|icon", a or b, re.I)
                 and not re.search("aossie|shields.io|todo", a or b, re.I)]
        res["REPO-03"] = (UNCHECKED, f"README shows {logos[0]}; check that it is the project's logo") \
            if logos else (UNCHECKED, "no image named logo besides AOSSIE's; look at the README")
        missing = [w for w in ("install|build", "run|start|usage", "test") if not re.search(w, text, re.I)]
        res["REPO-04"] = (NOT_MET, "README never mentions: " + "; ".join(missing)) if missing else \
            (UNCHECKED, "README mentions building, running and testing; check that the commands are right")
        channel = re.search(r"https://discord\.com/channels/1022871757289422898/\d+", text)
        res["REPO-05"] = (UNCHECKED, f"links to {channel[0]}; check that it is the project's channel") if channel \
            else (UNCHECKED, "no link to a channel; not met if the project has one")
    else:
        for n in range(1, 6):
            res[f"REPO-0{n}"] = (NOT_MET, "no README.md")

    for rid, name in (("REPO-06", "AGENTS.md"), ("REPO-07", "MAINTAINERS.md"), ("REPO-08", ".coderabbit.yaml"),
                      ("REPO-13", "BestPracticesChecklist.md"), ("SC-02", "Deployments.md")):
        f = p.top(name)
        if not f and rid == "SC-02":
            f = next(iter(p.find(r"(^|/)deployments\.md$")), None)
        if not f:
            res[rid] = (NOT_MET, f"no {name}")
        elif TODO.search(p.read(f)) or (rid == "REPO-07" and "@username" in p.read(f)):
            res[rid] = (NOT_MET, f"placeholders left in {f}")
        else:
            res[rid] = (UNCHECKED, f"{f} exists; read it")
    checklist = p.top("BestPracticesChecklist.md")
    if checklist:
        items = re.findall(r"^- \[(.)\] (\S+) \*\*(\w+)\*\*", p.read(checklist), re.M)
        for rid, mark in (("REPO-14", "\U0001f534"), ("REPO-15", "\U0001f7e1")):
            rows = [(state, name) for state, icon, name in items if icon == mark]
            opened = [name for state, name in rows if state not in "xX~"]
            if not rows:
                res[rid] = (UNCHECKED, "could not read the checklist's items")
            elif opened:
                res[rid] = (NOT_MET, f"{len(opened)} of {len(rows)} open, e.g. {', '.join(opened[:3])}")
            else:
                res[rid] = (UNCHECKED, f"all {len(rows)} ticked or not applicable; check the evidence")
    else:
        res["REPO-14"] = res["REPO-15"] = (NOT_MET, "no BestPracticesChecklist.md")

    tests = p.find(r"(^|/)(tests?|__tests__|integration_test|e2e|spec)/.*\.\w+$|[._-](test|spec)\.\w+$"
                   r"|(^|/)test_[^/]*\.py$|\.t\.sol$")
    tests = [t for t in tests if re.search(r"\.(jsx?|tsx?|mjs|cjs|py|dart|sol|rs|go|kt|java|swift|cpp|c|rb|svelte)$", t)]
    note = f"{len(tests)} test files, e.g. {tests[0]}" if tests else \
        "no test files found; check for tests inside source files (e.g. Rust)"
    res["TEST-01"] = (UNCHECKED, note + "; check the framework and its command")
    res["TEST-02"] = (UNCHECKED, note + "; check that at least one is a real test")
    res["TEST-04"] = (UNCHECKED, "needs a coverage report from CI or the contributor")
    res["TEST-05"] = (UNCHECKED, "read the tests")
    flows = [f for f in p.files if re.match(r"\.github/workflows/[^/]+\.ya?ml$", f)]
    runs = [f for f in flows if "pull_request" in p.read(f) and re.search(r"\btests?\b|pytest|vitest|jest", p.read(f))]
    res["TEST-03"] = (UNCHECKED, f"{runs[0]} seems to test PRs; check it and its last runs") if runs else \
        (NOT_MET, "no workflow that runs tests on pull requests")
    tagged = [f for f in flows if re.search(r"tags:|release:", p.read(f))]
    for rid in ("MOB-03", "DESK-02", "SRV-02", "P2P-02", "PKG-01"):
        res[rid] = (UNCHECKED, f"{tagged[0]} may do this; read it") if tagged else \
            (NOT_MET, "no workflow triggered by tags or releases")

    audits = p.find(r"^audits?/.*\.(md|pdf)$")
    res["AUDIT-02"] = (UNCHECKED, "found " + ", ".join(audits[:3]) + "; check for both reports") if audits else \
        (NOT_MET, "no reports in audit/")
    res["AUDIT-01"] = (UNCHECKED, "read the audit report") if audits else (NOT_MET, "no audit report")
    reviews = p.find(r"^security-reviews/.*\.md$")
    fixes = [f for f in reviews if f.endswith("_remediations.md")]
    res["SEC-01"] = (MET, reviews[0]) if len(reviews) > len(fixes) else (NOT_MET, "no review in security-reviews/")
    res["SEC-02"] = (UNCHECKED, f"read {fixes[0]}") if fixes else (NOT_MET, "no remediation report")
    res["SEC-03"] = (MET, "security-reviews/ has both reports") if fixes and len(reviews) > len(fixes) else \
        (NOT_MET, "security-reviews/ does not have both reports")

    manifests = p.find(r"(^|/)(package(-lock)?\.json|yarn\.lock|pnpm-lock\.yaml|pubspec\.(yaml|lock))$")
    # Lock files can be longer than MAX_BYTES, so a clean result is not proof.
    uses = [f for f in manifests if SAAS.search(p.read(f))]
    res["DAPP-01"] = (NOT_MET, f"WalletConnect or Reown in {uses[0]}") if uses else \
        (UNCHECKED, "no WalletConnect or Reown found in the package files; check for other SaaS")


def check_links(p, readme, text):
    text = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.S)
    found = re.findall(r"\]\(\s*<?([^)\s>]+)|(?:href|src)=[\"']([^\"']+)[\"']", text)
    links = list(dict.fromkeys(html.unescape(a or b) for a, b in found))
    broken, unsure, urls = [], [], []
    for link in links:
        if link.startswith(("http://", "https://")):
            urls.append(link)
        elif not link.startswith(("#", "mailto:", "data:", "//")):
            rel = urllib.parse.unquote(link.split("#")[0].split("?")[0])
            target = (p.root / rel.lstrip("/")).resolve()
            if p.root != target and p.root not in target.parents:
                unsure.append(link)  # points outside the project, so do not look
            elif not target.exists():
                broken.append(link)
    with ThreadPoolExecutor(8) as pool:
        for link, (status, _) in zip(urls, pool.map(get, urls[:MAX_LINKS])):
            if status in (404, 410):
                broken.append(link)
            elif not 200 <= status < 400:
                unsure.append(link)  # many sites block scripts, so this is not proof
    unsure += urls[MAX_LINKS:]
    if broken:
        return NOT_MET, f"{len(broken)} broken: " + ", ".join(broken[:5])
    if unsure:
        return UNCHECKED, f"{len(links)} links, none known broken; open by hand: " + ", ".join(unsure[:5])
    return MET, f"all {len(links)} links work"


def check_github(repo, res):
    status, info = api(f"repos/{repo}")
    if not info:
        print(f"warning: could not read {repo} on GitHub (status {status})", file=sys.stderr)
        return
    about = [("REPO-09", info.get("description"), "description"), ("REPO-10", info.get("homepage"), "website link")]
    for rid, value, what in about:
        res[rid] = (UNCHECKED, f"{what}: {value}") if value else (NOT_MET, f"no {what} in About")
    topics = info.get("topics") or []
    res["REPO-11"] = (UNCHECKED, "topics: " + ", ".join(topics)) if topics else (NOT_MET, "no topics")
    code, _ = get(f"https://api.scorecard.dev/projects/github.com/{repo}")
    if code == 200:
        res["REPO-12"] = (UNCHECKED, "Scorecard has results; check the badges in the README")
    elif code == 404:
        res["REPO-12"] = (NOT_MET, "Scorecard has no results for this repo")
    status, releases = api(f"repos/{repo}/releases?per_page=30")
    if releases is None:
        return
    assets = [(r, a["name"]) for r in releases if not r.get("draft") for a in r.get("assets", [])]
    stable = [(r, n) for r, n in assets if not r.get("prerelease")]

    def released(items):
        return (UNCHECKED, f"{items[0][0]['tag_name']} has {items[0][1]}; check that it is the right file") \
            if items else (NOT_MET, "no such file in Releases")
    res["MOB-02"] = released([x for x in assets if x[1].lower().endswith(".apk")])
    for rid in ("DESK-01", "SRV-01", "P2P-01", "PKG-02", "LLM-01"):
        res[rid] = released(assets)
    for rid in ("DESK-04", "SRV-03", "P2P-03", "LLM-04"):
        res[rid] = released(stable)


def check_site(url, res):
    status, page = get(url)
    if status != 200:
        res["WEB-02"] = res["WEB-03"] = (UNCHECKED, f"could not open {url} (status {status})")
        return
    head = Head()
    head.feed(page)
    missing = [n for n, v in (("title", head.title.strip()), ("description", head.meta.get("description"))) if not v]
    res["WEB-02"] = (NOT_MET, "missing: " + ", ".join(missing)) if missing else \
        (UNCHECKED, f"title: {head.title.strip()}; check the text and the other pages")
    missing = [k for k in ("og:title", "og:description", "og:image") if not head.meta.get(k)]
    image = head.meta.get("og:image", "")
    if missing:
        res["WEB-03"] = (NOT_MET, "missing: " + ", ".join(missing))
    elif not image.startswith("http"):
        res["WEB-03"] = (NOT_MET, "og:image is not an absolute URL")
    elif get(image)[0] != 200:
        res["WEB-03"] = (NOT_MET, f"og:image does not load: {image}")
    else:
        res["WEB-03"] = (UNCHECKED, "tags are set; paste the link into Discord and LinkedIn to see the preview")
    icon = urllib.parse.urljoin(url, head.icons[0] if head.icons else "/favicon.ico")
    res["WEB-01"] = (UNCHECKED, f"{icon} loads; look at the browser tab") \
        if icon.startswith("data:") or get(icon)[0] == 200 else (NOT_MET, f"{icon} does not load")
    host = urllib.parse.urlsplit(url).hostname or ""
    res["WEB-09"] = (MET, url) if host.endswith(".aossie.org") else (NOT_MET, f"the given site is at {host}")
    base = url if url.endswith("/") else url + "/"
    sitemap = urllib.parse.urljoin(base, "sitemap.xml")
    status, text = get(sitemap)
    res["WEB-05"] = (UNCHECKED, f"{sitemap} has {text.count('<loc>')} entries; check that they are the public pages") \
        if status == 200 and "<loc>" in text else (NOT_MET, f"no sitemap at {sitemap}")
    status, text = get(urllib.parse.urljoin(url, "/robots.txt"))  # crawlers read it at the domain's root only
    if status != 200 or "user-agent" not in text.lower():
        res["WEB-07"] = (NOT_MET, "no robots.txt at the root of the domain")
    else:
        problems = []
        if re.search(r"^\s*disallow:\s*/\s*$", text, re.I | re.M):
            problems.append("a rule blocks the whole site")
        if not re.search(r"^\s*sitemap:", text, re.I | re.M):
            problems.append("does not point to the sitemap")
        if not re.search(r"^\s*disallow:\s*\S*preview", text, re.I | re.M):
            problems.append("does not block PR previews")
        res["WEB-07"] = (NOT_MET, "; ".join(problems)) if problems else (MET, "robots.txt allows, blocks previews, has sitemap")


# --- report ----------------------------------------------------------------------------------

def load_requirements(source):
    if source.startswith("https://"):
        status, text = get(source)
        if status != 200:
            sys.exit(f"error: could not load the requirements from {source} (status {status}). "
                     "Use --requirements with a local copy of Info/ProjectRequirements.md.")
    else:
        text = Path(source).read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s*([A-Z0-9]+-\d+)\s*\|\s*(.+?)\s*\|\s*(Start|Release|Launch)\s*\|\s*(Yes)?\s*\|\s*$", text, re.M)
    if not rows:
        sys.exit("error: found no requirement tables in " + source)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--path", default=".", help="the project's root folder")
    ap.add_argument("--types", required=True, help="comma-separated: " + ", ".join(TYPES) + "; or none")
    ap.add_argument("--status", choices=["incubating", "mature"], help="default: found from the path")
    ap.add_argument("--repo", help="owner/name on GitHub (mature projects)")
    ap.add_argument("--url", help="the deployed site")
    ap.add_argument("--requirements", default=REQUIREMENTS, help="URL or local file")
    ap.add_argument("--out", help="write here instead of printing; refuses to overwrite")
    args = ap.parse_args()

    types = [t.strip() for t in args.types.split(",") if t.strip() and t.strip() != "none"]
    if unknown := [t for t in types if t not in TYPES]:
        ap.error("unknown types: " + ", ".join(unknown))
    if args.repo and not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo):
        ap.error("--repo must be owner/name")
    if not Path(args.path).is_dir():
        ap.error("--path is not a folder")
    if args.out and Path(args.out).exists():
        ap.error(f"{args.out} exists; write to another file and merge by hand")
    requirements = load_requirements(args.requirements)
    project = Project(args.path)
    incubating = re.search(r"/projects/[^/]+/[^/]+$", project.root.as_posix())
    status = args.status or ("incubating" if incubating else "mature")

    res = {}
    check_files(project, res)
    if args.repo and status == "mature":
        check_github(args.repo, res)
    if args.url:
        check_site(args.url, res)

    prefixes = set(ALWAYS).union(*(TYPES[t] for t in types))
    out = ["# Project Status", "",
           "Against AOSSIE's [project requirements](https://github.com/AOSSIE-Org/Info/blob/main/ProjectRequirements.md).", "",
           f"- **Project:** {cell(args.repo or project.root.name)}",
           f"- **Status:** {status}", f"- **Types:** {', '.join(types) or 'none of the listed types'}",
           f"- **Last checked:** {datetime.date.today().isoformat()}", ""]
    if project.truncated:
        out += [f"> Only the first {MAX_FILES} files were read.", ""]
    counts = {}
    for stage in ("Start", "Release", "Launch"):
        out += [f"## {stage}", "", "| ID | Requirement | Status | Evidence |", "|----|-------------|--------|----------|"]
        for rid, text, row_stage, mature_only in requirements:
            if row_stage != stage or rid.split("-")[0] not in prefixes or (mature_only and status == "incubating"):
                continue
            default = (PERSON, "") if stage == "Launch" else (UNCHECKED, "")
            state, evidence = res.get(rid, default)
            counts[state] = counts.get(state, 0) + 1
            out.append(f"| {rid} | {text} | {state} | {cell(evidence)} |")
        out.append("")
    report = "\n".join(out)
    if args.out:
        with open(args.out, "x", encoding="utf-8") as f:
            f.write(report)
    else:
        print(report)
    print("summary: " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())), file=sys.stderr)


if __name__ == "__main__":
    main()
