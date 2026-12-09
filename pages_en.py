"""English pages for cea.mn/en/ — text from the company's English copy (Веб сайт - Англи хэл.docx)."""
from build import img, page_hero, cta_pair, ARROW, TURBINES, PLUS, SCENE_SVG

L = "en"
LIME = 'style="color:#C8F31D"'
PAGES_EN = {}

# ---------------- News (full articles) ----------------
# (category, date, title, image or None, [paragraphs or ("ul", [...])])
NEWS_EN = [
    ("achievements", "2024–2025", "ISO Certifications Successfully Recertified", "iso4.jpg", [
        "In 2024 and 2025, Clean Energy Asia LLC successfully completed the surveillance audit of:",
        ("ul", ["ISO 9001:2015 – Quality Management System", "ISO 45001:2018 – Occupational Health and Safety Management System", "ISO 14001:2015 – Environmental Management System"])]),
    ("achievements", "2025", "Exceeded Production and Distribution Target by 111.6%", "turbines-desert.jpg", [
        "In 2024, the Tsetsii Wind Power Plant operated safely without any accidents and supplied 184.4 million kWh of clean energy to the commercial point of the Central Regional Integrated Power Grid. As a result, the plant exceeded the production and distribution target approved by the Energy Regulatory Commission by 11.6%, achieving 111.6% of the planned target.",
        "The peak load of the Central Regional Integrated Power Grid reached 1,655 MW at 19:00 on December 26, 2024. At the time of peak demand, the Tsetsii Wind Power Plant contributed 50 MW, helping prevent the need for restrictions on electricity consumption."]),
    ("achievements", "April 2025", "Young Checkers Athletes Achieve Success at National Championship", None, [
        "The 2025 National Checkers Championship was successfully held in Ulaanbaatar from April 7 to 11, 2025, bringing together more than 600 athletes from 15 provinces to compete and demonstrate their skills and strategic thinking.",
        "A total of 15 young athletes from the Ikh Shankh Örög Checkers Association of Tsogttsetsii Soum participated in the championship and achieved the following results:",
        ("ul", ["B. Dulguun – Bronze medal, 5–6 age category", "B. Iveel – Bronze medal, 7–8 age category", "O. Ariunjargal – Silver medal, 11–13 age category", "B. Oyun-Ujin – Special recognition"]),
        "The athletes also earned qualification rights to participate in the World Checkers Championship.",
        "Clean Energy Asia LLC has been a consistent sponsorship partner of the Ikh Shankh Örög Checkers Association of Tsogttsetsii Soum since 2016, supporting the association's activities and contributing to the development of young athletes through ongoing support for competitions and training."]),
    ("achievements", "December 26, 2024", "Recognized as an Organization Promoting a Healthy and Safe Workplace", "news-safety-award.jpg", [
        "Clean Energy Asia LLC was recognized as an “Organization Promoting a Healthy and Safe Workplace” in the energy sector of Mongolia as part of the annual nationwide recognition program organized by the Ministry of Family, Labour and Social Protection and the Occupational Safety and Health Center.",
        "We received the award on December 26, 2024, in recognition of our commitment to maintaining a safe and healthy working environment."]),
    ("achievements", "", "ISO 45001:2018 and ISO 9001:2015 Lead Auditor Training Completed", None, [
        "We are proud that Ms. Saruul D, HSE Manager of Clean Energy Asia LLC, successfully completed the ISO 45001:2018 Occupational Health and Safety Management System and ISO 9001:2015 Quality Management System Lead Auditor Training organized by the TNV Group in India.",
        "The training provided advanced knowledge and practical skills in auditing and evaluating management systems in accordance with international ISO standards."]),
    ("achievements", "January 2024", "Successfully Implemented ISO Management Systems", "iso3.jpg", [
        "Clean Energy Asia LLC has successfully implemented an Integrated Management System in accordance with the following international standards:",
        ("ul", ["ISO 9001:2015 – Quality Management System", "ISO 45001:2018 – Occupational Health and Safety Management System", "ISO 14001:2015 – Environmental Management System"]),
        "Following the successful implementation and certification process, the Company was officially registered with IAF CertSearch and received its certification certificates.",
        "We extend our sincere congratulations and appreciation to all employees who actively contributed to the successful implementation of the Integrated Management System."]),

    ("social", "2026", "Provided Lunar New Year Support to Senior Citizens", "news-elders.jpg", [
        "As part of our corporate social responsibility initiatives, Clean Energy Asia LLC continues to support local communities and contribute to enabling residents to celebrate Tsagaan Sar, the Mongolian traditional Lunar New Year, with joy and abundance.",
        "Continuing this meaningful tradition, we presented traditional ceremonial food offerings and gifts to senior members of the local community, extending warm wishes for good health, happiness, prosperity, and well-being.",
        "In 2026, we provided Tsagaan Sar support to 50 households with residents aged 70 and above in Siirst Bag, Tsogttsetsii Soum, Omnogobi Aimag, and presented them with commemorative gifts and warm wishes for a prosperous and joyful Lunar New Year."]),
    ("social", "2025–2026", "Tuition Scholarships Awarded to Students", "news-scholarship.jpg", [
        "As part of our corporate social responsibility initiatives, we continued to implement various projects and programs to support local communities.",
        "For the 2025–2026 academic year, the Company awarded tuition scholarships to five students from Tsogttsetsii Soum, Omnogobi Aimag, who have demonstrated strong academic performance, active participation, and initiative while pursuing their chosen fields of study at universities.",
        "We congratulate the students on their achievements and wish them continued success in their academic journey and future endeavors!"]),
    ("social", "2025", "National Spring Tree Planting Day", "news-trees.jpg", [
        "In 2025, Clean Energy Asia LLC participated in the National Tree Planting Day organized as part of Mongolia’s “Billion Trees” National Movement. The event was jointly organized by the Tsogttsetsii Soum Administration, environmental authorities, and mining companies.",
        "As part of the initiative, we contributed to the replanting and restoration of trees at the Tsogttsetsii Soum public park, supporting local environmental protection and green development efforts."]),
    ("social", "February 27, 2025", "Community-Wide Clean-Up Initiative", "g-cleanup.jpg", [
        "On February 27, 2025, in accordance with Order No. A/47 issued by the Governor of Tsogttsetsii Soum on February 19, Clean Energy Asia LLC employees participated in the “Let’s Clean Together” community-wide clean-up campaign.",
        "As part of the initiative, employees of the Tsetsii Wind Power Plant cleaned waste throughout the plant site and carried out site improvement activities, contributing to a cleaner and more sustainable environment."]),
    ("social", "", "Financial Support for the National Naadam Festival", None, [
        "As part of its Memorandum of Understanding on Cooperation for Local Development, Clean Energy Asia LLC provided financial support for the organization of the National Naadam Festival in Tsogttsetsii Soum, Omnogobi Aimag.",
        "We provided this support as part of our commitment to promoting local culture and traditional heritage and actively participating in community activities. This initiative reflects our ongoing commitment to fulfilling our corporate social responsibility and supporting sustainable local community development."]),
    ("social", "", "Bringing Joy to 30 Children", "g-children.jpg", [
        "As part of our corporate social responsibility initiatives and in celebration of the New Year, we brought joy to 30 children living within the Company’s local community impact area in Siirst Bag, Tsogttsetsii Soum, Omnogobi Aimag.",
        "Through this initiative, we aimed to contribute to a joyful and memorable New Year celebration for children in the local community."]),
    ("social", "", "Joined Humanitarian Campaign to Support Herder Communities", "news-livestock.jpg", [
        "Clean Energy Asia LLC joined the “Humanitarian Campaign to Support Herder Communities”, contributing to efforts to provide assistance to herder families in need.",
        "We believe that every act of kindness can make a difference and hope that compassion and solidarity will continue to grow within our communities."]),
    ("social", "", "Annual Lunar New Year Support", None, [
        "As part of our corporate social responsibility initiatives, we provide traditional Tsagaan Sar food offerings each year to senior citizens and households in need in Siirst Bag, Tsogttsetsii Soum, Omnogobi Aimag.",
        "This annual initiative reflects the Company’s ongoing commitment to supporting the local community and preserving Mongolia’s traditional customs and heritage."]),

    ("events", "2025", "World Migratory Bird Day 2025", "news-birds.jpg", [
        "World Migratory Bird Day (WMBD) has been celebrated worldwide since 2006 to raise awareness of the importance of protecting migratory birds and their habitats. Each year, activities such as birdwatching, conservation campaigns, educational programs, and birdwatching excursions are organized around the world.",
        "In 2025, World Migratory Bird Day was celebrated under the theme “Shared Spaces: Creating Bird-Friendly Cities and Communities.”",
        "As part of the 2025 celebration, Clean Energy Asia LLC organized an educational session and birdwatching field trip for Grade 7 and 8 students of Möröödöl School in Tsogttsetsii Soum, Omnogobi Aimag, following an approved program.",
        "We also organized a “Migratory Birds I Know” drawing competition for students from the participating grades. A total of 61 artworks were submitted, and the winning students were recognized and awarded:",
        ("ul", ["1st Place – M. Ariunzaya (Grade 7B)", "2nd Place – B. Ürjinhand (Grade 8A)", "3rd Place – A. Soyombo (Grade 7G)", "3rd Place – R. Enerel (Grade 8A)", "Special Recognition – D. Khishig-Erdene (Grade 7B)"]),
        "The drawing competition aimed to increase students’ knowledge and understanding of the threats facing migratory birds along their migration routes, encourage them to explore potential solutions, and raise awareness of rivers, lakes, and wetlands as critical habitats for migratory birds. The initiative also encouraged students to actively participate in environmental protection.",
        "The birdwatching field trip was conducted around a tailings pond located behind the mine’s waste-rock dump. The students were divided into three groups to observe and identify bird species in the field.",
        "During the field trip, the students recorded several migratory species, including the Ruddy Shelduck, Azure-winged Magpie, Blue Rock Thrush, and Common Sandpiper, as well as resident species such as the Hooded Crow, Eurasian Tree Sparrow, Rock Dove, and Pallas’s Grasshopper Warbler."]),
    ("events", "April 18, 2025", "Presented at the National Forum on Occupational Health and Safety Best Practices 2025", None, [
        "On April 18, 2025, Clean Energy Asia LLC participated in the “Occupational Health and Safety Best Practices 2025” National Forum, organized by the Higher School of Labour and Social Relations under the Confederation of Mongolian Trade Unions.",
        "As part of the forum, D. Saruul, HSE Manager of Clean Energy Asia LLC, delivered a presentation showcasing the Company’s best practices and experience in occupational health and safety (OHS).",
        "The forum brought together representatives from various sectors, including mining, road transportation, construction, energy, education, healthcare, light industry, and housing and public utility services, providing a platform for participants to share their best practices and experiences in occupational health and safety."]),
    ("events", "", "Children’s Drawing Competition for International Children’s Day", None, [
        "At the initiative of Clean Energy Asia LLC employees, we successfully organized a drawing competition for employees’ children in celebration of International Children’s Day.",
        "The competition provided an opportunity for children to showcase their talents, creativity, and imagination. The following children were selected as the top winners:",
        ("ul", ["1st Place – M. Yesu – child of Ö. Erdenechimeg, Procurement Specialist", "2nd Place – B. Iveel – child of D. Saruul, HSE Manager", "3rd Place – B. Misheel – child of D. Balsanjamts, Production Manager"]),
        "The following participants also received Special Recognition Awards for their creative works:",
        ("ul", ["N. Shuteen – child of T. Naranbold, HSE Specialist", "G. Enkhmanlai – child of M. Zula, Finance Manager", "B. Tselmuun – child of D. Balsanjamts, Production Manager"]),
        "We extend our sincere appreciation to all the children who participated in the competition and to their parents for their support. We are pleased to have contributed to making International Children’s Day a meaningful, joyful, and memorable occasion for our employees’ families."]),
    ("events", "March 13, 2024", "Workshop on International Practices in Energy Sector Legislation", "news-usaid.jpg", [
        "On March 13, 2024, we participated, along with representatives of Newcom LLC, in a discussion and workshop on energy sector legislation organized by the Mongolian National Chamber of Commerce and Industry (MNCCI).",
        "The workshop featured Mary Louise, an advisor and legal expert with the Mongolia Energy Governance Program, who shared international practices and experiences in energy sector legislation. Participants discussed the current legal framework governing Mongolia’s energy sector, potential areas for future legislative development, and exchanged views and perspectives."]),
    ("events", "March 7, 2024", "Successfully Participated in the 3rd Carbon Target Forum", "news-forum.jpg", [
        "Mr. Gankhuyag D, CEO of the Company, successfully participated in the 3rd Carbon Target Forum, held in Seoul, Republic of Korea, on March 7, 2024.",
        "During the forum, Mr. Gankhuyag D presented Mongolia’s carbon reduction and sustainable development goals, highlighting the important role of renewable energy in achieving these objectives and supporting the country’s transition toward a sustainable future."]),

    ("training", "April–May", "Training Programs to Support Employees’ Continuous Learning and Development", "news-height.jpg", [
        "As part of its commitment to supporting employees’ continuous learning and development, Clean Energy Asia LLC provides employees with regular opportunities to participate in professional development and skills enhancement training programs.",
        "During April and May, a total of 40 employees participated in 12 different training programs, with some employees attending more than one program.",
        ("ul", ["Occupational Health and Safety Awareness Training – 37 employees", "Working at Heights Safety Training – 40 employees", "Safe Work in Confined Spaces Training – 24 employees", "Lockout/Tagout (LOTO) Training – 24 employees", "Occupational Health and Safety Training for Employers – 9 employees", "Fire Safety and Disaster Preparedness Training – 40 employees", "Training organized by the National Statistics Office of Mongolia – 1 employee", "Training on Violations Identified During Complex Inspections and Preventive Measures (for accountants) – 1 employee", "Legal Training – 1 employee", "Integrated Management System Auditor Training – 5 employees", "ISO Standards Refresher Training for the Working Group – 7 employees", "English Language Training – 1 employee"])]),
    ("training", "March 6–8", "Employees Participated in the Asia Wind Energy Exhibition", "g-expo.jpg", [
        "From March 6 to 8, engineering and technical staff of Clean Energy Asia LLC participated in the Asia Wind Energy Exhibition, held in Taiwan.",
        "The participation provided an opportunity for our employees to gain valuable industry knowledge, exchange experiences, and learn about the latest developments and technologies in the wind energy sector."]),
    ("training", "February 29, 2024", "Regular General Meeting of the Energy Council Held", None, [
        "The regular general meeting of all members of the Energy Council (EC) under the Mongolian National Chamber of Commerce and Industry (MNCCI) was held on February 29, 2024, at the MNCCI conference hall.",
        "The meeting was chaired by D. Gankhuyag, Chairman of the Energy Council. During the meeting, a brief report on the activities carried out since the establishment of the Energy Council on September 13, 2023 was presented. The members also discussed and approved the Rules of Procedure of the Energy Council and its 2024 Work Plan.",
        "In addition, 13 members of the Energy Council’s Executive Committee were elected and approved.",
        "As of February 29, 2024, the Energy Council had expanded to more than 100 members, reflecting its growing engagement and representation within Mongolia’s energy sector."]),

    ("collaboration", "June 2025", "Japanese Investors Visit the Tsetsii Wind Power Plant", "news-investors.jpg", [
        "In June 2025, the directors representing Clean Energy Asia LLC’s Japanese investors visited the Tsetsii Wind Power Plant to gain first-hand insight into its operations and activities.",
        "During the visit, the representatives held detailed discussions on the Company’s operations, technical and economic performance, positive environmental impact, and potential areas for further cooperation."]),
    ("collaboration", "May 29, 2025", "Ministry of Environment and Nippon Koei Sign Memorandum of Understanding", None, [
        "On May 29, 2025, the Ministry of Environment and Tourism of Mongolia and Nippon Koei signed a Memorandum of Understanding (MOU) to pilot a project in Mongolia aimed at promoting natural vegetation, reducing desertification, and supporting ecosystem restoration through the cultivation of environmentally friendly moss. We are pleased to have been selected as the project site for the pilot project."]),
    ("collaboration", "", "Clean Energy Asia LLC and Clean Energy LLC Become Partners in GIZ’s TVET Project", "g-signing.jpg", [
        "Clean Energy Asia LLC and Clean Energy LLC have been officially selected as implementing partners of the Technical and Vocational Education and Training (TVET) project implemented by the Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) and have signed a Memorandum of Understanding (MOU) for the project.",
        "Under this partnership, the companies will work with selected technical and vocational education and training institutions to introduce advanced technologies in the field of renewable energy and develop gender-responsive training programs aligned with the needs of the labor market.",
        "The collaboration will also focus on:",
        ("ul", ["Training teachers and industry trainers as trainer-of-trainers (ToT) to support knowledge transfer;", "Building the capacity of students, trainees, and industry professionals;", "Raising public awareness of new renewable energy technologies;", "Increasing private-sector participation in vocational education and training activities."]),
        "We believe this partnership will contribute to developing a skilled workforce equipped with the knowledge and competencies required for Mongolia’s growing renewable energy sector."]),
    ("collaboration", "May 19–23, 2025", "National Dispatch Center Conducted an Inspection at the Tsetsii Wind Power Plant", "nacelle.jpg", [
        "From May 19 to 23, 2025, the National Dispatch Center SOE conducted a planned remote inspection of the Tsetsii Wind Power Plant to assess its operational risk level, identify measures to mitigate potential risks, and prevent possible incidents.",
        "The inspection was conducted in accordance with applicable energy, occupational health and safety, and construction laws, regulations, and standards, using a total of 401 assessment questions across 23 categories covering all areas of operations.",
        "According to the inspection results, the Tsetsii Wind Power Plant was assessed as having an overall “Low” risk level, with an average compliance score of 99%. The assessment results included:",
        ("ul", ["Technical operation: 99% compliance with applicable laws, regulations, and standards", "Operation of buildings and facilities: 98% compliance", "Occupational health and safety: 100% compliance"]),
        "The overall assessment score averaged 99%, demonstrating the Company’s strong commitment to regulatory compliance, safe operations, and effective risk management."]),
]
CAT_EN = {"achievements": "Achievements & ISO", "social": "Social Relations", "events": "Events", "training": "Training & Development", "collaboration": "Collaboration"}


