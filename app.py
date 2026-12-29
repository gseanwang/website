# =============================================================================
# app.py  —  Chun-Hsiang (Sean) Wang | Ph.D. Portfolio
# =============================================================================
import sys, base64, html, importlib, pathlib
import streamlit as st

ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))

# Streamlit Cloud re-runs this script after a push but keeps old modules in memory,
# so reload the loader to pick up new functions without a manual reboot.
import modules.data_loader as _data_loader
importlib.reload(_data_loader)

from modules.data_loader import (
    load_config, load_publications, load_grants,
    load_presentations, load_research_projects, load_tools, cv_bytes,
)
from modules.ui_components import card, pub_item, skill_badge, section_divider, metric_row

# ── Data ──────────────────────────────────────────────────────────────────────
cfg     = load_config()
P       = cfg["personal"]
BIO     = cfg["bio"]
METRICS = cfg["metrics"]
SKILLS  = cfg["skills"]
COLLAB  = cfg["collaboration"]

pubs          = load_publications()
grants        = load_grants()
presentations = load_presentations()
projects      = load_research_projects()
tools         = load_tools()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sean Wang | Plant Pathologist, Ph.D.",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown("""
<style>
    hr { border: none; border-top: 1px solid #e0e0e0; margin: 1.2rem 0; }
    a  { color: #2e7d32 !important; }
</style>
""", unsafe_allow_html=True)


# ── Photo helpers (direct scan — no CSV dependency) ───────────────────────────
def _find_image(stem_keyword: str) -> pathlib.Path | None:
    assets = ROOT / "assets"
    if not assets.exists():
        return None
    for f in sorted(assets.iterdir()):
        if stem_keyword.lower() in f.stem.lower() and \
           f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            return f
    return None

def _find_all_images(stem_keyword: str) -> list:
    assets = ROOT / "assets"
    if not assets.exists():
        return []
    return sorted([
        f for f in assets.iterdir()
        if stem_keyword.lower() in f.stem.lower()
        and f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    ])

def _img_b64(path: pathlib.Path) -> tuple:
    mime = "jpeg" if path.suffix.lower() in (".jpg", ".jpeg") else "png"
    b64  = base64.b64encode(path.read_bytes()).decode()
    return mime, b64

def _render_circle_photo(path: pathlib.Path, width: int = 180) -> None:
    mime, b64 = _img_b64(path)
    st.markdown(
        f'<div style="display:flex;justify-content:center;margin-bottom:1rem">'
        f'<img src="data:image/{mime};base64,{b64}" width="{width}" '
        f'style="border-radius:50%;object-fit:cover;'
        f'border:3px solid #2e7d32;box-shadow:0 2px 8px rgba(0,0,0,.15)"/></div>',
        unsafe_allow_html=True,
    )

_PHOTO_CAPTIONS = {
    "talk_carrot_conference_2026_hochmuth": "42nd International Carrot Conference, Bakersfield, CA · June 2026",
    "talk_carrot_conference_2026_slide":    "Presenting at the 42nd International Carrot Conference",
    "talk_carrot_conference_2026_stage":    "Oral presentation, 42nd International Carrot Conference",
    "leadership_psc_oregon_trip_2026": "UF Plant Science Council Oregon field trip — Dorena Genetic Resource Center (May 2026)",
    "field_california_sample_collection": "Collecting carrot samples in a California field",
    "leadership_ask_the_postdocs_2026_panel": "Ask the Postdocs — seven-postdoc panel for UF Plant Pathology graduate students (Oct 2026)",
    "leadership_ask_the_postdocs_2026_qa":    "Ask the Postdocs — qualifying-exam prep and Ph.D. Q&A (Oct 2026)",
    "talk_misa_2026_invited": "Invited talk, Eleventh Annual MISA Symposium, UCF, Orlando, FL (Oct 2026)",
    "talk_misa_2026_slide":   "Alternaria leaf blight of carrot in Florida — invited talk at the MISA Symposium",
}

def _render_image_grid(paths: list, cols: int = 3) -> None:
    if not paths:
        return
    grid = st.columns(cols)
    for i, p in enumerate(paths):
        with grid[i % cols]:
            mime, b64 = _img_b64(p)
            st.markdown(
                f'<img src="data:image/{mime};base64,{b64}" '
                f'style="width:100%;border-radius:8px;margin-bottom:4px"/>',
                unsafe_allow_html=True,
            )
            st.caption(_PHOTO_CAPTIONS.get(p.stem, p.stem.replace("_", " ").title()))


# =============================================================================
# SIDEBAR
# =============================================================================
with st.sidebar:
    uf_logo = _find_image("uf_logo") 
    if uf_logo:
        st.image(str(uf_logo), width=80)
        
    _p = _find_image("profile")
    if _p:
        _render_circle_photo(_p, width=90)

    st.markdown(f"### {P['full_name']}")
    st.caption(f"{P['title']}\n{P['institution']}")
    st.markdown("---")

    page = st.radio("Navigate", [
        "🏠  Professional Summary",
        "🔬  Research & Experience",
        "📄  Publications & Grants",
        "🎓  Teaching & Leadership",
        "📰  In the News",
        "📬  Contact & CV",
    ], label_visibility="collapsed")
    st.markdown("---")
    st.caption("Built with Streamlit · 2026")


# =============================================================================
# PAGE 1 — Professional Summary
# =============================================================================
if page == "🏠  Professional Summary":
    st.title(P["full_name"])
    st.subheader(f"{P['title']} | {P['institution']}")
    st.markdown("*Fungal Epidemiology · Seed Pathology · IPM · Sustainable Agriculture*")

    # Social links (LinkedIn + Google Scholar)
    st.markdown(
        f"""
        <div style="margin-top:0.5rem;display:flex;gap:10px;flex-wrap:wrap">
          <a href="{P['linkedin']}" target="_blank"
             style="display:inline-flex;align-items:center;gap:7px;
                    text-decoration:none;color:#0A66C2;font-weight:600;
                    border:1px solid #0A66C2;border-radius:6px;
                    padding:5px 13px;font-size:0.9rem;line-height:1">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="#0A66C2"
                 xmlns="http://www.w3.org/2000/svg" aria-label="LinkedIn">
              <path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.13 1.45-2.13 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z"/>
            </svg>
            LinkedIn
          </a>
          <a href="{P['google_scholar']}" target="_blank"
             style="display:inline-flex;align-items:center;gap:7px;
                    text-decoration:none;color:#4285F4;font-weight:600;
                    border:1px solid #4285F4;border-radius:6px;
                    padding:5px 13px;font-size:0.9rem;line-height:1">
            <svg width="18" height="18" viewBox="0 0 512 512" fill="#4285F4"
                 xmlns="http://www.w3.org/2000/svg" aria-label="Google Scholar">
              <path d="M256 411.12L0 202.667 256 0z"/>
              <path d="M256 411.12l256-208.453L256 0z" fill-opacity="0.7"/>
              <circle cx="256" cy="362" r="118"/>
            </svg>
            Google Scholar
          </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")

    col_bio, col_met = st.columns([3, 2], gap="large")

    with col_bio:
        st.markdown("### About Me")
        _profile = _find_image("profile")
        if _profile:
            ph_col, bio_col = st.columns([1, 3])
            with ph_col:
                _render_circle_photo(_profile, width=180)
            with bio_col:
                st.markdown(BIO["summary"])
        else:
            st.info("📷 Drop **`profile.jpg`** into `/assets/` to display your photo.", icon="ℹ️")
            st.markdown(BIO["summary"])

    with col_met:
        st.markdown("### Impact at a Glance")
        m = METRICS
        st.metric("U.S. Carrot Production Informed", m["carrot_pct"],     m["carrot_pct_delta"])
        st.metric("Pesticide Reduction (IPM)",       m["pesticide"],      m["pesticide_delta"])
        st.metric("Publications & Reports",          m["publications"],   m["publications_delta"])
        st.metric("Conference Presentations",        m["presentations"],  m["presentations_delta"])
        st.metric("USDA-NIFA OREI Award",            m["orei_total"],     m["orei_delta"])
        st.metric("International Grant Funding",      m["grants_total"],   m["grants_delta"])
        st.metric("Junior Scientists Mentored",      m["mentees"],        m["mentees_delta"])

    st.markdown("---")

    # Featured video — field research
    st.markdown("### 🎥 My Research in 3 Minutes")
    vid_col, _vid_spacer = st.columns([3, 2], gap="large")
    with vid_col:
        st.video("https://www.youtube.com/watch?v=z9ULZtZQ7u4")
        st.markdown(
            "**Solving Problems in the Field** — a short overview of my doctoral research: "
            "why *Alternaria* leaf blight threatens Florida's fast-growing carrot industry "
            "(4,000 → 6,000 acres since 2019), and how "
            "I'm building local cultural- and biological-control strategies to move growers beyond "
            "chemical-heavy management toward more sustainable, lower-cost disease control."
        )
        st.markdown(
            "**Read more:** [UF/IFAS EDIS guide PP392](https://doi.org/10.32473/EDIS-PP392-2026) · "
            "[NFREC blog article](https://blogs.ifas.ufl.edu/nfrec/2026/12/17/alternaria-leaf-blight-of-carrot-"
            "recognizing-the-disease-and-managing-it-in-north-florida/)"
        )

    st.markdown("---")

    # Education
    st.markdown("### Education")
    edu_items = cfg["education"]
    edu_cols  = st.columns(len(edu_items))
    for col, edu in zip(edu_cols, edu_items):
        with col:
            detail = f"Advisor: {edu['advisor']}<br><em>{edu['thesis']}</em>" if edu.get("advisor") else ""
            card(edu["degree"], f"{edu['institution']}<br><em>{edu['year']}</em><br><br>{detail}")

    st.markdown("---")

    # Skills — from CV
    st.markdown("### Technical Skills & Certifications")
    _skills = list(SKILLS.items())
    for _start in range(0, len(_skills), 4):
        for col, (category, items) in zip(st.columns(4), _skills[_start:_start + 4]):
            with col:
                st.markdown(f"**{category}**")
                for item in items:
                    skill_badge(item)

    st.markdown("")
    st.markdown("**Certifications:**")
    certs = [
        ("🌱", "APS Seed Health Assays", "American Phytopathological Society, 2026"),
        ("🤖", "Deep Learning Fundamentals", "NVIDIA Deep Learning Institute, 2024"),
        ("🥬", "Produce Supply Chain Management", "International Fresh Produce Association, 2025"),
        ("🛡️", "Research Security Training", "CITI Program, 2026"),
    ]
    for col, (icon, name, org) in zip(st.columns(len(certs)), certs):
        col.markdown(f"{icon} **{name}**  \n*{org}*")

    st.markdown("---")

    # Affiliations
    st.markdown("### Leadership")
    for aff in cfg["affiliations"]:
        url = str(aff.get("url", "")).strip()
        org = f"[{aff['org']}]({url})" if url else aff["org"]
        st.markdown(f"🌿 **{org}** — {aff['role']} · *{aff['years']}*")

    st.markdown("---")

    # What I Bring to an R&D Team — industry-facing capability highlight
    st.markdown("### 💼 What I Bring to an R&D Team")
    _wib = [
        ("🧪", "Design & run trials", "Lab, greenhouse & field experiments"),
        ("🔬", "Pathogen diagnostics & collections", "Isolation, inoculation systems & multi-locus ID"),
        ("🧫", "Evaluate products", "Seed treatments, biologicals & conventional fungicides; EC50 / resistance screening"),
        ("📊", "Turn data into decisions", "Trial data → spray programs & product positioning"),
        ("🤝", "Stakeholder communication", "Growers, industry partners (Grimmway, CFCAB) & scientists"),
        ("📝", "Grant & collaboration support", "Co-wrote USDA-NIFA proposals; university–industry work"),
    ]
    _wib_cells = "".join(
        f'<div style="flex:1 1 44%;min-width:240px;margin:7px 0">'
        f'<span style="color:#2e7d32;font-weight:600">{icon}&nbsp; {head}</span><br>'
        f'<span style="color:#555;font-size:0.88rem">{desc}</span></div>'
        for icon, head, desc in _wib
    )
    st.markdown(
        f'<div style="background:#f1f8f1;border:1px solid #d7e9d7;border-radius:10px;'
        f'padding:1rem 1.3rem 0.6rem;display:flex;flex-wrap:wrap;gap:0.2rem 1.6rem;'
        f'margin-bottom:0.4rem">{_wib_cells}</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# PAGE 2 — Research & Professional Experience
# =============================================================================
elif page == "🔬  Research & Experience":
    st.title("Research & Professional Experience")
    st.markdown("---")

    metric_row([
        ("Field Trial Area",           "~3 acres",  "CRD field trials"),
        ("Commercial Acres Informed",  "~50,000",   "Grimmway Farms, national"),
        ("U.S. Carrot Production",     "86%",        "Informed by fungicide trials"),
        ("Pesticide Reduction",        "80–90%",     "MOA IPM protocols, Taiwan"),
    ])
    st.markdown("---")

    # ── Funded Research Projects ──────────────────────────────────────────────
    st.markdown("### Funded Research Projects")
    for _, row in projects.iterrows():
        with st.expander(f"🌱  {row['title']}", expanded=True):
            p1, p2 = st.columns([3, 2])
            highlights = [h.strip() for h in str(row["highlights"]).split(";")]
            with p1:
                st.markdown(
                    f"**Funder:** {row['funder']}  \n"
                    f"**Role:** {row['role']}  \n"
                    f"**Period:** {int(row['start_year'])}–{int(row['end_year'])}  \n\n"
                    f"{row['description_short']}\n\n**Key contributions:**"
                )
                for h in highlights:
                    st.markdown(f"- {h}")
            with p2:
                award_usd = int(float(row.get('award_usd', 0) or 0))
                if award_usd > 0:
                    st.metric("Total Award", f"${award_usd:,}",
                              f"{int(row['start_year'])}–{int(row['end_year'])}")
                acres_managed  = int(row['acres_managed'])
                acres_informed = int(row['acres_informed'])
                pid = str(row['project_id'])

                # Trial Area — hide for lab/seed studies and usda_nifa
                if acres_managed > 0 and pid != "usda_nifa":
                    st.metric("Trial Area (acres)", f"~{acres_managed}")

                # Commercial Impact — custom display per project
                if pid == "usda_nifa":
                    st.metric("Florida Ag Industry", "$8.8B", "Annual cash receipts (USDA-NASS 2024)")
                elif acres_informed > 0:
                    st.metric("Commercial Acres Informed", f"~{acres_informed:,}")

    st.markdown("---")

    # ── Professional Experience ───────────────────────────────────────────────
    st.markdown("### Professional Experience")

    with st.expander("🇺🇸  Post-Doctoral Associate — University of Florida / IFAS, North Florida REC, Quincy, FL (2026–present)", expanded=True):
        st.markdown("""
**USDA-NIFA OREI project — *Alternaria* leaf blight in certified-organic carrots** (PI: Dr. Sanju Kunwar)
- Post-Doctoral Associate and key personnel on a three-year USDA-NIFA Organic Agriculture Research and Extension Initiative award (2026–2029)
- Wrote the project narrative and generated the preliminary data behind the award
- Designated lead for day-to-day field trials and NOP-compliant seed phytosanitation
""")

    with st.expander("🇺🇸  Graduate Research Assistant — University of Florida (2022–2026)", expanded=True):
        st.markdown("""
Led applied plant pathology research on carrot diseases — especially *Alternaria* leaf blight — integrating field, greenhouse, and lab work with seed-treatment evaluation, pathogen diagnostics, and phylogenetics to inform practical disease-management decisions.

**Fungicide Efficacy & Application Technology**
- Designed and ran ~3-acre CRD field trials comparing chemigation (solid-set overhead sprinklers) against tractor-mounted sprayers for *Alternaria* leaf blight; results helped California carrot producers, including Grimmway Farms, build practical spray programs
- Scored disease severity by AUDPC and UAV-based NDVI/NDRE imaging, with crop-safety and treatment-performance comparisons across application methods

**Cropping Systems Pathology (USDA-NIFA Organic Transitions)**
- Ran a multi-year (2023–2026) field study across conventional, organic, and regenerative carrot–peanut–corn rotations, assessing *Alternaria* leaf blight, corn ear rot, and soilborne disease pressure
- Generated the preliminary data and wrote the project narrative for the USDA-NIFA OREI proposal built on this study — funded in 2026

**Seed Pathology & Diagnostics**
- Surveyed commercial carrot seed lots over four years and identified seed-borne fungi via multi-locus phylogenetics (ITS, GAPDH, *Alt a 1*)
- Evaluated seed treatments for germination, emergence, vigor, seed-borne disease suppression, and crop safety under ISTA-aligned protocols, covering conventional fungicides and biocontrols
- Profiled fungicide sensitivity (EC50/EC90) with 4PL dose-response modeling in Python
- Diagnosed *Pythium* contamination in packing facilities (Koch's postulates) to support corrective action

**Extension & Collaboration**
- Authored the UF/IFAS EDIS guide on carrot *Alternaria* leaf blight management for Florida producers
- Partnered with the Wisconsin resistance-breeding team and California & Florida growers to translate findings into crop-protection decisions
""")

    with st.expander("🇹🇼  Research Assistant & Extension Specialist — Ministry of Agriculture, Hualien Station (2021–2022)"):
        st.markdown("""
- Authored **4 technical extension bulletins** on IPM for Welsh Onion and Watermelon; protocols reduced pesticide usage by **80–90%**
- Skills in regional RT-PCR disease surveillance for viral outbreaks in Watermelon, Welsh Onion, and Chayote
- Established virus-free propagation systems, reported on by national media
- Optimized *Bacillus* spp. fermentation parameters; screened isolates against *Colletotrichum* spp. and *Stagonosporopsis* spp.
""")

    with st.expander("🇹🇼  Graduate Research Assistant — National Taiwan University (2018–2021)"):
        st.markdown("""
- Secured **~$48,333 USD** in competitive government grants (Ministry of Agriculture, Taiwan) as Co-Author & Lead Investigator
- Skills in multi-locus phylogenetics (MEGA, RAxML); characterized *Stemphylium* spp. diversity — first-author publication in *Plant Disease*
- Conducted field scouting, fungicide resistance profiling, and EC50 sensitivity assays across major Welsh onion production regions
- Used R and SAS for resistance profiling and epidemiological modeling
""")

    with st.expander("🏭  Research & Industry Internships (2016–2018)"):
        st.markdown("""
**Research Intern — China Agriculture University, Beijing (2018)**
- Screened *Bacillus* spp. bio-formulations against soilborne vegetable pathogens in greenhouse assays

**R&D Intern — SING-FLOW SEED CO., LTD., Taiwan (2017)**
- Assisted in Broccoli and Tomato germplasm screening for disease resistance; analyzed phenotypic trait data for breeder selection

**Undergraduate Research Intern — National Chung Hsing University, Taichung (2017)**
- Isolated and characterized endophytic communities from *Camellia sinensis* (Tea); investigated microbial diversity vs. secondary metabolite profiles

**Research Intern — Tea Research and Extension Station, MOA, Nantou (2016)**
- Characterized feeding behavior and spatial distribution of *Helopeltis fasciaticollis* on tea; contributed data for regional IPM strategies
""")

    st.markdown("---")

    # ── Software, Data & AI Tools ─────────────────────────────────────────────
    # Rows come from data/tools.csv. Built as pure HTML: card() wraps its body in
    # a <div>, where markdown is never parsed.
    if not tools.empty:
        st.markdown("### Software, Data & AI Tools")
        st.caption("Software, data pipelines, and AI workflows I built or run in 2026. "
                   "Work that is internal or not yet public is described in general terms, without links.")
        _tag_style = ("display:inline-block;background:#e8f5e9;color:#1b5e20;border-radius:12px;"
                      "padding:1px 9px;font-size:0.78rem;margin:2px 3px 2px 0")
        tool_cols = st.columns(2)
        for i, (_, t) in enumerate(tools.iterrows()):
            name, role, years = (html.escape(str(t[k]).strip()) for k in ("name", "role", "years"))
            desc   = html.escape(str(t["description"]).strip())
            status = html.escape(str(t["status"]).strip())
            link   = str(t["link"]).strip()
            if str(t["visibility"]).strip().lower() != "public":
                link = ""   # describe_only rows never show a link, even if one is typed in

            if status.lower().startswith("live"):
                bg, fg = "#e8f5e9", "#1b5e20"
            elif status.lower().startswith("prototype"):
                bg, fg = "#fff8e1", "#8d6e00"
            else:
                bg, fg = "#eceff1", "#37474f"
            pill = (f'<span style="background:{bg};color:{fg};border-radius:10px;padding:1px 9px;'
                    f'font-size:0.78rem;font-weight:600">{status}</span> ') if status else ""
            tags = "".join(f'<span style="{_tag_style}">{html.escape(x.strip())}</span>'
                           for x in str(t["tech"]).split(";") if x.strip())
            link_html = ""
            if link:
                label = "View source on GitHub →" if "github.com" in link else "Visit site →"
                link_html = (f'<br><a href="{html.escape(link, quote=True)}" target="_blank" rel="noopener" '
                             f'style="font-weight:600;text-decoration:none">{label}</a>')
            body = (f'{pill}<span style="color:#666;font-size:0.88rem">{role} · {years}</span><br>'
                    f'{desc}<div style="margin-top:6px">{tags}</div>{link_html}')
            with tool_cols[i % 2]:
                card(name, body)

        st.markdown("---")

    # ── Field Photos ──────────────────────────────────────────────────────────
    st.markdown("### Field Work Gallery")
    _field_imgs = _find_all_images("field")
    if _field_imgs:
        _render_image_grid(_field_imgs, cols=3)
    else:
        st.info("📷 Drop images with 'field' in the filename into `/assets/` to display here.", icon="ℹ️")


# =============================================================================
# PAGE 3 — Publications & Grants
# =============================================================================
elif page == "📄  Publications & Grants":
    st.title("Publications, Presentations & Grants")
    st.markdown("---")

    n_peer  = len(pubs[pubs["type"] == "peer_reviewed"])
    n_inprep = len(pubs[pubs["status"].isin(["under_review", "in_revision", "in_preparation"])])
    n_ext   = len(pubs[pubs["type"] == "extension"])
    _pub_metrics = [("Peer-Reviewed Publications", str(n_peer), "Published")]
    if n_inprep:
        _pub_metrics.append(("Manuscripts Under Review / In Prep", str(n_inprep), "2025–2026"))
    _pub_metrics += [
        ("Extension Reports",        str(n_ext),               "UF/IFAS EDIS & MOA bulletins"),
        ("Conference Presentations", str(len(presentations)), "Oral & poster"),
    ]
    metric_row(_pub_metrics)
    st.markdown("---")

    st.markdown(
        f'<a href="{P["google_scholar"]}" target="_blank" rel="noopener" '
        f'style="display:inline-block;text-decoration:none;color:#2e7d32;font-weight:600;'
        f'border:1px solid #2e7d32;border-radius:8px;padding:.45rem 1rem;font-size:.92rem">'
        f'📚&nbsp; View all publications on Google Scholar →</a>',
        unsafe_allow_html=True,
    )
    st.markdown("")

    # Rendered as pure HTML: mixing raw tags with markdown makes Streamlit skip
    # the markdown, so bold/italics/links would show their literal syntax.
    def _pub_row(row, status_label=""):
        authors = row["authors"]
        year    = int(row["year"])
        title   = row["title"]
        journal = row["journal"]
        doi     = str(row.get("doi","")).strip()
        url     = str(row.get("url","")).strip()
        note    = str(row.get("contribution_note","")).strip()

        # A CSV column with blanks loads as float, so volume 21 arrives as "21.0".
        def _clean_num(value):
            text = str(value).strip()
            if not text or text == "nan":
                return ""
            try:
                number = float(text)
            except ValueError:
                return text          # ranges like "79-88" pass through untouched
            return str(int(number)) if number == int(number) else text

        vol     = _clean_num(row.get("volume",""))
        pages   = _clean_num(row.get("pages",""))

        # Make the title itself open the paper: an explicit url wins, else the DOI.
        target = url if url and url != "nan" else (
            f"https://doi.org/{doi}" if doi and doi != "nan" else "")
        title_str = (
            f'<a href="{target}" target="_blank" rel="noopener" '
            f'style="color:inherit;text-decoration:underline;text-underline-offset:2px;'
            f'text-decoration-color:#9ccc9c">{title}</a>'
        ) if target else title

        doi_link = (
            f' <a href="https://doi.org/{doi}" target="_blank" rel="noopener" '
            f'style="color:#2e7d32;font-weight:600;text-decoration:none">DOI</a>'
        ) if doi and doi != "nan" else ""
        vol_str   = f", {vol}" if vol and vol != "nan" else ""
        pgs_str   = f", {pages}" if pages and pages != "nan" else ""
        label_str = f' <em style="color:#666">({status_label})</em>' if status_label else ""
        pub_item(f"<strong>{authors}</strong> ({year}). {title_str}. "
                 f"<em>{journal}</em>{vol_str}{pgs_str}.{label_str}{doi_link}",
                 note if note != "nan" else "")

    st.markdown("### 📰 Peer-Reviewed Publications")
    for _, row in pubs[pubs["type"] == "peer_reviewed"].iterrows():
        _pub_row(row)

    _status_labels = {"under_review": "Under Review", "in_revision": "In Revision",
                      "in_preparation": "In Progress"}
    _inprep = pubs[pubs["status"].isin(list(_status_labels))]
    if not _inprep.empty:
        st.markdown("---")
        st.markdown("### 📝 Manuscripts Under Review & In Preparation")
        for _, row in _inprep.iterrows():
            _pub_row(row, status_label=_status_labels[row["status"]])

    st.markdown("---")
    st.markdown("### 📋 Extension & Technical Reports")
    for _, row in pubs[pubs["type"] == "extension"].iterrows():
        _pub_row(row)

    st.markdown("---")
    st.markdown("### 🎤 Conference Presentations")
    oral = presentations[presentations["type"] == "Oral"]
    poster = presentations[presentations["type"] == "Poster"]

    st.markdown("**Oral Presentations**")
    for _, row in oral.iterrows():
        award = f" 🏆 <em>{row['award']}</em>" if str(row.get("award","")) not in ("","nan") else ""
        pub_item(f"<strong>{row['authors']}</strong> ({int(row['year'])}). <em>{row['title']}</em>. "
                 f"{row['event']}, {row['location']}.{award}")

    st.markdown("**Poster Presentations**")
    for _, row in poster.iterrows():
        pub_item(f"<strong>{row['authors']}</strong> ({int(row['year'])}). <em>{row['title']}</em>. "
                 f"{row['event']}, {row['location']}.")

    st.markdown("---")
    st.markdown("### 💰 Grants, Awards & Fellowships")

    competitive = grants[grants["type"].isin(["international_grant"])]
    submitted   = grants[grants["type"] == "submitted"]
    funded      = grants[grants["type"] == "funded_proposal"]
    awards      = grants[~grants["type"].isin(["international_grant", "submitted", "funded_proposal"])]

    # Awards to the university on proposals I helped write. Shown at the full award
    # amount, so they stay out of the personal grant total below.
    if not funded.empty:
        st.markdown("#### Funded Proposals")
        st.caption("Proposals I helped write that were funded — full award to the University of Florida; "
                   "not included in the grant total below.")
        for _, row in funded.iterrows():
            card(f"{row['title']}  ·  ${int(row['amount']):,}",
                 f"<strong>Agency:</strong> {row['agency']}<br>"
                 f"<strong>Role:</strong> {row['role']}<br><em>{row['description']}</em>")

    g1, g2 = st.columns(2)
    with g1:
        st.markdown("#### Competitive Grants")
        for _, row in competitive.iterrows():
            amt = f"${int(row['amount']):,}"
            card(f"{row['title']}  ·  {amt}",
                 f"<strong>Agency:</strong> {row['agency']}  ·  <strong>Year:</strong> {int(row['year'])}<br>"
                 f"<strong>Role:</strong> {row['role']}<br><em>{row['description']}</em>")
        total = competitive["amount"].sum()
        st.metric("Total Competitive Grant Funding", f"~${total:,.0f}")

    with g2:
        st.markdown("#### Scholarships, Fellowships & Awards")
        for _, row in awards.iterrows():
            amt = f" · {row['currency']}{int(row['amount']):,}" if row["amount"] > 0 else ""
            card(f"{row['title']}{amt}",
                 f"{row['agency']} · {row['year']}<br><em>{row['description']}</em>")

    if not submitted.empty:
        st.markdown("---")
        st.markdown("#### Grants Under Review")
        st.caption("Submitted proposals — pending review; not yet funded.")
        for _, row in submitted.iterrows():
            card(row["title"],
                 f"<strong>Agency:</strong> {row['agency']}  ·  <strong>Submitted:</strong> {int(row['year'])}<br>"
                 f"<strong>Role:</strong> {row['role']}<br><em>{row['description']}</em>")


# =============================================================================
# PAGE 4 — Teaching, Mentoring & Leadership
# =============================================================================
elif page == "🎓  Teaching & Leadership":
    st.title("Teaching, Mentoring & Leadership")
    st.markdown("---")

    metric_row([
        ("Junior Scientists Mentored", "7",  "Across UF, MOA, NTU"),
        ("Teaching Roles",             "3",  "TA & Lecturer positions"),
        ("Outreach Events",            "10+","Workshops, lectures, tours"),
        ("Leadership Positions",       "4",  "President, VP, Co-Chair, Representative"),
    ])
    st.markdown("---")

    # Teaching
    st.markdown("### 🎓 Teaching Experience")
    t1, t2, t3 = st.columns(3)
    with t1:
        card("Lecturer — STEM Scientific Writing",
             "DXR Healthy Academy, 2025<br>"
             "Designed and taught 10-course curriculum on research article structure and scientific grammar "
             "for high school students preparing competitive science fair manuscripts.")
    with t2:
        card("Teaching Assistant — Fungal Plant Pathogens",
             "University of Florida, 2024<br>"
             "Lecturer: Dr. Jeffrey A. Rollins. Assisted in course material development and laboratory "
             "preparation, specializing in Mucoromycota.")
    with t3:
        card("Teaching Assistant — Mycology",
             "National Taiwan University, 2018–2019<br>"
             "Lecturer: Dr. Hiran Ariyawansa. Independently managed student lab sessions and graded "
             "projects, focusing on Mucoromycota and Ascomycota.")

    st.markdown("---")

    # Mentoring
    st.markdown("### 🧑‍🔬 Research Mentoring (7 Junior Scientists)")
    m1, m2 = st.columns([3, 2])
    with m1:
        with st.expander("View all mentees", expanded=True):
            st.markdown("""
| Period | Institution | Mentee | Role | Key Training |
|--------|------------|--------|------|-------------|
| 2025–Present | University of Florida | Savannah Beaulieu | Undergrad RA | Fungal isolation, DNA extraction, PCR amplification |
| 2021–2022 | MOA Hualien Station | Tzu-Ching Yang | Research Assistant | Viral RNA extraction, RT-PCR disease diagnostics |
| 2021–2022 | MOA Hualien Station | Tzu-Ching Cheng | Intern | Single-spore isolation, culture maintenance |
| 2018–2020 | National Taiwan University | Chien-Yuan Wang | M.S. Student | Experimental design, greenhouse pathogenicity assays |
| 2018–2020 | National Taiwan University | Hsiang-Ching Weng | M.S. Student | EC50 fungicide sensitivity, field disease scouting |
| 2018–2020 | National Taiwan University | Chia-Yun Yen | Undergrad | DNA extraction, field scouting protocols |
| 2018–2020 | National Taiwan University | Yu-Tseng Lin | Undergrad | DNA extraction, field scouting protocols |
""")
    with m2:
        st.metric("Institutions", "3", "UF, MOA, NTU")
        st.metric("M.S. Students Mentored", "2")
        st.metric("Undergrad & RA Mentored", "5")

    st.markdown("---")

    # Leadership
    st.markdown("### 🏛️ Leadership Experience")
    l1, l2 = st.columns(2)
    with l1:
        card("President — Florida Gainesville Taiwanese Association (2026–Present)",
             "Lead a five-member volunteer board and six committees. Co-hosted the 2026 Mid-Autumn community "
             "event with the UF Taiwanese Student Association and launched the association's website for "
             "event registration and community services.")
        card("Organizer & Panelist — Ask the Postdocs, UF Plant Pathology (Oct 2026)",
             "Organized a qualifying-exam prep and Ph.D. Q&A session for plant pathology graduate "
             "students, with a panel of seven postdocs (in person and on Zoom).")
        card("Vice President (Event Coordinator) — UF Plant Pathology Graduate Student Organization (2025–2026)",
             "Led operations for 50+ member organization; managed schedules, events, meeting agendas, "
             "and internal communications. Served as primary bridge between student body and faculty administration.")
        card("Elected Student Representative — NCHU Student Council (2016–2017)",
             "Represented student body at National Chung Hsing University; advocated for student welfare and academic policies.")
    with l2:
        card("Co-Chair, Events Committee — UF Plant Science Council (2025–2026)",
             "Orchestrated the Plant Science Symposium (400+ attendees) and social events; "
             "oversaw logistics, vendor coordination, and budget allocation.")
        card("Field Trip Coordinator — UF Plant Science Council (May 2026)",
             "Planned and led the council's Oregon research field trip end-to-end — built the full "
             "itinerary and logistics for visits to a forest seedling nursery, USDA-ARS, and the "
             "USDA Forest Service Dorena Genetic Resource Center.")
        card("Counselor — NEO Education College Summer Camp (2024)",
             "Facilitated educational programming for college-bound students.")

    st.markdown("---")

    # Peer Review & Service
    st.markdown("### 🔍 Peer Review & Professional Service")
    pr1, pr2, pr3 = st.columns(3)
    with pr1:
        card("Journal Reviewer",
             "<em>Physiological and Molecular Plant Pathology</em> — reviewed original research and review articles (2025)")
    with pr2:
        card("Book Chapter Reviewer",
             "American Phytopathological Society — reviewed Chapter III for the <em>Compendium of Pepper Diseases</em> (2025)")
    with pr3:
        card("Regional Scientific Reviewer",
             "Junior Science & Humanities Symposium (U.S. Dept. of Defense, 2025) — "
             "evaluated experimental design for 10 independent STEM research investigations")

    st.markdown("---")

    # Extension & Outreach
    st.markdown("### 📣 Extension & Outreach")
    with st.expander("Workshop Speaker (4)", expanded=True):
        st.markdown("""
- **2026** — *Plant Disease Diagnostic Workshop* | 2026 Plant Science Symposium — Educated students (n=7) on biotic and abiotic disease identification
- **2025** — *4-H University Workshop* | Florida 4-H Foundation — Trained students (n=10) on identifying plant diseases and using photographic leaf data to train AI models
- **2025** — *Plants Get Sick Too Teacher Workshop* | K-12 Professional Development — Co-led PD for K-12 teachers (n=25) on Florida plant diseases
- **2024–2025** — *Annual UF Workshop on the Plant Immune System* | K-12 Professional Development — contributed content for K-12 teachers (n=8)
""")

    with st.expander("Guest Lecturer (2)"):
        st.markdown("""
- **2025** — SEFS Program | Miami-Dade high school — plant anatomy and evolution for K-12 students (n=60)
- **2025** — SEFS Program | Boca Raton high school — plant science careers for K-12 students (n=50)
""")

    with st.expander("Tour Host & Event Organizer"):
        st.markdown("""
**Tour Host (3):**
- 2025 — APS Joint Meeting Caribbean & Southern Division: UF laboratory tours for college students (n=50)
- 2025 — Florida Junior Academy's JSHS 2025: UF laboratory tours for high school students (n=30)
- 2024 — UF/IFAS Spring Festival: Plant fungal pathogen culture display for local community

**Event Organizer (6):**
- 2026 — Ask the Postdocs: Qualifying Exam Prep & Ph.D. Q&A (UF Plant Pathology)
- 2026 — 10th Annual Plant Science Symposium
- 2025 — 2025 Joint Meeting of the Caribbean and Southern Division APS
- 2021 — Welsh Onion Conservation Healthy Seedlings Workshop
- 2021 — Welsh Onion IPM and Reduce Costs through Rational Use of Chemicals Workshop
- 2019 — Annual Meeting of Mycological Society ROC Taiwan
""")

    st.markdown("---")
    st.markdown("### 📸 Activity Photos")

    _TEACHING_KEYWORDS = (
        "poster", "talk", "presentation", "conference",
        "workshop", "leadership", "teaching", "outreach",
    )
    _assets_t = ROOT / "assets"
    _activity_imgs = []
    if _assets_t.exists():
        for _f in sorted(_assets_t.iterdir()):
            if (any(kw in _f.stem.lower() for kw in _TEACHING_KEYWORDS)
                    and _f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")):
                _activity_imgs.append(_f)

    if _activity_imgs:
        _render_image_grid(_activity_imgs, cols=3)
    else:
        st.info(
            "📷 Upload photos to `/assets/` with these keywords in the filename:\n\n"
            "**Presentations:** `poster_aps2025.jpg`, `talk_southern_aps.jpg`\n\n"
            "**Workshops:** `workshop_4h_2025.jpg`, `workshop_k12.jpg`\n\n"
            "**Leadership:** `leadership_ppgso.jpg`, `outreach_nfrec.jpg`",
            icon="ℹ️",
        )


# =============================================================================
# PAGE 5 — In the News
# =============================================================================
elif page == "📰  In the News":
    st.title("In the News")
    st.markdown("Research and outreach work featured in media and institutional publications.")
    st.markdown("---")

    news_items = [
        {
            "emoji": "🇺🇸",
            "outlet": "UF/IFAS North Florida Research and Education Center Blog",
            "date": "December 17, 2026",
            "title": "Alternaria Leaf Blight of Carrot: Recognizing the Disease and Managing It in North Florida",
            "title_en": "",
            "description": (
                "Extension article for Florida carrot growers by Sanju Kunwar, Chun-Hsiang (Sean) Wang, "
                "Bob Hochmuth, and Nicholas S. Dufault. It explains how to recognize Alternaria leaf blight "
                "and manage it in North Florida, with field photos by Sean, and points growers to the "
                "UF/IFAS EDIS guide PP392, on which Sean is first author."
            ),
            "url": "https://blogs.ifas.ufl.edu/nfrec/2026/12/17/alternaria-leaf-blight-of-carrot-recognizing-the-disease-and-managing-it-in-north-florida/",
            "tags": ["Alternaria Leaf Blight", "Carrot", "Extension", "UF/IFAS NFREC"],
        },
        {
            "emoji": "🇺🇸",
            "outlet": "UF/IFAS Horticultural Sciences Blog",
            "date": "March 14, 2025",
            "title": "Stakeholders, researchers, and regulators committed to advancing soil health through long-term adoption of cover cropping",
            "title_en": "",
            "description": (
                "Sean Wang (doctoral student, Plant Pathology) is featured in this UF/IFAS blog post "
                "covering the 2025 Annual Soil Health and Cover Crop Training Workshop at the North Florida "
                "Research and Education Center (NFREC), Live Oak, FL. The article describes the USDA-funded "
                "regenerative agriculture project Sean leads under Dr. Gabriel Maltais-Landry and "
                "Dr. Mathews Paret — including results from Corn-Peanut-Carrot rotation trials comparing "
                "traditional vs. regenerative management. Sean also contributed a photo credited in the "
                "article (Photo Credit: UF/IFAS S. Wang)."
            ),
            "url": "https://blogs.ifas.ufl.edu/hosdept/2025/03/14/stakeholders-researchers-and-regulators-committed-to-advancing-soil-health-through-long-term-adoption-of-cover-cropping/",
            "tags": ["USDA-NIFA", "Regenerative Agriculture", "Soil Health", "UF/IFAS"],
            "image": "news_uf_blog_covercrop.jpg",
        },
        {
            "emoji": "🇺🇸",
            "outlet": "UF Department of Plant Pathology — Official Facebook",
            "date": "January 29, 2026",
            "title": "Plant Pathology students lead hands-on disease diagnostic workshop at the 10th Annual UF Plant Science Symposium",
            "title_en": "",
            "description": (
                "The UF Department of Plant Pathology featured Sean Wang in this official post "
                "covering the 10th Annual UF Plant Science Symposium (2026), a student-led event "
                "bringing together researchers, students, and professionals to advance plant sciences. "
                "As Co-Chair of the UF Plant Science Council Events Committee, Sean helped organize "
                "and lead a hands-on workshop on plant disease diagnosis — focused on symptom "
                "recognition and making informed diagnostic decisions. Sean appears in the post's "
                "cover photo conducting microscopy examination of plant disease specimens during "
                "the hands-on lab portion of the workshop."
            ),
            "url": "https://www.facebook.com/UFPlantPathology/posts/pfbid0v8sqqKXYAgZrMsbwYEgZ9p2HjFSnTUiGxfj8vKs24L4USTKomA7N8vDHWiGgjDWVl",
            "tags": ["Plant Science Symposium", "Plant Disease Diagnostics", "Leadership", "UF Plant Pathology"],
            "image": "news_uf_facebook_microscopy.jpg",
        },
        {
            "emoji": "🇹🇼",
            "outlet": "自由時報 (Liberty Times) — Taiwan National Media",
            "date": "May 5, 2021",
            "title": "Hualien successfully completes ex-situ conservation of Sanxing Welsh Onion — 16 tonnes harvested",
            "title_en": "花蓮成功「移地保種」三星蔥 16噸青蔥收成回娘家",
            "description": (
                "This national news report covers the landmark ex-situ germplasm conservation initiative "
                "at Hualien District Agricultural Research and Extension Station (MOA), where Sean served "
                "as Research Assistant & Extension Specialist. Following severe crop damage from prolonged "
                "rainfall in Yilan's Sanxing region, the team relocated and propagated Welsh Onion seed "
                "stock in Hualien over 119 days, producing 16 tonnes across 1 hectare. The initiative — "
                "involving virus screening, soil fertility management, and disease monitoring — was "
                "described as unprecedented by the station and highlighted by national media for "
                "restoring regional crop productivity."
            ),
            "url": "https://news.ltn.com.tw/news/life/breakingnews/3521624",
            "tags": ["Welsh Onion", "IPM", "Extension", "Taiwan MOA", "National Media"],
            "image": "news_libertytimes_welshonion.jpg",
        },
    ]

    for item in news_items:
        tags_html = " ".join(
            f'<span style="background:#e8f5e9;color:#2e7d32;padding:2px 10px;'
            f'border-radius:20px;font-size:0.78rem;margin-right:4px">{t}</span>'
            for t in item["tags"]
        )
        title_display = item["title"]
        if item.get("title_en"):
            title_display += (
                f'<br><span style="font-size:0.9rem;color:#555;font-style:italic">'
                f'{item["title_en"]}</span>'
            )

        thumb_html = ""
        if item.get("image"):
            _ip = ROOT / "assets" / item["image"]
            if _ip.exists():
                _mime, _b64 = _img_b64(_ip)
                thumb_html = (
                    f'<img src="data:image/{_mime};base64,{_b64}" '
                    f'style="width:200px;height:150px;object-fit:cover;border-radius:8px;'
                    f'flex-shrink:0" alt="{item["outlet"]}" />'
                )

        text_html = (
            f'<div style="flex:1;min-width:260px">'
            f'<div style="font-size:0.82rem;color:#888;margin-bottom:0.3rem">'
            f'{item["emoji"]} &nbsp;<strong>{item["outlet"]}</strong>'
            f' &nbsp;·&nbsp; {item["date"]}</div>'
            f'<div style="font-size:1.1rem;font-weight:600;margin-bottom:0.7rem;color:#1a1a1a">'
            f'{title_display}</div>'
            f'<p style="color:#444;font-size:0.95rem;margin-bottom:0.8rem">'
            f'{item["description"]}</p>'
            f'{tags_html}<br><br>'
            f'<a href="{item["url"]}" target="_blank" style="color:#2e7d32;font-weight:500">'
            f'Read the full article →</a>'
            f'</div>'
        )

        st.markdown(
            f'<div style="border:1px solid #e0e0e0;border-radius:10px;padding:1.4rem 1.6rem;'
            f'margin-bottom:1.4rem;background:#fafafa;display:flex;gap:1.3rem;'
            f'align-items:flex-start;flex-wrap:wrap">'
            f'{thumb_html}{text_html}'
            f'</div>',
            unsafe_allow_html=True,
        )


# =============================================================================
# PAGE 6 — Contact & CV
# =============================================================================
elif page == "📬  Contact & CV":
    st.title("Contact & Download CV")
    st.markdown("---")

    c_left, c_right = st.columns([2, 3], gap="large")

    with c_left:
        st.markdown("### Get in Touch")
        st.markdown(
            "Happy to discuss research collaborations, speaking invitations, "
            "or academic and industry opportunities."
        )
        st.markdown("---")
        contact_items = [
            ("📧", "Email",          P["email"],      f"mailto:{P['email']}"),
            ("📍", "Location",       P["location"],   None),
            ("🎓", "Google Scholar", "Scholar Profile", P["google_scholar"]),
            ("💼", "LinkedIn",       "LinkedIn Profile", P["linkedin"]),
            ("🏛️", "UF Page",       "UF Plant Pathology", P["uf_page"]),
        ]
        for icon, label, value, link in contact_items:
            link_html = f'<a href="{link}" target="_blank">{value}</a>' if link else value
            st.markdown(
                f"<div style='background:#f8f9fa;border-left:4px solid #2e7d32;"
                f"padding:.7rem 1rem;border-radius:4px;margin-bottom:.6rem'>"
                f"{icon} &nbsp;<strong>{label}:</strong>&nbsp; {link_html}</div>",
                unsafe_allow_html=True,
            )

    with c_right:
        st.markdown("### Download Full CV")
        raw_cv = cv_bytes(P["cv_filename"])
        if raw_cv:
            st.download_button(
                label="⬇️  Download CV (PDF)",
                data=raw_cv,
                file_name=P["cv_filename"],
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.info(
                f"📎 Place **`{P['cv_filename']}`** in the `/assets/` folder to enable download.",
                icon="ℹ️",
            )
            st.button("⬇️  Download CV (PDF) — coming soon", disabled=True, use_container_width=True)

        st.markdown("---")
        st.markdown("### Research Interests & Collaboration")
        for item in COLLAB["interests"]:
            st.markdown(f"- {item}")

        st.markdown("---")
        st.markdown("### Current Availability")
        s1, s2 = st.columns(2)
        with s1:
            open_to_md = "<br>".join(f"✅ {o}" for o in COLLAB["open_to"])
            card("Open To", open_to_md)
        with s2:
            card("Timeline",
                 f"🎓 Ph.D. completed: {COLLAB['expected_graduation']}<br>"
                 "🔬 Postdoc — UF/IFAS NFREC, Quincy (2026–present)<br>"
                 "📅 Available for discussions now")
