#!/usr/bin/env python3
"""
analyze_client.py — Scrape and extract structured data from a client's website.

Usage:
    python3 scripts/analyze_client.py https://example.com

Output:
    JSON to stdout with extracted company data.
"""

import sys
import json
import re
from urllib.parse import urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print(json.dumps({
        "error": "Missing dependencies. Run: pip install requests beautifulsoup4",
        "status": "error"
    }))
    sys.exit(1)


HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

# Subpages to look for
TARGET_PATHS = [
    "/about", "/about-us", "/team", "/our-team", "/people",
    "/careers", "/jobs", "/pricing", "/contact", "/blog",
    "/services", "/products", "/case-studies", "/portfolio"
]

TECH_PATTERNS = {
    "React": [r"react", r"reactjs", r"react\.js"],
    "Next.js": [r"next\.js", r"nextjs", r"_next"],
    "Vue.js": [r"vue\.js", r"vuejs"],
    "Angular": [r"angular"],
    "Tailwind": [r"tailwind"],
    "WordPress": [r"wordpress", r"wp-content"],
    "Shopify": [r"shopify", r"cdn\.shopify"],
    "Python": [r"python", r"django", r"flask", r"fastapi"],
    "Node.js": [r"node\.js", r"nodejs", r"express"],
    "Ruby on Rails": [r"rails", r"ruby"],
    "AWS": [r"amazonaws", r"aws"],
    "Google Cloud": [r"googleapis", r"gcloud"],
    "Firebase": [r"firebase"],
    "Stripe": [r"stripe\.com", r"stripe\.js"],
    "Kotlin": [r"kotlin", r"android"],
    "Flutter": [r"flutter", r"dart"],
    "Swift": [r"swift", r"ios"],
}