def slug(t):
    import re
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60]


def body_html(parts):
    out = []
    for p in parts:
        if isinstance(p, tuple):
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in p[1]) + "</ul>")
        else:
            out.append(f"<p>{p}</p>")
    return "".join(out)


def news_card_en(n):
    cat, date, title, image, parts = n
    first = next(p for p in parts if isinstance(p, str))
    if len(first) > 170:
        first = first[:167].rsplit(" ", 1)[0] + "…"
    media = f'<div class="media">{img(image, "")}</div>' if image else '<div class="media media-blank" aria-hidden="true"></div>'
    return f'''<a class="news-card reveal" href="news.html#{slug(title)}" data-news-cat="{cat}">
      {media}
      <div class="news-body">
        <div class="news-meta">{CAT_EN[cat]} {f"<time>{date}</time>" if date else ""}</div>
        <h3 class="h3">{title}</h3>
        <p>{first}</p>
      </div>
    </a>'''


def article_en(n):
    cat, date, title, image, parts = n
    media = f'<a class="art-media" href="images/{image}" target="_blank" rel="noopener">{img(image, title)}</a>' if image else ""
    return f'''<article class="article reveal{'' if image else ' no-img'}" id="{slug(title)}" data-news-cat="{cat}">
      {media}
      <div class="art-body">
        <div class="news-meta">{CAT_EN[cat]} {f"<time>{date}</time>" if date else ""}</div>
        <h3 class="h3">{title}</h3>
        {body_html(parts)}
      </div>
    </article>'''


