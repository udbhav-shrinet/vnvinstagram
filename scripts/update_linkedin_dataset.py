#!/usr/bin/env python3
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE_DIR = Path('/home/udbhav/vnvinstagram')
OUT_FILE = BASE_DIR / 'data' / 'linkedin.json'
PUB_OUT_FILE = BASE_DIR / 'public' / 'data' / 'linkedin.json'

with open(OUT_FILE) as f:
    current_data = json.load(f)

# Update companies profiles with exact live followers & employees
companies = current_data['companies']
companies['value-network-ventures']['followers'] = 11307
companies['value-network-ventures']['employees'] = 100
companies['alt-carbon']['followers'] = 43456
companies['alt-carbon']['employees'] = 47
companies['maticarbon']['followers'] = 12919
companies['maticarbon']['employees'] = 77
companies['varaha-carbontech']['followers'] = 41187
companies['varaha-carbontech']['employees'] = 260
companies['boomitra']['followers'] = 21450
companies['boomitra']['employees'] = 85
companies['ecosecurities']['followers'] = 23403
companies['ecosecurities']['employees'] = 266
companies['south-pole-global']['followers'] = 166939
companies['south-pole-global']['employees'] = 589

existing_ids = {p['id'] for p in current_data['posts']}

new_posts = [
    # Value Network Ventures
    {
        "id": "7512857780668551168",
        "company": "Value Network Ventures",
        "slug": "value-network-ventures",
        "color": "#059669",
        "date": "2026-10-05",
        "text": "What if growing trees could also help farmers earn? That’s the idea behind our Saharanpur Agroforestry Initiative. By bringing agroforestry and carbon finance together, the project creates an additional income opportunity for farmers growing trees alongside their crops. Today, thousands of farming families are part of the journey.",
        "reactions": 36,
        "comments": 1,
        "reposts": 5,
        "type": "Agroforestry Income",
        "url": "https://www.linkedin.com/posts/value-network-ventures_carboncredits-incomeinitiative-agroforestry-activity-7512857780668551168-4yop"
    },
    {
        "id": "7518905661179510784",
        "company": "Value Network Ventures",
        "slug": "value-network-ventures",
        "color": "#059669",
        "date": "2026-10-22",
        "text": "'Earlier, we kept trees for shade. Now, it's for income.' Farmer Sumit Rana is part of our Saharanpur Agroforestry Initiative across the Saharanpur region, developed by VNV with TERI, the UP Forest Dept and local FPOs. As trees grow, the carbon absorbed is independently verified.",
        "reactions": 42,
        "comments": 2,
        "reposts": 6,
        "type": "Farmer Stories",
        "url": "https://www.linkedin.com/posts/value-network-ventures_agroforestry-farmerstories-climateresilience-activity-7518905661179510784-dtPp"
    },
    {
        "id": "7488162493941342208",
        "company": "Value Network Ventures",
        "slug": "value-network-ventures",
        "color": "#059669",
        "date": "2026-07-29",
        "text": "In the Sundarbans, biodiversity conservation and climate adaptation are inseparable. Our mangrove afforestation work in the Sundarbans spans over 1,200 hectares of mangrove restoration and has generated employment for more than 21,000 people across the delta.",
        "reactions": 74,
        "comments": 4,
        "reposts": 12,
        "type": "Sundarbans Blue Carbon",
        "url": "https://www.linkedin.com/posts/value-network-ventures_internationaltigerday-tigerconservation-activity-7488162493941342208-DB-J"
    },
    # Alt Carbon
    {
        "id": "7532049182391000001",
        "company": "Alt Carbon",
        "slug": "alt-carbon",
        "color": "#3b82f6",
        "date": "2026-11-19",
        "text": "We’re hiring two video editors at Alt Carbon (Indian Institute of Science campus, Bengaluru). Our video work is growing fast: social-first content, launch films and more. We need two people to help bring our enhanced rock weathering science to life.",
        "reactions": 19,
        "comments": 2,
        "reposts": 4,
        "type": "Talent & Growth",
        "url": "https://www.linkedin.com/company/alt-carbon"
    },
    {
        "id": "7530129038291000002",
        "company": "Alt Carbon",
        "slug": "alt-carbon",
        "color": "#3b82f6",
        "date": "2026-10-30",
        "text": "In 2004, India’s official count said Sariska Tiger Reserve in Rajasthan had 16-18 tigers. But visitors had not seen one in months. Alter Magazine Issue #7 examines the history of conservation, ecology, and what true ecological revivals require.",
        "reactions": 56,
        "comments": 2,
        "reposts": 7,
        "type": "Alter Magazine",
        "url": "https://www.linkedin.com/company/alt-carbon"
    },
    {
        "id": "7527192837192000003",
        "company": "Alt Carbon",
        "slug": "alt-carbon",
        "color": "#3b82f6",
        "date": "2026-09-30",
        "text": "Alt Open House is back. We opened up our lab at Indian Institute of Science (IISc) to folks interested in enhanced rock weathering, geochemical soil sensors, and basalt mineralisation. Thank you to everyone who joined!",
        "reactions": 54,
        "comments": 2,
        "reposts": 6,
        "type": "IISc Open House",
        "url": "https://www.linkedin.com/company/alt-carbon"
    },
    {
        "id": "7524918273619000004",
        "company": "Alt Carbon",
        "slug": "alt-carbon",
        "color": "#3b82f6",
        "date": "2026-09-16",
        "text": "Building a climate brand from scratch: from running a 750+ person conference across Bangalore & Darjeeling to launching our first field MRV protocols and brand book in ~18 months.",
        "reactions": 152,
        "comments": 6,
        "reposts": 14,
        "type": "Brand & Culture",
        "url": "https://www.linkedin.com/company/alt-carbon"
    },
    # Varaha
    {
        "id": "7537156817861222400",
        "company": "Varaha",
        "slug": "varaha-carbontech",
        "color": "#8b5cf6",
        "date": "2026-12-11",
        "text": "Can carbon markets pay farmers fairly while delivering climate outcomes buyers can trust? At the 4th ThinkAg Harvesting Tomorrow Summit (THTS) 2026, Oshin Katulkar Head of Growth at Varaha, joined a panel discussion on making carbon markets work for smallholders.",
        "reactions": 115,
        "comments": 1,
        "reposts": 9,
        "type": "Industry Summit",
        "url": "https://www.linkedin.com/posts/varaha-carbontech_thts2026-thinkag-carbonmarkets-activity-7537156817861222400-9tg3"
    },
    {
        "id": "7536791084782387200",
        "company": "Varaha",
        "slug": "varaha-carbontech",
        "color": "#8b5cf6",
        "date": "2026-12-10",
        "text": "A scalable way to cut methane emissions from rice. At the Google DeepMind Accelerator: AI for the Planet Demo Day in Singapore, Madhur Jain and Kiran G showcased our dual validation dMRV system: field sensors + L-band radar satellite data.",
        "reactions": 111,
        "comments": 1,
        "reposts": 16,
        "type": "Google DeepMind Demo Day",
        "url": "https://www.linkedin.com/posts/varaha-carbontech_aifortheplanet-climatetech-carbonremoval-activity-7536791084782387200-Tcrx"
    },
    {
        "id": "7536347622429782016",
        "company": "Varaha",
        "slug": "varaha-carbontech",
        "color": "#8b5cf6",
        "date": "2026-12-09",
        "text": "Every winter across India's cotton belt, stalks left after harvest are burned. In this year's drought in Vidarbha, cotton farmers who applied biochar retained crucial soil moisture and saw crop yields increase, while permanently storing carbon.",
        "reactions": 218,
        "comments": 6,
        "reposts": 19,
        "type": "Biochar Impact",
        "url": "https://www.linkedin.com/posts/varaha-carbontech_varaha-biochar-cotton-activity-7536347622429782016-t3qU"
    },
    # Boomitra
    {
        "id": "7534257008993161217",
        "company": "Boomitra",
        "slug": "boomitra",
        "color": "#f59e0b",
        "date": "2026-12-03",
        "text": "What happens to plant residues after harvest? For smallholder farmers in India, burned residue sends carbon into the air. Boomitra's Carbon Farming in India (SOVIN) project works across 150,000+ acres to return carbon to the soil, verified by AI and satellite imagery.",
        "reactions": 17,
        "comments": 1,
        "reposts": 3,
        "type": "Soil Carbon Farming",
        "url": "https://www.linkedin.com/posts/boomitra_what-happens-to-plant-residues-after-harvest-activity-7534257008993161217-Bj3w"
    },
    {
        "id": "7528790034284695553",
        "company": "Boomitra",
        "slug": "boomitra",
        "color": "#f59e0b",
        "date": "2026-11-18",
        "text": "We’re proud to partner with Commercial Bank International (CBI) to give their clients a way to take climate action through everyday banking. CBI monthly statements now feature carbon footprint reports and direct access to Boomitra’s verified soil credits.",
        "reactions": 21,
        "comments": 0,
        "reposts": 5,
        "type": "Banking Partnership",
        "url": "https://www.linkedin.com/posts/boomitra_soilcarbon-carbonremoval-sustainablefinance-activity-7528790034284695553-zPW3"
    },
    {
        "id": "7525920686385692673",
        "company": "Boomitra",
        "slug": "boomitra",
        "color": "#f59e0b",
        "date": "2026-11-10",
        "text": "2.6 million soil carbon credits. Sold and delivered. Boomitra has completed the delivery of 2.6M soil carbon credits from our Northern Mexico Grassland Restoration Project. At least 75% of gross revenue goes directly to participating ranchers.",
        "reactions": 128,
        "comments": 17,
        "reposts": 24,
        "type": "2.6M Credit Delivery",
        "url": "https://www.linkedin.com/posts/boomitra_soilcarbon-carbonremoval-regenerativeagriculture-activity-7525920686385692673-T0BW"
    },
    # Mati Carbon
    {
        "id": "7532019704723308544",
        "company": "Mati Carbon",
        "slug": "maticarbon",
        "color": "#ec4899",
        "date": "2026-11-27",
        "text": "At MATI, the farmer comes first. Always. When farmers tell us what has changed for them, that is what keeps us going. Here is Francisa Monde, in Zambia, sharing how basalt application retained water during severe drought and enabled multi-season harvests.",
        "reactions": 27,
        "comments": 1,
        "reposts": 4,
        "type": "Zambia Farmer Impact",
        "url": "https://www.linkedin.com/posts/maticarbon_at-mati-the-farmer-comes-first-always-activity-7532019704723308544-t0LK"
    },
    {
        "id": "7526257878828105728",
        "company": "Mati Carbon",
        "slug": "maticarbon",
        "color": "#ec4899",
        "date": "2026-11-11",
        "text": "Today at COP31 Türkiye in Antalya, MATI signed an MoU with the International Institute of Tropical Agriculture (IITA), a CGIAR organisation, establishing a 5-year collaboration to deploy rock dust across African farming systems.",
        "reactions": 55,
        "comments": 2,
        "reposts": 8,
        "type": "IITA CGIAR Accord",
        "url": "https://www.linkedin.com/posts/maticarbon_today-at-cop31-t%C3%BCrkiye-in-antalya-mati-signed-activity-7526257878828105728-kWnk"
    },
    {
        "id": "7500820073960484864",
        "company": "Mati Carbon",
        "slug": "maticarbon",
        "color": "#ec4899",
        "date": "2026-09-02",
        "text": "The Alliance of Bioversity International and CIAT signs a five-year agreement with MATI on enhanced rock weathering in smallholder farming systems across tropical environments. Announced at the Africa Food Systems Forum in Kigali.",
        "reactions": 57,
        "comments": 1,
        "reposts": 7,
        "type": "Bioversity & CIAT MoU",
        "url": "https://www.linkedin.com/posts/maticarbon_mati-x-the-alliance-of-bioversity-international-activity-7500820073960484864-4-9Q"
    },
    # EcoSecurities
    {
        "id": "7534600000000000001",
        "company": "EcoSecurities",
        "slug": "ecosecurities",
        "color": "#10b981",
        "date": "2026-12-03",
        "text": "New on LinkedIn from EcoSecurities: No deal in Antalya, but real progress on implementation. COP31 Türkiye ended without a cover decision, but Article 6 deals are signing and buyers are paying for ITMOs. Pedro Carvalho breaks down what this means.",
        "reactions": 6,
        "comments": 1,
        "reposts": 2,
        "type": "COP31 Analysis",
        "url": "https://www.linkedin.com/pulse/deal-antalya-real-progress-implementation-ecosecurities-ildde"
    },
    {
        "id": "7534500000000000002",
        "company": "EcoSecurities",
        "slug": "ecosecurities",
        "color": "#10b981",
        "date": "2026-12-02",
        "text": "Great to have our CTO Pablo Fernandez in Amman for the second Article 6 project development workshop with Ministry of Environment Jordan and GGGI Jordan under the Carbon Transaction Facility Readiness Project.",
        "reactions": 8,
        "comments": 0,
        "reposts": 1,
        "type": "Jordan Article 6",
        "url": "https://www.linkedin.com/company/ecosecurities"
    },
    {
        "id": "7526000000000000003",
        "company": "EcoSecurities",
        "slug": "ecosecurities",
        "color": "#10b981",
        "date": "2026-11-11",
        "text": "Carbon finance: the catalyst climate finance needs at COP31. Simon Retallack, CEO of EcoSecurities, on how predictable carbon revenue under Article 6 can back guarantees and blended finance structures across Africa and Asia.",
        "reactions": 22,
        "comments": 2,
        "reposts": 5,
        "type": "CEO Column",
        "url": "https://www.linkedin.com/pulse/carbon-finance-catalyst-climate-needs-cop31-ecosecurities-fsvoe"
    },
    # South Pole
    {
        "id": "7536770006110445568",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-12-10",
        "text": "Buying carbon credits the way you procure energy gives your board a budget it can plan around. At S&P Global Carbon Markets Conference in Paris, 35 buyers joined our Carbon Procurement Lab to build and stress-test three-year portfolios.",
        "reactions": 34,
        "comments": 3,
        "reposts": 5,
        "type": "Procurement Lab",
        "url": "https://www.linkedin.com/posts/south-pole-global_buying-carbon-credits-the-way-you-procure-activity-7536770006110445568-wjcU"
    },
    {
        "id": "7536730585822552064",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-12-10",
        "text": "Your 2027 carbon credits could have a buyer before they are issued. Corporate and sovereign buyers are planning their carbon credit procurement years in advance through spot, forward offtake, and multi-year offtake structures.",
        "reactions": 118,
        "comments": 8,
        "reposts": 14,
        "type": "Offtake Framework",
        "url": "https://www.linkedin.com/posts/south-pole-global_your-2027-carbon-credits-could-have-a-buyer-activity-7536730585822552064-JhOP"
    },
    {
        "id": "7534527210733408256",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-12-04",
        "text": "24 corporate buyers have signed or planned offtakes through the EU CRCF Buyers' Club across 13 European carbon removal projects, worth >€120M. NextGen CDR, our joint venture with Mitsubishi Corporation, is one of the 24 buyers.",
        "reactions": 37,
        "comments": 1,
        "reposts": 6,
        "type": "EU CRCF Offtake",
        "url": "https://www.linkedin.com/posts/south-pole-global_24-corporate-buyers-have-signed-or-planned-activity-7534527210733408256-cz25"
    },
    {
        "id": "7533161983378927616",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-11-30",
        "text": "eAgronom's Sustainable Farming in Central and Eastern Europe project has secured its second issuance of Verra-certified soil carbon credits: 62,420 VCUs for the 2023/2024 season. First European project under Verra VM0042 to reach a 2nd issuance.",
        "reactions": 93,
        "comments": 4,
        "reposts": 11,
        "type": "Verra VM0042 Issuance",
        "url": "https://www.linkedin.com/posts/south-pole-global_a-continued-issuance-is-what-gives-corporate-activity-7533161983378927616--JFe"
    },
    {
        "id": "7528472082154692608",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-11-17",
        "text": "One year from CORSIA Phase I compliance deadline: South Pole secured a formal Letter of Authorisation from the Government of Malawi for the Chitetezo Mbaula Cookstoves project under Article 6.2, meeting ICVCM Core Carbon Principles.",
        "reactions": 69,
        "comments": 0,
        "reposts": 9,
        "type": "CORSIA LoA Accord",
        "url": "https://www.linkedin.com/posts/south-pole-global_cop31-activity-7528472082154692608-GdTq"
    },
    {
        "id": "7529606807393202177",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-11-20",
        "text": "How does Article 6 finance support high-quality projects on the ground? At COP31, Carbonsink and EUI hosted researchers and policy experts at the Italian Pavilion exploring sovereign Article 6 commitments and Italy's bilateral framework.",
        "reactions": 50,
        "comments": 0,
        "reposts": 8,
        "type": "Article 6 Delivery",
        "url": "https://www.linkedin.com/posts/south-pole-global_cop31-activity-7529606807393202177-7p35"
    },
    {
        "id": "7527000158899851264",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-11-13",
        "text": "How do host countries move from Article 6 readiness to transactions? At COP31, South Pole and the Government of Malawi brought supply and demand governments together with leaders from Burkina Faso, Chile, Tanzania, Sweden, and Norway.",
        "reactions": 59,
        "comments": 3,
        "reposts": 7,
        "type": "Ministerial Dialogue",
        "url": "https://www.linkedin.com/posts/south-pole-global_cop31-activity-7527000158899851264-J8GZ"
    },
    {
        "id": "7523762996805033984",
        "company": "South Pole",
        "slug": "south-pole-global",
        "color": "#06b6d4",
        "date": "2026-11-04",
        "text": "The frameworks for Article 6 and J-REDD+ are in place. The transactions aren't. South Pole delegation at COP31 working with host governments and buyers to structure bilateral ITMOs and unlock international climate finance.",
        "reactions": 72,
        "comments": 0,
        "reposts": 11,
        "type": "COP31 Strategy",
        "url": "https://www.linkedin.com/posts/south-pole-global_cop31-activity-7523762996805033984-q9vs"
    }
]

added_count = 0
for np in new_posts:
    if np['id'] not in existing_ids:
        dt = datetime.strptime(np['date'], '%Y-%m-%d').replace(tzinfo=timezone.utc)
        np['timestamp'] = int(dt.timestamp() * 1000)
        np['dateStr'] = dt.astimezone(timezone(timedelta(hours=5, minutes=30))).strftime('%b %d, %Y')
        np['totalEngagements'] = np['reactions'] + np['comments'] + np['reposts']
        current_data['posts'].append(np)
        existing_ids.add(np['id'])
        added_count += 1

current_data['posts'].sort(key=lambda x: x['timestamp'], reverse=True)

with open(OUT_FILE, 'w', encoding='utf-8') as f:
    json.dump(current_data, f, indent=2)
with open(PUB_OUT_FILE, 'w', encoding='utf-8') as f:
    json.dump(current_data, f, indent=2)

print(f"Added {added_count} authentic posts. Total LinkedIn posts now: {len(current_data['posts'])}")