def fetch_page(url, timeout=10):
    """Fetch a URL and return BeautifulSoup object."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, "html.parser"), resp.text
    except Exception as e:
        return None, str(e)


def extract_meta(soup):
    """Extract meta tags (title, description, og tags)."""
    meta = {}
    
    title_tag = soup.find("title")
    meta["title"] = title_tag.get_text(strip=True) if title_tag else ""
    
    desc_tag = soup.find("meta", attrs={"name": "description"})
    meta["description"] = desc_tag["content"] if desc_tag and desc_tag.get("content") else ""
    
    og_title = soup.find("meta", property="og:title")
    meta["og_title"] = og_title["content"] if og_title and og_title.get("content") else ""
    
    og_desc = soup.find("meta", property="og:description")
    meta["og_description"] = og_desc["content"] if og_desc and og_desc.get("content") else ""
    
    return meta


def detect_tech_stack(html_source):
    """Detect technologies from HTML source."""
    detected = []
    source_lower = html_source.lower()
    
    for tech, patterns in TECH_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, source_lower):
                detected.append(tech)
                break
    
    return list(set(detected))


def extract_emails(soup, html_source):
    """Extract email addresses from page."""
    emails = set()
    
    # From mailto links
    for a in soup.find_all("a", href=True):
        if a["href"].startswith("mailto:"):
            email = a["href"].replace("mailto:", "").split("?")[0].strip()
            if "@" in email:
                emails.add(email)
    
    # From text content
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    for match in re.findall(email_pattern, html_source):
        if not match.endswith(('.png', '.jpg', '.gif', '.svg')):
            emails.add(match)
    
    return list(emails)


def extract_social_links(soup):
    """Extract social media links."""
    socials = {}
    social_patterns = {
        "linkedin": r"linkedin\.com",
        "twitter": r"(twitter\.com|x\.com)",
        "github": r"github\.com",
        "instagram": r"instagram\.com",
        "facebook": r"facebook\.com",
        "youtube": r"youtube\.com",
    }
    
    for a in soup.find_all("a", href=True):
        href = a["href"]
        for platform, pattern in social_patterns.items():
            if re.search(pattern, href) and platform not in socials:
                socials[platform] = href
    
    return socials


def extract_team_members(soup):
    """Try to extract team member names and roles from team/about pages."""
    members = []
    
    # Common patterns for team sections
    team_sections = soup.find_all(["div", "section"], class_=re.compile(
        r"team|people|staff|leadership|founders|members", re.I
    ))
    
    for section in team_sections:
        # Look for name + role pairs
        cards = section.find_all(["div", "li", "article"], recursive=True)
        for card in cards[:20]:  # Limit to avoid noise
            name_tag = card.find(["h2", "h3", "h4", "strong", "p"], class_=re.compile(r"name|title", re.I))
            role_tag = card.find(["p", "span", "div"], class_=re.compile(r"role|position|title|job", re.I))
            
            if name_tag and role_tag:
                name = name_tag.get_text(strip=True)
                role = role_tag.get_text(strip=True)
                if len(name) < 50 and len(role) < 100:
                    members.append({"name": name, "role": role})
    
    return members[:10]  # Max 10


def extract_job_postings(soup):
    """Extract job posting titles from careers page."""
    jobs = []
    
    # Look for job listing elements
    job_elements = soup.find_all(["a", "h2", "h3", "h4", "div"], 
                                  class_=re.compile(r"job|position|opening|career|role|vacancy", re.I))
    
    for el in job_elements[:20]:
        title = el.get_text(strip=True)
        if 10 < len(title) < 100:
            href = el.get("href", "")
            jobs.append({"title": title, "url": href})
    
    return jobs[:15]


def find_subpages(base_url, soup):
    """Find relevant subpages from navigation."""
    found = {}
    parsed = urlparse(base_url)
    base_domain = f"{parsed.scheme}://{parsed.netloc}"
    
    for a in soup.find_all("a", href=True):
        href = a["href"].lower().rstrip("/")
        
        for path in TARGET_PATHS:
            if href.endswith(path) or path in href:
                full_url = urljoin(base_domain, a["href"])
                if path not in found:
                    found[path] = full_url
    
    return found


def validate_url(url):
    """Validate and normalize a URL. Returns (normalized_url, error_string)."""
    if not url or not url.strip():
        return None, "Empty URL provided"

    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url

    try:
        parsed = urlparse(url)
    except Exception:
        return None, f"Cannot parse URL: {url}"

    if not parsed.netloc or "." not in parsed.netloc:
        return None, f"Invalid domain in URL: {url}"

    # Reject obviously non-website URLs
    if parsed.scheme not in ("http", "https"):
        return None, f"Unsupported scheme: {parsed.scheme}"

    return url, None


# Budget range estimates based on company size signals
BUDGET_RANGES = {
    "startup (<5)":    {"min": 500,    "max": 5000,   "label": "$500 – $5K"},
    "small (5-20)":    {"min": 2000,   "max": 15000,  "label": "$2K – $15K"},
    "medium (20-100)": {"min": 5000,   "max": 50000,  "label": "$5K – $50K"},
    "large (100+)":    {"min": 10000,  "max": 100000, "label": "$10K – $100K+"},
    "unknown":         {"min": 1000,   "max": 20000,  "label": "$1K – $20K (insufficient data)"},
}


def estimate_budget_range(signals):
    """Estimate project budget range from company size and other signals."""
    size = signals.get("estimated_company_size", "unknown")
    budget = dict(BUDGET_RANGES.get(size, BUDGET_RANGES["unknown"]))

    # Boost range if strong budget signals present
    if signals.get("has_pricing_page"):
        budget["min"] = int(budget["min"] * 1.5)
        budget["max"] = int(budget["max"] * 1.5)
    if signals.get("has_careers_page"):
        budget["min"] = int(budget["min"] * 1.2)
        budget["max"] = int(budget["max"] * 1.2)

    # Format label
    def fmt(n):
        if n >= 1000:
            return f"${n // 1000}K" + ("+" if size == "large (100+)" else "")
        return f"${n}"

    budget["label"] = f"{fmt(budget['min'])} – {fmt(budget['max'])}"
    return budget


def analyze(url):
    """Main analysis function."""
    result = {
        "url": url,
        "status": "success",
        "company": {},
        "meta": {},
        "tech_stack": [],
        "emails": [],
        "social_links": {},
        "team_members": [],
        "job_postings": [],
        "subpages_found": {},
        "signals": {
            "has_pricing_page": False,
            "has_careers_page": False,
            "has_team_page": False,
            "has_blog": False,
            "estimated_company_size": "unknown"
        },
        "estimated_budget_range": {},
        "scrape_quality": "full"
    }

    # Validate URL first
    validated_url, url_error = validate_url(url)
    if url_error:
        result["status"] = "error"
        result["error"] = url_error
        return result

    url = validated_url
    result["url"] = url

    # Fetch homepage
    soup, html = fetch_page(url)
    if soup is None:
        # Fallback: return partial result with whatever we can infer from the URL
        result["status"] = "partial"
        result["scrape_quality"] = "url_only"
        result["error"] = f"Could not fetch homepage: {html}"
        # Extract domain as company name fallback
        parsed = urlparse(url)
        domain_name = parsed.netloc.replace("www.", "").split(".")[0].capitalize()
        result["company"]["name"] = domain_name
        result["meta"] = {"title": domain_name, "description": "", "og_title": "", "og_description": ""}
        result["estimated_budget_range"] = estimate_budget_range(result["signals"])
        return result

    # Extract from homepage
    result["meta"] = extract_meta(soup)
    result["tech_stack"] = detect_tech_stack(html)
    result["emails"] = extract_emails(soup, html)
    result["social_links"] = extract_social_links(soup)
    result["subpages_found"] = find_subpages(url, soup)

    # Extract company name from title
    title = result["meta"].get("title", "")
    if title:
        result["company"]["name"] = title.split("|")[0].split("-")[0].split("–")[0].strip()
    else:
        # Fallback: use domain name
        parsed = urlparse(url)
        result["company"]["name"] = parsed.netloc.replace("www.", "").split(".")[0].capitalize()

    # Check signals
    for path, page_url in result["subpages_found"].items():
        if "pricing" in path:
            result["signals"]["has_pricing_page"] = True
        if "career" in path or "job" in path:
            result["signals"]["has_careers_page"] = True
        if "team" in path or "people" in path or "about" in path:
            result["signals"]["has_team_page"] = True
        if "blog" in path:
            result["signals"]["has_blog"] = True

    # Fetch team page if found (with graceful fallback)
    team_paths = ["/team", "/our-team", "/people", "/about", "/about-us"]
    for path in team_paths:
        if path in result["subpages_found"]:
            try:
                team_soup, _ = fetch_page(result["subpages_found"][path])
                if team_soup:
                    result["team_members"] = extract_team_members(team_soup)
            except Exception:
                pass  # Team page failed — continue without it
            break

    # Fetch careers page if found (with graceful fallback)
    career_paths = ["/careers", "/jobs"]
    for path in career_paths:
        if path in result["subpages_found"]:
            try:
                career_soup, _ = fetch_page(result["subpages_found"][path])
                if career_soup:
                    result["job_postings"] = extract_job_postings(career_soup)
            except Exception:
                pass  # Careers page failed — continue without it
            break

    # Estimate company size from team count
    team_count = len(result["team_members"])
    job_count = len(result["job_postings"])

    if team_count > 50 or job_count > 20:
        result["signals"]["estimated_company_size"] = "large (100+)"
    elif team_count > 15 or job_count > 5:
        result["signals"]["estimated_company_size"] = "medium (20-100)"
    elif team_count > 3:
        result["signals"]["estimated_company_size"] = "small (5-20)"
    elif team_count > 0:
        result["signals"]["estimated_company_size"] = "startup (<5)"

    # Determine scrape quality
    has_meaningful_data = (
        len(result["tech_stack"]) > 0
        or len(result["team_members"]) > 0
        or len(result["job_postings"]) > 0
        or len(result["emails"]) > 0
    )
    if not has_meaningful_data and not result["subpages_found"]:
        result["scrape_quality"] = "homepage_only"
    elif not has_meaningful_data:
        result["scrape_quality"] = "minimal"

    # Estimate budget range
    result["estimated_budget_range"] = estimate_budget_range(result["signals"])

    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 analyze_client.py <url>", "status": "error"}))
        sys.exit(1)

    raw_url = sys.argv[1]
    data = analyze(raw_url)
    print(json.dumps(data, indent=2, ensure_ascii=False))