FAQ_EN = [
    ("Where is the Tsetsii Wind Power Plant located?", "The plant is located approximately 542 km south of Ulaanbaatar and 22 km south of the center of Tsogttsetsii soum in Omnogobi Aimag."),
    ("How many turbines does the plant have and what is its capacity?", "The plant consists of 25 Vestas V110-2.0 MW wind turbine generators manufactured by Vestas, a Danish company, with a total installed capacity of 50 MW."),
    ("How is the electricity delivered to the grid?", "The electricity is delivered through a 32.5 km, double-circuit 110 kV overhead transmission line to the 220/110/35/10 kV Tavan Tolgoi Substation, and the plant operates in parallel with the Central Energy System."),
    ("Who founded the Company?", "Clean Energy Asia LLC was established in November 2012 by Newcom LLC (51%) and SB Energy Corp. (49%)."),
    ("How can I register as a supplier?", "Select “Supplier registration” as the subject on the contact form, or write to us at info@cea.mn."),
]


def faq_en():
    return "".join(f'<details><summary>{q}<span class="pm">{PLUS}</span></summary><p>{a}</p></details>' for q, a in FAQ_EN)


# ================= HOME =================
PAGES_EN["index.html"] = ("Clean Energy Asia LLC – Tsetsii Wind Power Plant",
"Clean Energy Asia LLC operates the 50 MW Tsetsii Wind Power Plant in Omnogobi, Mongolia. Paving the way for prosperity with Mongolian wind.",
f'''<section class="hero" data-slider>
  <div class="hero-media">
    <div class="hero-photo"></div>
  </div>
  <button class="hero-play" type="button" aria-label="Pause slideshow" aria-pressed="false">
    <svg class="i-pause" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg>
    <svg class="i-play" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" style="display:none"><path d="M8 5v14l11-7z"/></svg>
  </button>
  <div class="hero-stats-col" aria-label="Key figures">
    <div class="hs"><span>Installed capacity</span><strong>50 MW</strong></div>
    <div class="hs"><span>Wind turbines</span><strong>25</strong></div>
    <div class="hs"><span>Investment</span><strong>$120M</strong></div>
  </div>
  <a class="scroll-cue" href="#about-home"><i></i>Scroll down</a>
  <div class="container hero-inner">
    <div class="slides" aria-live="polite">
      <div class="slide active" id="slide-1">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Clean Energy Asia LLC</p>
          <h1 class="words">Paving the way for prosperity with Mongolian wind</h1>
          <p>Initiated and successfully implementing the Tsetsii Wind Power Plant project since 2016.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="about.html">About us {ARROW}</a><a class="btn btn-ghost" href="station.html">Explore the wind farm</a></div>
      </div>
      <div class="slide" id="slide-2" aria-hidden="true">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Tsetsii Wind Power Plant</p>
          <h2 class="slide-title words">50 MW of clean energy</h2>
          <p>25 wind turbines operating in parallel with Mongolia's Central Energy System.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="station.html" tabindex="-1">Explore the wind farm {ARROW}</a></div>
      </div>
      <div class="slide" id="slide-3" aria-hidden="true">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Sustainability</p>
          <h2 class="slide-title words">Energy for the future</h2>
          <p>An Integrated Management System certified to ISO 9001, ISO 14001 and ISO 45001.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="sustainability.html" tabindex="-1">Learn more {ARROW}</a></div>
      </div>
    </div>
    <div class="slide-nav" role="group" aria-label="Choose slide">
      <button class="slide-tab active" type="button" data-slide="0" aria-controls="slide-1" aria-current="true"><span class="bar"></span>About us</button>
      <button class="slide-tab" type="button" data-slide="1" aria-controls="slide-2"><span class="bar"></span>Tsetsii Wind Farm</button>
      <button class="slide-tab" type="button" data-slide="2" aria-controls="slide-3"><span class="bar"></span>Sustainability</button>
    </div>
  </div>
</section>

<section class="section" id="about-home">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">About us</span>
      <h2 class="h2 reveal">Turning Mongolian wind into <em>clean energy</em></h2>
    </div>
    <div class="about-split">
      <div class="about-photo reveal">
        {SCENE_SVG}
        <div class="media">{img("station-team.jpg", "Tsetsii Wind Power Plant team")}</div>
        <div class="float-stat"><strong>111.6%</strong><span>of the 2024 production target achieved</span></div>
      </div>
      <div class="about-text reveal">
        <p class="lead">Clean Energy Asia LLC built the Tsetsii Wind Power Plant with USD 120 million in funding, creating more than 300 jobs during construction, including positions for local residents.</p>
        <ul class="check-list">
          <li>Funded by private equity and project financing from EBRD and JICA</li>
          <li>JICA's first private-sector renewable energy project and first co-financed with EBRD</li>
          <li>Integrated ISO 9001, 14001 and 45001 certification</li>
        </ul>
        <div><a class="btn btn-dark" href="about.html">Learn more {ARROW}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Our results</span>
      <h2 class="h2 reveal">Measurable, <em>real</em> results</h2>
    </div>
    <div class="globe-wrap reveal">
      <canvas id="globe" aria-hidden="true"></canvas>
      <div class="gcard g1"><strong>50 MW</strong><span>Installed capacity</span></div>
      <div class="gcard g2"><strong>184.4M</strong><span>kWh supplied in 2024</span></div>
      <div class="gcard g3"><strong>0</strong><span>Accidents in 2024</span></div>
      <div class="gcard g4"><strong>99%</strong><span>Dispatch Center inspection score, 2025</span></div>
    </div>
    <p class="tagline reveal"><b>Safe.</b> Clean. Sustainable.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Why CEA</span>
      <h2 class="h2 reveal">Responsible, <em>sustainable</em> energy</h2>
    </div>
    <div class="stack-cards">
      <article class="scard">
        <div class="scard-body"><span class="n">01</span><p class="kicker">Quality &amp; standards</p><h3>Integrated Management System</h3><p>Since 2024 we have operated an Integrated Management System to ISO 9001, ISO 14001 and ISO 45001, with surveillance audits completed in 2024 and 2025.</p></div>
        <div class="media">{img("g-team.jpg", "Clean Energy Asia team")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">02</span><p class="kicker">Safety</p><h3>Safety first</h3><p>Recognized in December 2024 as an “Organization Promoting a Healthy and Safe Workplace” in Mongolia's energy sector.</p></div>
        <div class="media">{img("g-orange.jpg", "Employees in safety gear")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">03</span><p class="kicker">Environment</p><h3>Caring for the Gobi</h3><p>We conduct environmental and vegetation protection activities, monitor pastureland use, and implement biological restoration initiatives.</p></div>
        <div class="media">{img("green.jpg", "")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">04</span><p class="kicker">Community</p><h3>Together with Tsogttsetsii</h3><p>Scholarships for students, support for senior citizens and fodder for herders — around 10 local activities every year.</p></div>
        <div class="media">{img("news-scholarship.jpg", "")}</div>
      </article>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">News</span>
      <div class="reveal" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap"><h2 class="h2">Latest <em>news</em></h2><a class="btn btn-dark" href="news.html">All news {ARROW}</a></div>
    </div>
    <div class="grid-3">
      {"".join(news_card_en(NEWS_EN[i]) for i in (6, 7, 22))}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">FAQ</span>
      <h2 class="h2 reveal">Frequently asked <em>questions</em></h2>
    </div>
    <div class="faq-grid">
      <div class="faq reveal">{faq_en()}</div>
      <div class="mosaic reveal" aria-hidden="true">
        <div class="media tall">{img("station-team.jpg", "")}</div>
        <div class="media">{img("turbines-desert.jpg", "")}</div>
        <div class="media">{img("nacelle.jpg", "")}</div>
        <div class="media wide">{img("powerlines.jpg", "", "pos-lines")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="final-cta reveal">
      {TURBINES}
      <h2 class="words">Building Mongolia's future with wind, together</h2>
      <p>Contact us about partnerships, supply and career opportunities.</p>
      <div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn btn-lime" href="partnership.html">Partner with us {ARROW}</a><a class="btn btn-ghost" href="contact.html">Contact us</a></div>
    </div>
  </div>
</section>''')


# ================= ABOUT =================
TL_EN = [("2008", "October", "The wind resource assessment was launched."),
         ("2012", "November", "Clean Energy Asia LLC (the Company) was established."),
         ("2014", "", "The Company obtained a special license to construct energy facilities."),
         ("2015", "", "The Feasibility Study and the Detailed Environmental Impact Assessment were prepared and approved."),
         ("2016", "September", "Construction began. Financial close was achieved."),
         ("2017", "", "The Tsetsii Power Plant was connected to the integrated power grid and commercial operations commenced. The Company obtained a license for electricity generation."),
         ("2021", "", "500 million kWh of electricity was supplied to the Central Region integrated grid."),
         ("2022", "", "The Company renewed its electricity generation license."),
         ("2023", "December", "1 billion kWh of electricity was supplied to the Central Region integrated grid. As of 31 December 2023, 508,404 man-hours were worked without any accidents or incidents."),
         ("2024", "January", "The Company implemented an Integrated Management System (ISO 9001:2015, ISO 45001:2018, ISO 14001:2015), became officially registered under international accreditation, and received its certificates of conformity.")]
ACH_EN = [("2017", "Best Construction Project of 2017 in the Energy Sector", ["Best Environmentally Friendly Project of the Year", "Best Independent Power Producer of the Year", "Best New Technology of the Year Award"]),
          ("2017", "“Environmentally Friendly Green Technology Adopter” Award", []),
          ("2017", "Asia-Pacific Wind Energy Deal of the Year", []),
          ("2017", "Best Construction Project Award from the “9 Prides of Omnogobi Province” selection", []),
          ("2018", "Asian Power Awards 2018", []),
          ("2019", "National Winner, Energy Globe National Award 2019", []),
          ("2022", "Best Employer for Social Insurance Contributions", []),
          ("2024", "First place, “Organization Valuing a Healthy and Safe Workplace”", ["Presented in December 2024 by the Occupational Safety and Health Center under the Ministry of Family, Labor and Social Protection, which selects winners nationwide every year."])]

PAGES_EN["about.html"] = ("About Us – Clean Energy Asia LLC",
"About Clean Energy Asia LLC: company overview, CEO message, goal, mission, values, achievements and history.",
f'''{page_hero("About Us", f"Paving the way for prosperity with <span {LIME}>Mongolian wind</span>", "We operate the Tsetsii Wind Power Plant in Omnogobi Aimag and bring international best practice in renewable energy to Mongolia.", L)}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Company <em>overview</em></h2>
      <div class="stack reveal">
        <p class="lead">Clean Energy Asia LLC built the Tsetsii Wind Power Plant with USD 120 million in funding, creating more than 300 jobs during construction, including positions for local residents.</p>
        <p class="lead">The project is funded by a mixture of private equity and project financing from the European Bank for Reconstruction and Development (EBRD) and the Japan International Cooperation Agency (JICA). It is JICA's first funding of a private-sector project in the renewable energy sector, as well as the first project co-financed with EBRD.</p>
      </div>
    </div>
    <div class="stats light reveal">
      <div class="stat"><strong>$120 <small>million</small></strong><span>Investment</span></div>
      <div class="stat"><strong>300<small>+</small></strong><span>Employees during construction</span></div>
      <div class="stat"><strong>100<small>%</small></strong><span>Renewable energy</span></div>
    </div>
  </div>
</section>

<section class="section section-white" id="ceo">
  <div class="container ceo-grid">
    <div class="ceo-photo reveal">
      <div class="media ratio-portrait round">{img("ceo.jpg", "D. Gankhuyag, Chief Executive Officer")}</div>
      <p class="ceo-name">D. Gankhuyag<span>Chief Executive Officer</span></p>
    </div>
    <div class="ceo-letter reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Message from the <em>Chief Executive Officer</em></h2>
      <p class="ceo-hello">Greetings and welcome!</p>
      <p>With the construction of the first wind power plant in Mongolia's Gobi region in 2016, Mongolia began generating electricity from the Gobi winds and increased its renewable energy capacity by 50 MW. Clean Energy Asia, the developer, is bringing new productivity and new ideas into the fundamentals of the energy sector to take it to the next level. We produce clean electricity from wind power and work to deliver more advanced technological processes to meet the public demand.</p>
      <p>With a capacity of 218.4 million kWh per year, the Tsetsii Wind Power Plant can supply electricity to 70,000 households. Since 2017, the Tsetsii Wind Power Plant has been consistently supplying 2–3% of the Central Region energy system's total annual consumption. Each year we reduce greenhouse gas emissions by 145,000 tons and save 85,000 tons of coal and 1.0 million tons of water, delivering a significant positive impact to the environment. Total reduction of greenhouse gas emissions to date is 1,300,000 tons. As part of our social responsibility, we implement many environmentally friendly projects and programs aimed at supporting local development.</p>
      <p>In 2017, we signed a memorandum of cooperation with the leadership of Tsogttsetsii Soum in Omnogobi Aimag and Siirst Bag. Under this memorandum, we regularly support around 10 activities each year, including assisting five students from below-subsistence-income households, providing fodder to herders for winter preparation, and supporting local organizations and youth development. Electricity is an essential part of our everyday lives, just like food, and the solution to meeting this demand with environmentally friendly technology is renewable energy. Furthermore, we will mobilize all our resources and efforts to reduce humanity's impact on global warming and climate change.</p>
      <p class="ceo-sign">Sincerely,<br><b>D. Gankhuyag, Chief Executive Officer</b></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid-2">
    <div class="card reveal" style="padding:44px">
      <p class="eyebrow" style="color:#0E6B75">Our goal</p>
      <h3 class="h3" style="font-size:28px">To become a world-leading wind power plant</h3>
    </div>
    <div class="card reveal" style="padding:44px;background:#0B1F24;color:#fff">
      <p class="eyebrow" style="color:#C8F31D">Our mission</p>
      <h3 class="h3" style="font-size:28px">Paving the way for prosperity with Mongolian wind</h3>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Our <em>values</em></h2>
    <div class="grid-4">
      <article class="card reveal"><span class="num">01</span><h3 class="h3">Safety</h3><p>We put safety first and work to prevent incidents in our operations.</p></article>
      <article class="card reveal"><span class="num">02</span><h3 class="h3">Knowledge</h3><p>We foster a culture of continuous learning, adopt the latest technologies, and approach our work with professionalism and initiative.</p></article>
      <article class="card reveal"><span class="num">03</span><h3 class="h3">Collaboration</h3><p>We work as a team, sharing knowledge and expertise to achieve success together.</p></article>
      <article class="card reveal"><span class="num">04</span><h3 class="h3">Integrity</h3><p>We comply with all applicable Mongolian laws and legislation, obey workplace policies and procedures, and conduct our daily operations in an honest, faithful and ethical way.</p></article>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:56px">Historical <em>timeline</em></h2>
    <ol class="vtl">{"".join(f'<li class="reveal"><div class="vtl-year">{y}{f"<small>{m}</small>" if m else ""}</div><p>{t}</p></li>' for y, m, t in TL_EN)}</ol>
  </div>
</section>

<section class="section section-white">
  <div class="container grid-2">
    <a class="link-card reveal" href="structure.html"><div class="media">{img("office.jpg", "Naiman Zovkhis Building")}</div><div class="lc-body"><p class="eyebrow">About us</p><h3 class="h3">Structure &amp; Address</h3><p>Organizational structure, departments, head office and plant location.</p><span class="link-arrow">Learn more {ARROW}</span></div></a>
    <a class="link-card reveal" href="iso.html"><div class="media">{img("iso4.jpg", "Integrated Management System certificate")}</div><div class="lc-body"><p class="eyebrow">About us</p><h3 class="h3">ISO Standards</h3><p>ISO 9001, ISO 14001, ISO 45001 and Integrated Management System certificates.</p><span class="link-arrow">Learn more {ARROW}</span></div></a>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:48px">Our <em>achievements</em></h2>
    <ul class="ach-list">{"".join(f'<li class="reveal"><span class="ach-year">{y}</span><div><h3>{t}</h3>{("<ul>" + "".join(f"<li>{x}</li>" for x in sub) + "</ul>") if sub else ""}</div></li>' for y, t, sub in ACH_EN)}</ul>
    <div class="awards">
      <figure class="award reveal">{img("award-apa2017.png", "Asian Power Awards 2017")}<figcaption>Asian Power Awards 2017</figcaption></figure>
      <figure class="award reveal">{img("award-apa2018.png", "Asian Power Awards 2018")}<figcaption>Asian Power Awards 2018</figcaption></figure>
      <figure class="award reveal">{img("award-ijglobal.png", "IJGlobal Awards 2017")}<figcaption>IJGlobal Awards 2017</figcaption></figure>
      <figure class="award reveal">{img("award-energyglobe.png", "Energy Globe National Award 2019")}<figcaption>Energy Globe National Award 2019 — Tsetsii Wind Farm</figcaption></figure>
    </div>
    <div class="grid-2" style="margin-top:24px">
      <figure class="photo-cap reveal"><div class="media ratio-photo round">{img("news-safety-award.jpg", "Healthy and Safe Workplace award")}</div><figcaption>“Organization Valuing a Healthy and Safe Workplace” — first place, December 2024</figcaption></figure>
      <figure class="photo-cap reveal"><div class="media ratio-photo round">{img("news-award-ceremony.jpg", "Award ceremony")}</div><figcaption>Award ceremony</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#0E6B75">Company culture &amp; environment</p>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Our <em>culture</em></h2>
      <p class="lead">The culture at Clean Energy Asia LLC is built on trust, open communication, professional growth and shared success. We listen to our employees' voices, support new initiatives, and strive to create an environment where people can express themselves and grow.</p>
      <a class="link-arrow" href="careers.html">Five reasons to work with us {ARROW}</a>
    </div>
    <div class="media ratio-photo round reveal">{img("g-team.jpg", "Clean Energy Asia team")}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Our <em>partners</em></h2>
    <div class="logos reveal">
      <div>{img("partner-energy.png", "Ministry of Energy of Mongolia")}</div><div>{img("partner-mncci.png", "Mongolian National Chamber of Commerce and Industry")}</div><div>{img("partner-giz.png", "GIZ")}</div>
    </div>
  </div>
</section>

{cta_pair(L)}''')


# ================= STATION =================
PAGES_EN["station.html"] = ("Tsetsii Wind Power Plant – Clean Energy Asia LLC",
"The 50 MW Tsetsii Wind Power Plant with 25 Vestas V110-2.0 MW wind turbine generators in Omnogobi, Mongolia.",
f'''{page_hero("Wind Farm", f"Tsetsii Wind <span {LIME}>Power Plant</span>", "Located approximately 542 km south of Ulaanbaatar and 22 km south of the center of Tsogttsetsii soum in Omnogobi Aimag.", L)}

<section class="section">
  <div class="container">
    <div class="stats light reveal">
      <div class="stat"><strong>50 <small>MW</small></strong><span>Total installed capacity</span></div>
      <div class="stat"><strong>25</strong><span>Vestas V110-2.0 MW wind turbine generators</span></div>
      <div class="stat"><strong>80 <small>m</small></strong><span>Tower height</span></div>
      <div class="stat"><strong>32.5 <small>km</small></strong><span>Double-circuit 110 kV overhead transmission line</span></div>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="feature reveal">
      <div class="media">{img("station-team.jpg", "Tsetsii Wind Power Plant substation and team")}</div>
      <div class="feature-body">
        <p class="eyebrow">About Tsetsii Wind Farm</p>
        <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Connected to the Central Energy System</h2>
        <p>The Tsetsii Wind Power Plant has a total installed capacity of 50 MW and consists of 25 Vestas V110-2.0 MW wind turbine generators manufactured by Vestas, a Danish company. These turbines are designed for operation under IEC Class IIIA wind conditions, in accordance with the standards of the International Electrotechnical Commission (IEC).</p>
        <p>The Plant is equipped with a 110/35 kV high-voltage switchgear facility and control and monitoring systems. The electricity generated is delivered through a 32.5 km, double-circuit 110 kV overhead transmission line to the 220/110/35/10 kV Tavan Tolgoi Substation, and the Plant operates in parallel with the Central Energy System.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Inside the <em>turbine</em></h2>
      <p class="lead reveal">Blades, yaw system, pitch system and the 110/35 kV switchgear — the path from the wind to the consumer.</p>
    </div>
    <a class="media round reveal org" href="images/station-infographic.jpg" target="_blank" rel="noopener">{img("station-infographic.jpg", "Tsetsii Wind Power Plant structure and operating principle (in Mongolian)")}</a>
  </div>
</section>

<section class="section">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#0E6B75">By the numbers</p>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">80 m tower, <em>54 m</em> blades</h2>
      <p class="lead">Each turbine tower is 80 meters tall and each blade is 54 meters long. For comparison, the Eiffel Tower in Paris is 330 meters tall.</p>
    </div>
    <div class="media ratio-photo round reveal">{img("eiffel.jpg", "Size comparison of the Eiffel Tower and a wind turbine")}</div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="feature reveal">
      <div class="media">{img("powerlines.jpg", "110 kV transmission line")}</div>
      <div class="feature-body">
        <p class="eyebrow">Transmission line</p>
        <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">32.5 km double-circuit 110 kV overhead line</h2>
        <p>Electricity from the plant is delivered to the Tavan Tolgoi Substation and supplied to the Central Regional Integrated Power Grid.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Technological <em>process</em></h2>
      <p class="lead reveal">Wind depends on air pressure, density and temperature. Heat from the sun creates pressure differences in the atmosphere, which set the air in motion and produce wind.</p>
    </div>
    <ol class="steps">
      <li class="reveal">When the wind speed reaches 3 m/s, the V110-2 wind turbine generator begins to produce electricity</li>
      <li class="reveal">The blades turn the main shaft; a three-stage gearbox increases the rotational speed by a factor of 112.8</li>
      <li class="reveal">The generator rotor induces an electromotive force in the stator windings, producing electricity</li>
      <li class="reveal">A converter (frequency regulator) maintains the frequency at 50 Hz</li>
      <li class="reveal">A 2.0 MVA dry-type transformer steps the voltage up to 35 kV and delivers it to the substation</li>
    </ol>
  </div>
</section>

<section class="section section-dark">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#C8F31D">About renewable energy</p>
      <h2 class="h2">What is <em>renewable energy?</em></h2>
      <p class="lead">Renewable energy is energy derived from sources that are continuously replenished in nature. These include the sun, wind, water and geothermal heat.</p>
      <ul class="check-list" style="margin-top:12px">
        <li>Solar energy – generating electricity from sunlight</li>
        <li>Wind energy – producing electricity with wind turbines</li>
        <li>Hydropower – generating electricity from the flow of water</li>
        <li>Geothermal energy – harnessing heat from beneath the Earth's surface</li>
      </ul>
      <p style="color:var(--ink-mute)">Advantages: environmentally friendly, inexhaustible resources, low air pollution and greenhouse gas emissions.</p>
    </div>
    <div class="media ratio-photo round reveal">{img("renewable.jpg", "Renewable energy")}</div>
  </div>
</section>

{cta_pair(L)}''')


# ================= SUSTAINABILITY =================
PAGES_EN["sustainability.html"] = ("Sustainability – Clean Energy Asia LLC",
"Clean Energy Asia LLC's Integrated Management System policy, ISO certifications, social responsibility and environment.",
f'''{page_hero("Sustainability", f"Clean energy, <span {LIME}>responsible</span> operations", "We comply with the laws and regulations of Mongolia and produce clean electricity that meets international standards for quality and safety.", L)}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Integrated Management <em>System</em></h2>
      <p class="lead reveal">On January 12, 2024, Clean Energy Asia LLC successfully implemented an Integrated Management System in accordance with ISO 9001:2015, ISO 45001:2018, and ISO 14001:2015. We were officially registered with an internationally accredited certification body and received our certification, demonstrating our commitment to quality, occupational health and safety, and environmental management.</p>
    </div>
    <div class="grid-3">
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">Quality</p><h3 class="h3" style="font-size:30px">ISO 9001:2015</h3></article>
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">Environment</p><h3 class="h3" style="font-size:30px">ISO 14001:2015</h3></article>
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">Health &amp; safety</p><h3 class="h3" style="font-size:30px">ISO 45001:2018</h3></article>
    </div>
    <div class="grid-4" style="margin-top:24px">
      {"".join(f'<a class="cert reveal" href="images/iso{i}.jpg" target="_blank" rel="noopener">{img(f"iso{i}.jpg", t)}<span>{t}</span></a>' for i, t in [(3, "ISO 9001:2015"), (1, "ISO 14001:2015"), (2, "ISO 45001:2018"), (4, "Integrated Management System")])}
    </div>
    <a class="link-arrow reveal" href="iso.html" style="margin-top:24px;display:inline-flex">ISO certificate details {ARROW}</a>
  </div>
</section>

<section class="section section-white" id="policy">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Policy</span>
      <h2 class="h2 reveal">Integrated Management <em>System Policy</em></h2>
    </div>
    <p class="lead reveal" style="max-width:900px">Clean Energy Asia LLC complies with the laws and regulations of Mongolia and produces clean electricity that meets the requirements of international standards for quality and safety, with no adverse impact on the environment. By implementing an integrated management system that provides employees with a pleasant, healthy and safe working environment, and by continually improving its implementation, we are becoming a globally competitive power plant.</p>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Annual <em>positive impact</em></h2>
      <p class="lead reveal">Figures from the CEO's message. Total reduction of greenhouse gas emissions to date: 1,300,000 tons.</p>
    </div>
    <div class="impact-imgs reveal">
      <figure>{img("impact-co2.jpg", "")}<figcaption>Greenhouse gas</figcaption></figure>
      <figure>{img("impact-coal.jpg", "")}<figcaption>Coal</figcaption></figure>
      <figure>{img("impact-water.jpg", "")}<figcaption>Water</figcaption></figure>
    </div>
    <div class="stats reveal">
      <div class="stat"><strong>218.4 <small>M kWh</small></strong><span>Annual generation capacity</span></div>
      <div class="stat"><strong>145,000 <small>t</small></strong><span>Greenhouse gas emissions reduced per year</span></div>
      <div class="stat"><strong>85,000 <small>t</small></strong><span>Coal saved per year</span></div>
      <div class="stat"><strong>1.0 <small>M t</small></strong><span>Water saved per year</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid-2">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Social <em>responsibility</em></h2>
      <ul class="check-list">
        <li>Providing partial tuition fee support to university students from local low-income households and herder families.</li>
        <li>Created more than 300 employment opportunities for local residents during the construction of the Tsetsii Wind Power Plant.</li>
        <li>On April 13, 2017, we signed a Memorandum of Understanding on Cooperation for Local Development with the local authorities of Tsogttsetsii Soum, Omnogobi Aimag, and have since provided long-term support to promote sustainable local development.</li>
        <li>We conduct environmental and vegetation protection activities, monitor pastureland use, and implement biological restoration initiatives.</li>
      </ul>
    </div>
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Environ<em>ment</em></h2>
      <p>Mongolia has exceptional potential for generating renewable energy from its abundant wind and solar resources and is actively implementing policies and initiatives to promote and develop renewable energy.</p>
      <ul class="check-list">
        <li><b>Detailed Environmental Impact Assessment Report:</b> the initial DEIA Report for the Tsetsii Wind Power Plant Project.</li>
        <li><b>Government Resolution:</b> the Addendum to the Environmental Baseline Assessment Report was approved as Annex 2 to Government Resolution No. 374 of 2013.</li>
        <li><b>Environmental Management Plan:</b> developed based on the findings of the project’s DEIA and implemented for a period not exceeding five years.</li>
        <li><b>Report:</b> the Environmental Baseline Assessment Report is reviewed, updated and approved every five years, in accordance with applicable requirements.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Waste <em>segregation</em></h2>
      <p class="lead reveal">Waste segregation is an important practice that involves separating waste by type to increase recycling opportunities and reduce environmental pollution.</p>
    </div>
    <div class="grid-4">
      <figure class="waste reveal"><div class="media">{img("waste-recycle.jpg", "")}</div><figcaption><b>01</b> Recyclable</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-organic.jpg", "")}</div><figcaption><b>02</b> Organic</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-residual.jpg", "")}</div><figcaption><b>03</b> Residual</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-hazard.jpg", "")}</div><figcaption><b>04</b> Hazardous</figcaption></figure>
    </div>
    <div class="grid-2" style="margin-top:40px">
      <div class="card reveal"><h3 class="h3">Why is waste segregation important?</h3><ul class="check-list"><li>Reduces environmental pollution</li><li>Provides recyclable materials for recycling facilities</li><li>Reduces the amount of waste sent to landfills</li><li>Creates economic benefits</li></ul></div>
      <div class="card reveal"><h3 class="h3">Tips for effective waste segregation</h3><ul class="check-list"><li>Place designated waste segregation bins at home</li><li>Clean recyclable materials before disposal</li><li>Teach children the importance of waste segregation from an early age</li></ul></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Supporting the <em>local community</em></h2>
    <div class="grid-3">
      <div class="media ratio-photo round reveal">{img("news-elders.jpg", "Lunar New Year support for senior citizens")}</div>
      <div class="media ratio-photo round reveal">{img("news-scholarship.jpg", "Scholarship students")}</div>
      <div class="media ratio-photo round reveal">{img("news-trees.jpg", "Tree planting day")}</div>
      <div class="media ratio-photo round reveal">{img("g-cleanup.jpg", "Clean-up campaign")}</div>
      <div class="media ratio-photo round reveal">{img("news-donation.jpg", "Donation")}</div>
      <div class="media ratio-photo round reveal">{img("news-livestock.jpg", "Support for herders")}</div>
    </div>
  </div>
</section>

{cta_pair(L)}''')


# ================= NEWS =================
filters_en = '<button class="filter" type="button" data-cat="all" aria-pressed="true">All</button>' + "".join(
    f'<button class="filter" type="button" data-cat="{k}" aria-pressed="false">{v}</button>' for k, v in CAT_EN.items())
PAGES_EN["news.html"] = ("News & Updates – Clean Energy Asia LLC",
"News and updates from Clean Energy Asia LLC and the Tsetsii Wind Power Plant.",
f'''{page_hero("News", f"News &amp; <span {LIME}>updates</span>", "", L)}
<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Filter by category">{filters_en}</div>
    <div class="articles">
      {"".join(article_en(n) for n in NEWS_EN)}
    </div>
  </div>
</section>
{cta_pair(L)}''')


# ================= CAREERS =================
JOBS_EN = [
    ("Procurement Specialist", ["Ulaanbaatar", "Full-time"],
     "Evaluate and select suppliers on price, quality, reliability and delivery time; prepare purchase orders within budget; negotiate contracts; monitor supplier performance and keep records. Support the finance team.",
     ["Bachelor's degree in business administration, supply chain, finance or a related field", "2+ years of experience in procurement, finance or accounting", "Proficiency in ERP systems and Excel"]),
    ("Shift Technician", ["Tsetsii Wind Farm", "Shift work"],
     "Ensure normal operation of plant equipment, monitor operations, detect faults, carry out maintenance and preventive inspections, and keep work logs and reports.",
     ["Degree in electrical, mechanical or power engineering", "Knowledge of equipment maintenance and operation", "Able to work in shifts; experience is an advantage"]),
    ("Wind Turbine Generator Technician", ["Tsetsii Wind Farm", "Shift work"],
     "Supervise the maintenance contractor's work under the wind turbine generator service agreement, prepare related documents, procedures and technical studies, and monitor operation and maintenance.",
     ["Bachelor's degree or higher in electrical or mechanical engineering", "2+ years in the energy sector is an advantage", "Professional English; able to work rotational shifts in a rural location"]),
    ("Camp Assistant", ["Tsogttsetsii soum, Omnogobi", "14/14 rotation"],
     "Assist with daily camp operations (kitchen, laundry, ironing) and comply with workplace safety and hygiene requirements.",
     ["Experience in cleaning work", "Hard-working team player", "Health insurance and bonuses provided"]),
]
jobs_en_html = "".join(f'''<details class="job reveal">
      <summary>
        <div><h3 class="h3">{t}</h3><div class="job-tags">{"".join(f'<span class="tag">{x}</span>' for x in tags)}</div></div>
        <span class="plus" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg></span>
      </summary>
      <div class="job-body">
        <div><h4>Responsibilities</h4><p>{desc}</p></div>
        <div><h4>Requirements</h4><ul>{"".join(f"<li>{r}</li>" for r in reqs)}</ul></div>
        <div style="grid-column:1/-1"><a class="btn btn-dark" href="#apply" data-apply="{t}" data-apply-prefix="Job application: ">Apply now {ARROW}</a></div>
      </div>
    </details>''' for t, tags, desc, reqs in JOBS_EN)

REASONS = [("A healthy, positive organizational culture", "We value a culture that places employee health and satisfaction above all. Working in an environment built on mutual respect, open communication and support will nurture your creativity."),
           ("One team with an energetic, skilled workforce", "In an open community where you can share your knowledge and experience and learn from others, you will grow with greater motivation and strength."),
           ("Continuous learning and achievement", "We support in every way all employees who seek new challenges and want to learn and grow. In-house training, international best practices and a career growth policy await you."),
           ("Performance-based pay and career opportunities", "We genuinely value your work. A career path awaits you, with a fair and transparent evaluation system and equal opportunities for advancement."),
           ("Develop your skills across many areas", "Beyond the energy sector, Clean Energy Asia LLC offers opportunities to grow in business management, environment and engineering, and to learn across disciplines.")]

PAGES_EN["careers.html"] = ("Careers – Clean Energy Asia LLC",
"Job vacancies at Clean Energy Asia LLC and the Tsetsii Wind Power Plant.",
f'''{page_hero("Careers", f"Job <span {LIME}>vacancies</span>", "Let's develop Mongolia's renewable energy sector together.", L)}
<section class="section">
  <div class="container grid-2" style="align-items:start">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Five reasons to work at <em>Clean Energy Asia</em></h2>
      <ol class="reasons">{"".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in REASONS)}</ol>
    </div>
    <div class="media ratio-portrait round reveal" style="max-width:none">{img("g-team.jpg", "Clean Energy Asia team")}</div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container stack">
    <h2 class="h2 reveal" style="margin-bottom:24px">Open <em>positions</em></h2>
    {jobs_en_html}
    <p class="form-note" style="margin-top:12px">Send your application to <a href="mailto:info@cea.mn">info@cea.mn</a>. Phone: +976 7000-3183.</p>
  </div>
</section>
<section class="section section-white" id="apply">
  <div class="container grid-2" style="align-items:start">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#0E6B75">Application</p>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Job <em>application</em> form</h2>
      <p class="lead">Choose a position and fill in your details. When you press Send, your email app opens with the completed form.</p>
      <ul class="check-list">
        <li>Please attach your CV and diploma copy to the email that opens</li>
        <li>Phone: <a href="tel:+97670003183">+976 7000-3183</a></li>
      </ul>
    </div>
    <form id="apply-form" class="card form reveal" style="padding:40px" data-mailto="info@cea.mn" novalidate>
      <div class="field full"><label for="a-pos">Position *</label>
        <select id="a-pos" name="subject" data-label="Position" required>
          <option value="">— Select —</option>
          {"".join(f'<option value="Job application: {t}">{t}</option>' for t, _, _, _ in JOBS_EN)}
          <option value="Job application: Open application">Other / open application</option>
        </select></div>
      <div class="field"><label for="a-last">Last name *</label><input id="a-last" name="lastname" data-label="Last name" autocomplete="family-name" required></div>
      <div class="field"><label for="a-first">First name *</label><input id="a-first" name="firstname" data-label="First name" autocomplete="given-name" required></div>
      <div class="field"><label for="a-phone">Phone *</label><input id="a-phone" name="phone" type="tel" data-label="Phone" autocomplete="tel" required></div>
      <div class="field"><label for="a-email">Email *</label><input id="a-email" name="email" type="email" data-label="Email" autocomplete="email" required></div>
      <div class="field"><label for="a-edu">Education &amp; field *</label><input id="a-edu" name="education" data-label="Education" placeholder="e.g. MUST, electrical engineering" required></div>
      <div class="field"><label for="a-exp">Work experience</label>
        <select id="a-exp" name="experience" data-label="Work experience">
          <option value="">— Select —</option><option>No experience</option><option>Up to 1 year</option><option>1–3 years</option><option>3–5 years</option><option>More than 5 years</option>
        </select></div>
      <div class="field"><label for="a-shift">Able to work shifts / on site</label>
        <select id="a-shift" name="shift" data-label="Shift / on-site work">
          <option value="">— Select —</option><option>Yes</option><option>No</option>
        </select></div>
      <div class="field"><label for="a-eng">English level</label>
        <select id="a-eng" name="english" data-label="English level">
          <option value="">— Select —</option><option>Basic</option><option>Intermediate</option><option>Advanced</option><option>Fluent</option>
        </select></div>
      <div class="field full"><label for="a-msg">About you</label><textarea id="a-msg" name="message" data-label="About" placeholder="Last workplace, key skills, why you are interested in this role"></textarea></div>
      <label class="consent full"><input type="checkbox" name="consent" value="Agreed" data-label="Personal data consent" required> I agree that my information will be used only for recruitment purposes *</label>
      <div class="full"><button class="btn btn-dark" type="submit">Send application {ARROW}</button></div>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>''')


# ================= PROCUREMENT =================
PAGES_EN["procurement.html"] = ("Procurement – Clean Energy Asia LLC",
"Clean Energy Asia LLC procurement principles, process and supplier collaboration policy.",
f'''{page_hero("Procurement", f"Fair and transparent <span {LIME}>procurement</span>", "We bring international best practices into our operations while upholding a responsible procurement system that supports national development.", L)}
<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Our <em>approach</em></h2>
      <div class="stack reveal">
        <p>In purchasing goods, works and services, we follow the core principles of fair competition, transparency, efficiency and quality assurance, and we strive to create an environment that gives suppliers equal and fair opportunities.</p>
        <p>Every stage of the procurement process, from defining needs accurately to selecting suppliers, concluding contracts, and monitoring and evaluating performance, is carried out in a sequential, open and controlled manner. We also aim to develop cooperation with our suppliers based on mutual trust, ethics and social responsibility, and to contribute to building the capacity of domestic producers.</p>
        <p>Clean Energy Asia LLC places particular importance on creating a transparent, stable and fair procurement environment and on ensuring high-quality supply, which is an integral part of our responsible and sustainable development policy.</p>
      </div>
    </div>
    <h2 class="h2 reveal" style="margin:24px 0 40px">Core procurement <em>principles</em></h2>
    <div class="grid-3">
      <article class="card reveal"><h3 class="h3">Fair Competition</h3><p>We create conditions in which suppliers compete on equal terms.</p></article>
      <article class="card reveal"><h3 class="h3">Transparency</h3><p>We keep processes, criteria and decisions clear and open.</p></article>
      <article class="card reveal"><h3 class="h3">Efficiency and Cost Savings</h3><p>We buy the right product, at the right price, at the right time.</p></article>
      <article class="card reveal"><h3 class="h3">Quality Assurance</h3><p>We procure quality products and services in line with technical requirements and standards.</p></article>
      <article class="card reveal"><h3 class="h3">Collaboration</h3><p>We work to foster long-term relationships built on trust.</p></article>
    </div>
  </div>
</section>
<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:48px">The procurement <em>process</em></h2>
    <ol class="steps">
      <li class="reveal">Needs identification</li>
      <li class="reveal">Preparation of technical specifications and tender documents</li>
      <li class="reveal">Supplier selection (through tenders or requests for quotations, where required)</li>
      <li class="reveal">Contract award and performance monitoring</li>
      <li class="reveal">Acceptance of goods, works and services and performance evaluation</li>
    </ol>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="cta cta-lime reveal" style="align-items:flex-start">
      <h2>Supplier collaboration policy</h2>
      <p>Building on mutually beneficial, long-term cooperation, we prefer to work with fair, ethical and responsible suppliers who can meet our quality standards, support environmentally friendly and socially responsible practices, and focus on building the capacity of domestic producers and service providers.</p>
      <a class="btn btn-dark" href="contact.html?subject=supplier#contact-form">Register as a supplier {ARROW}</a>
    </div>
  </div>
</section>''')


# ================= PARTNERSHIP =================
PAGES_EN["partnership.html"] = ("Partnership Opportunities – Clean Energy Asia LLC",
"Collaboration opportunities for university students, interns and high school students.",
f'''{page_hero("Partnership", f"Partnership <span {LIME}>opportunities</span>", "Clean Energy Asia LLC is committed to supporting the education and development of the younger generation and contributing to the development of a skilled workforce for the industry.", L)}
<section class="section">
  <div class="container grid-3">
    <article class="card reveal"><span class="num">01</span><h3 class="h3">University students</h3>
      <ul class="check-list"><li><b>Final-year research projects</b> — support for thesis projects, research activities, access to relevant data, interviews and other academic support.</li><li><b>Industry-focused lectures and meetings</b> — practical insights into the renewable energy sector.</li><li><b>Career guidance</b> — advice to help students explore career paths and make informed decisions.</li></ul></article>
    <article class="card reveal"><span class="num">02</span><h3 class="h3">Internships</h3>
      <ul class="check-list"><li>Structured summer and seasonal internship programs</li><li>Project-based internship opportunities</li><li>Potential employment opportunities for high-performing and proactive interns</li></ul></article>
    <article class="card reveal"><span class="num">03</span><h3 class="h3">High school students</h3>
      <ul class="check-list"><li><b>Workplace visit days</b> — explore a professional work environment first-hand.</li><li><b>Career guidance sessions and talks</b></li><li><b>Training, competitions and projects</b> on renewable energy and environmental topics.</li></ul></article>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container grid-3">
    <div class="media ratio-photo round reveal">{img("g-lecture.jpg", "Lecture for students")}</div>
    <div class="media ratio-photo round reveal">{img("news-birds.jpg", "Student drawing competition")}</div>
    <div class="media ratio-photo round reveal">{img("news-training.jpg", "First aid training")}</div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="cta cta-teal reveal">
      <h2>Send a partnership request</h2>
      <p>Schools, organizations and students are welcome to contact us.</p>
      <a class="btn btn-white" href="contact.html?subject=partnership#contact-form">Send request {ARROW}</a>
    </div>
  </div>
</section>''')


# ================= CONTACT =================
PAGES_EN["contact.html"] = ("Contact Us – Clean Energy Asia LLC",
"Clean Energy Asia LLC address, phone and email.",
f'''{page_hero("Contact", f"Contact <span {LIME}>us</span>", "Send us your questions and feedback.", L)}
<section class="section">
  <div class="container contact-grid">
    <div class="contact-card reveal">
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg></span>
        <div><strong>Address</strong><p>14251 Ulaanbaatar, Mongolia<br>Sukhbaatar District, 1st Khoroo, 21 Seoul Street<br>Naiman Zovkhis Building, 10th Floor</p></div></div>
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></span>
        <div><strong>Phone</strong><p><a href="tel:+97670003183">+(976) 7000 3183</a></p></div></div>
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><polyline points="3 7 12 13 21 7"/></svg></span>
        <div><strong>Email</strong><p><a href="mailto:info@cea.mn">info@cea.mn</a></p></div></div>
    </div>
    <div id="feedback" class="card reveal" style="padding:40px">
      <h2 class="h3" style="font-size:28px">Questions &amp; feedback</h2>
      <form id="contact-form" class="form" data-mailto="info@cea.mn" novalidate>
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" data-label="Name" autocomplete="name"></div>
        <div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" data-label="Email" autocomplete="email" required></div>
        <div class="field full"><label for="f-subject">Subject *</label>
          <select id="f-subject" name="subject" data-label="Subject" required>
            <option value="General inquiry">General inquiry</option>
            <option value="Feedback">Feedback</option>
            <option value="Supplier registration">Supplier registration</option>
            <option value="Partnership">Partnership</option>
            <option value="Careers">Careers</option>
          </select></div>
        <div class="field full"><label for="f-msg">Message *</label><textarea id="f-msg" name="message" data-label="Message" required></textarea></div>
        <div class="full"><button class="btn btn-dark" type="submit">Send {ARROW}</button></div>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container">
    <iframe class="map" title="Naiman Zovkhis Building location" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3318.2791788508625!2d106.9099572!3d47.9146739!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x5d96924fa21861d7%3A0xeca5f38cd589b1fb!2sNaiman%20Zovkhis%20Building%2C%20Seoul%20street-21%2C%201st%20Khoroo%2C%20SBD%20-%201%20khoroo%2C%20Ulaanbaatar%2014251!5e1!3m2!1sen!2smn!4v1756108138581!5m2!1sen!2smn"></iframe>
  </div>
</section>
<script>
  (function(){{var m=location.search.match(/subject=(\\w+)/);if(!m)return;var map={{supplier:'Supplier registration',partnership:'Partnership'}};var s=document.getElementById('f-subject');if(map[m[1]])s.value=map[m[1]];}})();
</script>''')


# ================= STRUCTURE =================
PAGES_EN["structure.html"] = ("Structure & Address – Clean Energy Asia LLC",
"Clean Energy Asia LLC organizational structure, departments, head office and Tsetsii Wind Power Plant location.",
f'''{page_hero("About Us", f"Structure &amp; <span {LIME}>address</span>", "Our governance, departments and where to find us.", L)}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Organizational <em>structure</em></h2>
      <p class="lead reveal">Under the Shareholders' Meeting and the Board of Directors, the Chief Executive Officer leads the Company through the Chief Engineer, the Administration Department and Finance.</p>
    </div>
    <div class="orgchart reveal" role="img" aria-label="Clean Energy Asia LLC organizational chart">
  <div class="oc-top">
    <div class="oc-box oc-gov">Shareholders' Meeting</div>
    <div class="oc-line"></div>
    <div class="oc-board"><div class="oc-box oc-gov">Board of Directors</div><div class="oc-box oc-side">Board Secretary</div></div>
    <div class="oc-line"></div>
    <div class="oc-box oc-ceo">Chief Executive Officer <span>(1)</span></div>
    <div class="oc-line"></div>
  </div>
  <div class="oc-branches">
    <div class="oc-branch">
      <div class="oc-box oc-head">Chief Engineer <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Production <b>19</b></h4><ul><li>Production Manager (1)</li><li>Shift Engineer (5)</li><li>Shift Technician (10)</li><li>Relay Protection &amp; Automation Engineer (2)</li><li>Technical Analysis Specialist (1)</li></ul></div>
        <div class="oc-unit"><h4>Maintenance <b>7</b></h4><ul><li>Maintenance Manager (1)</li><li>Senior Maintenance Engineer &amp; Planner (1)</li><li>SCADA Engineer (2)</li><li>Operations &amp; Maintenance Engineer (2)</li><li>WTG Technician (1)</li></ul></div>
        <div class="oc-unit"><h4>HSE &amp; Technical Control <b>3</b></h4><ul><li>HSE Manager (1)</li><li>OHS Specialist (2)</li></ul></div>
      </div>
    </div>
    <div class="oc-branch">
      <div class="oc-box oc-head">Administration — Director <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Administration <b>2</b></h4><ul><li>Administrative Specialist (1)</li><li>Compliance &amp; HR Specialist (1)</li></ul></div>
        <div class="oc-unit"><h4>Supply &amp; Services <b>13</b></h4><ul><li>Supply &amp; Services Manager (1)</li><li>Facilities Specialist (2)</li><li>Driver (2)</li><li>Assistant (2)</li><li>Cook (2)</li><li>Cleaner (4)</li></ul></div>
      </div>
    </div>
    <div class="oc-branch oc-narrow">
      <div class="oc-box oc-head">Finance Manager <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Finance <b>3</b></h4><ul><li>Accountant (1)</li><li>Procurement Specialist (1)</li></ul></div>
      </div>
    </div>
  </div>
</div>
    <p class="form-note" style="margin-top:16px">Numbers in brackets show headcount. <a href="images/org-chart.jpg" target="_blank" rel="noopener">View the original chart (in Mongolian)</a></p>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Our <em>address</em></h2>
    <div class="grid-2" style="align-items:stretch">
      <div class="addr-card reveal">
        <div class="media ratio-wide">{img("office.jpg", "Naiman Zovkhis Building, Ulaanbaatar")}</div>
        <div class="addr-body">
          <p class="eyebrow" style="color:#0E6B75">Head office</p>
          <h3 class="h3">Ulaanbaatar</h3>
          <p>10th Floor, Naiman Zovkhis Building<br>21 Seoul Street, 1st Khoroo, Sukhbaatar District<br>Ulaanbaatar 14251</p>
          <p>Phone: <a href="tel:+97670003183">+(976) 7000 3183</a><br>Email: <a href="mailto:info@cea.mn">info@cea.mn</a></p>
          <a class="link-arrow" href="contact.html">Map &amp; contact {ARROW}</a>
        </div>
      </div>
      <div class="addr-card reveal">
        <div class="media ratio-wide">{img("turbines-desert.jpg", "Tsetsii Wind Power Plant")}</div>
        <div class="addr-body">
          <p class="eyebrow" style="color:#0E6B75">Power plant</p>
          <h3 class="h3">Tsetsii Wind Power Plant</h3>
          <p>Tsogttsetsii soum, Omnogobi Aimag<br>22 km south of the soum center<br>Approximately 542 km south of Ulaanbaatar</p>
          <a class="link-arrow" href="station.html">About the wind farm {ARROW}</a>
        </div>
      </div>
    </div>
  </div>
</section>

{cta_pair(L)}''')


# ================= ISO =================
CERTS_EN = [("iso4", "Integrated Management System", "ISO 9001, ISO 14001 and ISO 45001 combined", "240109107601", "Comprises certification nos. 240109017601, 240109027601 and 240109037601"),
            ("iso3", "ISO 9001:2015", "Quality Management System", "240109017601", "Consistent quality of operations and services"),
            ("iso1", "ISO 14001:2015", "Environmental Management System", "240109027601", "Reducing adverse environmental impact"),
            ("iso2", "ISO 45001:2018", "Occupational Health and Safety Management System", "240109037601", "Protecting the life and health of every employee")]
PAGES_EN["iso.html"] = ("ISO Standards – Clean Energy Asia LLC",
"Clean Energy Asia LLC ISO 9001:2015, ISO 14001:2015, ISO 45001:2018 and Integrated Management System certificates.",
f'''{page_hero("About Us", f"ISO <span {LIME}>standards</span>", "We have implemented and certified an Integrated Management System covering quality, environment, and occupational health and safety.", L)}

<section class="section">
  <div class="container">
    <div class="stats light reveal">
      <div class="stat"><strong>3</strong><span>International standards</span></div>
      <div class="stat"><strong>2024</strong><span>First certified</span></div>
      <div class="stat"><strong>2027</strong><span>Recertification due</span></div>
    </div>
    <div class="iso-list">{"".join(f"""
      <article class="iso-card reveal">
        <a class="iso-img" href="images/{f}.jpg" target="_blank" rel="noopener">{img(f + ".jpg", t + " certificate")}</a>
        <div class="iso-body">
          <h3 class="h3">{t}</h3>
          <p class="iso-sub">{sub}</p>
          <p>{d}</p>
          <dl>
            <dt>Certificate no.</dt><dd>{n}</dd>
            <dt>Initial issue</dt><dd>9 January 2024</dd>
            <dt>Valid until</dt><dd>8 January 2027</dd>
            <dt>Scope</dt><dd>Electricity Production and Transmission</dd>
          </dl>
        </div>
      </article>""" for f, t, sub, n, d in CERTS_EN)}
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Certification <em>body</em></h2>
      <p class="lead">Certificates were issued by TNV Certification Pvt. Ltd, accredited by the United Accreditation Foundation (UAF), a member of the IAF Multilateral Recognition Arrangement.</p>
    </div>
    <div class="card reveal" style="padding:36px">
      <h3 class="h3">Surveillance audits</h3>
      <ul class="check-list">
        <li>1st surveillance: 9 December 2024</li>
        <li>2nd surveillance: 9 December 2025</li>
        <li>Recertification due: 8 January 2027</li>
      </ul>
      <p class="form-note" style="margin-top:16px">Certificate status can be verified at <a href="https://www.isoindia.org" target="_blank" rel="noopener">isoindia.org</a> and <a href="https://www.iafcertsearch.org" target="_blank" rel="noopener">iafcertsearch.org</a>.</p>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="cta cta-teal reveal">
      <h2>Integrated Management System Policy</h2>
      <p>Read our policy on the Sustainability page.</p>
      <a class="btn btn-white" href="sustainability.html#policy">View policy {ARROW}</a>
    </div>
  </div>
</section>''')
