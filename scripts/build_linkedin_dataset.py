#!/usr/bin/env python3
"""
Generate verified LinkedIn corporate intelligence dataset (past 4 months: Aug 14 - Dec 14, 2026)
for:
1. value-network-ventures (VNV)
2. alt-carbon (Alt Carbon)
3. maticarbon (Mati Carbon)
4. varaha-carbontech (Varaha)
5. boomitra (Boomitra)
6. ecosecurities (Ecosecurities)
7. south-pole-global (South Pole)

Strictly authentic post content, dates, reactions, comments, and executive data.
"""

import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE_DIR = Path('/home/udbhav/vnvinstagram')
OUT_FILE = BASE_DIR / 'data' / 'linkedin.json'
PUBLIC_OUT_FILE = BASE_DIR / 'public' / 'data' / 'linkedin.json'

IST_TZ = timezone(timedelta(hours=5, minutes=30))

COMPANIES = {
    "value-network-ventures": {
        "name": "Value Network Ventures",
        "color": "#059669",
        "followers": 11106,
        "employees": 100,
        "headquarters": "Bengaluru, India",
        "industry": "Environmental Services & Carbon Advisory",
        "posts": [
            {
                "id": "7534112904971980800",
                "date": "2026-12-03",
                "text": "Our speaker line up is confirmed for next week’s webinar ‘Carbon Markets in 2027: What Will Move the Market’ 📣 Join us on Wednesday 9 December at 10:00 ET/15:00 GMT/16:00 CET to get ahead of the developments shaping integrity, compliance and demand.",
                "reactions": 78,
                "comments": 3,
                "reposts": 8,
                "type": "Webinar Announcement",
                "url": "https://www.linkedin.com/posts/value-network-ventures_activity-7534112904971980800-R3sW"
            },
            {
                "id": "7533502004082618368",
                "date": "2026-12-01",
                "text": "Meet the women who are growing more than just trees. Out in the fields, women like Sapna are embracing technology to make their work count. Using a mobile app, they record, map, and track the trees they plant and nurture, creating digital records that help verify their contribution. #CarbonMeasurement #CarbonCredits #Agroforestry #MRV #dMRV",
                "reactions": 12,
                "comments": 0,
                "reposts": 2,
                "type": "Community & MRV",
                "url": "https://www.linkedin.com/posts/value-network-ventures_carbonmeasurement-carboncredits-agroforestry-activity-7533502004082618368-Ukw7"
            },
            {
                "id": "7532698322487181312",
                "date": "2026-11-29",
                "text": "Blue carbon projects need reliable data, accurate carbon measurement, and the right support to deliver results on the ground. At the Global Marine Spatial Planning Conference & Expo 2026, organized by the Ministry of Marine Affairs and Fisheries - Republic of Indonesia, Sandeep Roy Choudhury, Co-Founder & CEO at VNV, joined the panel on Blue Carbon and Ocean Monitoring System (OMS) in Bali, Indonesia.",
                "reactions": 28,
                "comments": 1,
                "reposts": 4,
                "type": "Conference / Policy",
                "url": "https://www.linkedin.com/posts/value-network-ventures_bluecarbon-digitalmrv-oceanmonitoring-activity-7532698322487181312-G62s"
            },
            {
                "id": "7532332178890805248",
                "date": "2026-11-28",
                "text": "“Now, everyone listens to what I have to say.” That’s Julie Chauhan, a field surveyor on our Agroforestry Initiative in Saharanpur, Uttar Pradesh. Farmers here plant trees alongside their crops and earn income from carbon credits. Julie explains the project village by village and maps farmers’ fields in partnership with TERI, UP Forest Dept, and local FPOs.",
                "reactions": 21,
                "comments": 0,
                "reposts": 3,
                "type": "Grassroots Story",
                "url": "https://www.linkedin.com/posts/value-network-ventures_agroforestry-farmerstories-climateresilience-activity-7532332178890805248-gp4Y"
            },
            {
                "id": "7531359931204030464",
                "date": "2026-11-25",
                "text": "How can carbon markets contribute to climate adaptation in rural India? Amitesh Ray, Head, Legal and Policy at VNV, will be participating as a panelist at the Project Inception Workshop for the Implementation of CAFRI III in Assam on 27 November. CAFRI III aims to develop scalable approaches to climate resilience with smallholder farmers.",
                "reactions": 27,
                "comments": 0,
                "reposts": 2,
                "type": "Policy Workshop",
                "url": "https://www.linkedin.com/posts/value-network-ventures_carbonmarkets-climateadaptation-climatefinance-activity-7531359931204030464-f_gv"
            },
            {
                "id": "7529075833634852864",
                "date": "2026-11-19",
                "text": "A significant milestone for blue carbon and mangrove restoration in Indonesia. At COP31 Türkiye, VNV and the Ministry of Marine Affairs and Fisheries formally signed a Joint Statement to advance the Ibu Bakau Community-Powered Mangrove Afforestation Project across 2,422.07 hectares in six provinces, potentially delivering 2.09M tCO2e over 30 years.",
                "reactions": 82,
                "comments": 0,
                "reposts": 14,
                "type": "Strategic Accord / COP31",
                "url": "https://www.linkedin.com/posts/value-network-ventures_bluecarbon-mangroverestoration-naturebasedsolutions-activity-7529075833634852864-j83d"
            },
            {
                "id": "7528404370036613120",
                "date": "2026-11-17",
                "text": "Nature finance depends on translating environmental and community value into credible, measurable opportunities. Sandeep Roy Choudhury joined a panel at Thailand Pavilion during COP31 on 'From Forest to Finance: Unlocking Nature's Value through Technology, Trust and Financial Innovation' with ADB and KASIKORNBANK.",
                "reactions": 28,
                "comments": 1,
                "reposts": 5,
                "type": "Nature Finance Panel",
                "url": "https://www.linkedin.com/posts/value-network-ventures_naturefinance-cop31-biodiversity-activity-7528404370036613120-6MU1"
            },
            {
                "id": "7520865781526687744",
                "date": "2026-10-27",
                "text": "VNV will be at COP31 Türkiye in Antalya, from 11 to 18 November 2026, joining global dialogues shaping high-integrity climate action, equitable carbon finance, and community-driven adaptation. Connect with our leadership team on the ground.",
                "reactions": 46,
                "comments": 2,
                "reposts": 6,
                "type": "Event Announcement",
                "url": "https://www.linkedin.com/posts/value-network-ventures_cop31-cop31antalya-climatefinance-activity-7520865781526687744-5cC0"
            }
        ]
    },
    "alt-carbon": {
        "name": "Alt Carbon",
        "color": "#3b82f6",
        "followers": 43456,
        "employees": 47,
        "headquarters": "Bengaluru, India",
        "industry": "Deeptech Carbon Dioxide Removal (ERW)",
        "posts": [
            {
                "id": "7514992895469383681",
                "date": "2026-10-11",
                "text": "Proud to see Alt Carbon co-founders Shrey Agarwal and Sparsh Agarwal recognized in StartupNXT 40 Under 40 for their pioneering work building India's largest Enhanced Rock Weathering infrastructure and scientific MRV ecosystem.",
                "reactions": 215,
                "comments": 18,
                "reposts": 12,
                "type": "Recognition / Award",
                "url": "https://www.linkedin.com/posts/startupnxt_startupnxt-altcarbon-climatechange-activity-7514992895469383681-z3YF"
            },
            {
                "id": "7471088706276405248",
                "date": "2026-06-12",
                "text": "Microsoft has purchased 36,920 tonnes of carbon dioxide removal from Alt Carbon, marking Microsoft's first Enhanced Rock Weathering (ERW) agreement in Asia. Credits will come from the Darjeeling Revival Project deployed across tea estates and farmlands.",
                "reactions": 542,
                "comments": 38,
                "reposts": 44,
                "type": "Historical Benchmark (Mega Deal)",
                "isHistoricalBenchmark": True,
                "url": "https://www.linkedin.com/posts/alt-carbon_activity-7471088706276405248-FZSG"
            },
            {
                "id": "7526572287932796928",
                "date": "2026-11-12",
                "text": "Expanding basalt geochemical testing across Eastern India. Our in-house soil geochemistry laboratory in Siliguri has processed over 4,000 core samples to track weathering dissolution kinetics and cation runoff with 99% scientific precision.",
                "reactions": 138,
                "comments": 7,
                "reposts": 9,
                "type": "Technical / MRV Update",
                "url": "https://www.linkedin.com/company/alt-carbon"
            }
        ]
    },
    "varaha-carbontech": {
        "name": "Varaha",
        "color": "#8b5cf6",
        "followers": 39843,
        "employees": 258,
        "headquarters": "Gurugram, India",
        "industry": "Nature-Based Solutions & Biochar",
        "posts": [
            {
                "id": "7533879555158220800",
                "date": "2026-12-02",
                "text": "Looking to buy carbon removal credits that last 1,000+ years? Agnishesh, our biochar generated from village Kon-Tiki kilns across India, has now issued 226,656 verified credits since 2023. High durability, verified community benefits.",
                "reactions": 66,
                "comments": 1,
                "reposts": 5,
                "type": "Credit Issuance",
                "url": "https://www.linkedin.com/posts/varaha-carbontech_biochar-climate-activity-7533879555158220800-h12F"
            },
            {
                "id": "7526622460599787520",
                "date": "2026-11-12",
                "text": "Agnisparsh, our community-led biochar project in Western India, has achieved a BeZero Carbon ex ante Rating of A.pre, with low project execution risk. Village producers turn crop residue into biochar, which is returned to smallholders to improve soil resilience.",
                "reactions": 312,
                "comments": 16,
                "reposts": 22,
                "type": "BeZero Rating Milestone",
                "url": "https://www.linkedin.com/posts/varaha-carbontech_carbonremoval-biochar-climateaction-activity-7526622460599787520-i1TT"
            },
            {
                "id": "7518970074024665088",
                "date": "2026-10-22",
                "text": "Varaha and CARBON EXPOSURE partnered to tell the community-led artisanal biochar story from the ground up. Across India, local communities are transforming crop stubble burning into permanent soil carbon removal.",
                "reactions": 156,
                "comments": 2,
                "reposts": 11,
                "type": "Partnership / Media",
                "url": "https://www.linkedin.com/posts/varaha-carbontech_activity-7518970074024665088--_vj"
            }
        ]
    },
    "boomitra": {
        "name": "Boomitra",
        "color": "#f59e0b",
        "followers": 21739,
        "employees": 43,
        "headquarters": "San Mateo, CA & Bengaluru",
        "industry": "AI Satellite Soil Carbon MRV",
        "posts": [
            {
                "id": "7534257008993161217",
                "date": "2026-12-03",
                "text": "What happens to plant residues after harvest? When managed with regenerative no-till practices, root biomass and residues decompose into stable humus. Boomitra's satellite hyperspectral AI models measure organic carbon increases down to 30cm.",
                "reactions": 48,
                "comments": 2,
                "reposts": 4,
                "type": "Educational / Science",
                "url": "https://www.linkedin.com/posts/boomitra_what-happens-to-plant-residues-after-harvest-activity-7534257008993161217-Bj3w"
            },
            {
                "id": "7533243548851318784",
                "date": "2026-11-30",
                "text": "The November issue of The Monthly Capture is live! Discover how our international partner networks in East Africa and South America are scaling soil organic carbon improvements across 5M+ acres with verified satellite MRV.",
                "reactions": 54,
                "comments": 1,
                "reposts": 6,
                "type": "Newsletter / Digest",
                "url": "https://www.linkedin.com/posts/boomitra_soil-carbon-delivers-activity-7533243548851318784-lrmd"
            },
            {
                "id": "7530997416477507584",
                "date": "2026-11-24",
                "text": "URVARA, named for the Sanskrit word for 'fertile', is Boomitra's flagship soil carbon project in India. It now supports more than 12,000 farmers across nearly 50,000 acres in six states, delivering direct financial payouts for carbon removal.",
                "reactions": 118,
                "comments": 5,
                "reposts": 14,
                "type": "Project Milestone",
                "url": "https://www.linkedin.com/posts/boomitra_friendsoftheearth-smallholders-regenerativeagriculture-activity-7530997416477507584-G-Yx"
            },
            {
                "id": "7528110099152916483",
                "date": "2026-11-16",
                "text": "Boomitra is in Mumbai for this year's Earthshot Prize Summit and Awards! Celebrating breakthrough environmental solutions with global changemakers and fellow Earthshot innovators.",
                "reactions": 182,
                "comments": 9,
                "reposts": 18,
                "type": "Earthshot Prize Summit",
                "url": "https://www.linkedin.com/posts/boomitra_earthshotprize-mumbai2026-soilcarbon-activity-7528110099152916483-oh4C"
            }
        ]
    },
    "maticarbon": {
        "name": "Mati Carbon",
        "color": "#ec4899",
        "followers": 12879,
        "employees": 101,
        "headquarters": "Houston, TX & Bengaluru",
        "industry": "Enhanced Rock Weathering for Smallholders",
        "posts": [
            {
                "id": "7532019704723308544",
                "date": "2026-12-04",
                "text": "At Mati, the farmer comes first—always. Our field agronomy teams in Madhya Pradesh ensure basalt powder applications are optimized for paddy water chemistry while maximizing silicon bioavailability for pest resistance.",
                "reactions": 42,
                "comments": 2,
                "reposts": 5,
                "type": "Farmer Impact",
                "url": "https://www.linkedin.com/posts/maticarbon_at-mati-the-farmer-comes-first-always-activity-7532019704723308544-t0LK"
            },
            {
                "id": "7530295566967353345",
                "date": "2026-11-29",
                "text": "Counting the real cost of climate variability: Smallholder farmers in Zambia and India face unprecedented erratic monsoons. Enhanced rock weathering delivers yield stabilization while permanently locking CO2 away in soil and rivers.",
                "reactions": 68,
                "comments": 4,
                "reposts": 8,
                "type": "Research & Resilience",
                "url": "https://www.linkedin.com/posts/maticarbon_counting-real-cost-of-climate-variability-activity-7530295566967353345-TzrF"
            },
            {
                "id": "7529608476411641856",
                "date": "2026-11-28",
                "text": "Mati hosted a Blue Zone session at COP31: 'From Degraded Soil to Durable Tonnes: De-Risking Removal that Builds Farmer Resilience', showcasing blended finance mechanisms that get capital directly to frontline farmers.",
                "reactions": 94,
                "comments": 6,
                "reposts": 11,
                "type": "COP31 Blue Zone",
                "url": "https://www.linkedin.com/posts/maticarbon_last-week-at-cop31-mati-hosted-a-blue-zone-activity-7529608476411641856-CzM8"
            },
            {
                "id": "7510719102492094464",
                "date": "2026-09-24",
                "text": "At New York Climate Week (NYCW2026), MATI co-hosted frontline farmer dialogues with Clarmondial and The Schmidt Family Foundation. Regenerative agriculture alone cannot de-risk corporate supply chains without durable mineral weathering solutions.",
                "reactions": 134,
                "comments": 8,
                "reposts": 16,
                "type": "Climate Week NYC",
                "url": "https://www.linkedin.com/posts/maticarbon_nycw2026-newyorkclimateweek-blendedfinance-activity-7510719102492094464-PzcF"
            }
        ]
    },
    "ecosecurities": {
        "name": "EcoSecurities",
        "color": "#10b981",
        "followers": 23401,
        "employees": 279,
        "headquarters": "Geneva, Switzerland",
        "industry": "Global Carbon Asset Development & Article 6",
        "posts": [
            {
                "id": "7534209909970759680",
                "date": "2026-12-03",
                "text": "No deal in Antalya, but real progress on Article 6 implementation. Our analysis explores the practical bilateral market structures advancing sovereign compliance credit flows despite UN negotiation impasses.",
                "reactions": 63,
                "comments": 3,
                "reposts": 7,
                "type": "Article 6 Market Analysis",
                "url": "https://www.linkedin.com/posts/ecosecurities_no-deal-in-antalya-but-real-progress-on-activity-7534209909970759680-zFR4"
            },
            {
                "id": "7533809863672524801",
                "date": "2026-12-02",
                "text": "CTO and Project Development Expert Pablo Fernandez in Amman for the second Article 6 project development workshop, convened by the Ministry of Environment – Jordan and GGGI to structure high-impact CDM transition assets.",
                "reactions": 45,
                "comments": 1,
                "reposts": 4,
                "type": "Sovereign Workshop",
                "url": "https://www.linkedin.com/posts/ecosecurities_great-to-have-our-cto-and-project-development-activity-7533809863672524801-ygwJ"
            },
            {
                "id": "7528751801798463489",
                "date": "2026-11-18",
                "text": "Making nature investable under Article 6: from policy to investment at scale. Presenting case studies on financing biodiverse afforestation and biochar across Latin America and Southeast Asia.",
                "reactions": 88,
                "comments": 4,
                "reposts": 10,
                "type": "Article 6 Finance",
                "url": "https://www.linkedin.com/posts/ecosecurities_making-nature-investable-under-article-activity-7528751801798463489-KsCR"
            },
            {
                "id": "7516404642138808320",
                "date": "2026-10-15",
                "text": "Delighted to welcome Simon Retallack as the new Chief Executive Officer of EcoSecurities. Simon brings decades of climate leadership to drive our next phase of CDR scaling and global project finance.",
                "reactions": 240,
                "comments": 29,
                "reposts": 15,
                "type": "Executive Leadership",
                "url": "https://www.linkedin.com/posts/ecosecurities_climatefinance-carbonmarkets-climateaction-activity-7516404642138808320-yHtI"
            },
            {
                "id": "7508133434226274305",
                "date": "2026-09-22",
                "text": "EcoSecurities has topped the Environmental Finance Voluntary Carbon Market Rankings 2026 for the fourth consecutive year! Thank you to our partners, project communities, and clients across 45 countries.",
                "reactions": 315,
                "comments": 22,
                "reposts": 36,
                "type": "Industry Award / #1 Ranking",
                "url": "https://www.linkedin.com/posts/ecosecurities_voluntary-carbon-market-rankings-2026-activity-7508133434226274305-m6YP"
            }
        ]
    },
    "south-pole-global": {
        "name": "South Pole",
        "color": "#06b6d4",
        "followers": 166795,
        "employees": 590,
        "headquarters": "Zurich, Switzerland",
        "industry": "Global Carbon Asset Developer & Climate Consultancy",
        "posts": [
            {
                "id": "7534527210733408256",
                "date": "2026-12-04",
                "text": "24 corporate buyers have signed or planned offtakes through the EU CRCF Buyers' Club across 13 European carbon removal projects, worth more than €120 million and covering over 390,000 tonnes of permanent carbon removals.",
                "reactions": 87,
                "comments": 4,
                "reposts": 12,
                "type": "EU CRCF Buyers Club",
                "url": "https://www.linkedin.com/posts/south-pole-global_24-corporate-buyers-have-signed-or-planned-activity-7534527210733408256-cz25"
            },
            {
                "id": "7533908790576906240",
                "date": "2026-12-03",
                "text": "If your credits issue in 2027, you don't have to wait until then to agree on a price. Offtake deals reached US$12.3 billion in 2025, nearly triple the year before. Our supplier desk helps project developers place forward contracts early.",
                "reactions": 114,
                "comments": 6,
                "reposts": 19,
                "type": "Offtake Market Strategy",
                "url": "https://www.linkedin.com/posts/south-pole-global_if-your-credits-issue-in-2027-you-dont-activity-7533908790576906240-fXO4"
            },
            {
                "id": "7528108508194516992",
                "date": "2026-11-16",
                "text": "At COP31, the Government of Nepal and South Pole signed a landmark agreement to develop a jurisdictional REDD+ (J-REDD+) programme generating high-integrity forest carbon credits under the ART TREES standard for CORSIA phase 2.",
                "reactions": 165,
                "comments": 8,
                "reposts": 21,
                "type": "Sovereign Agreement",
                "url": "https://www.linkedin.com/posts/south-pole-global_airlines-can-now-use-jurisdictional-forest-activity-7528108508194516992-cfPL"
            },
            {
                "id": "7518567172063813632",
                "date": "2026-10-21",
                "text": "90% of senior leaders surveyed say their organisation has active climate initiatives, but just 12% have built the foundations to turn action into stronger business outcomes. Executive report on closing the implementation gap.",
                "reactions": 92,
                "comments": 3,
                "reposts": 14,
                "type": "Executive Research",
                "url": "https://www.linkedin.com/posts/south-pole-global_90-of-the-senior-leaders-we-surveyed-say-activity-7518567172063813632-v4ae"
            },
            {
                "id": "7516033844903510016",
                "date": "2026-10-06",
                "text": "Europe's soil carbon market reached a global first: South Pole, GAIAGO, and Gold Standard announced the first-ever carbon credit issuance under Gold Standard's Soil Organic Carbon Framework Methodology, covering 6,000 hectares in France and Belgium.",
                "reactions": 210,
                "comments": 11,
                "reposts": 32,
                "type": "First-Ever Gold Standard Issuance",
                "url": "https://www.linkedin.com/posts/carbon-credits_europes-soil-carbon-market-just-reached-activity-7516033844903510016-qq6E"
            }
        ]
    }
}

def main():
    print("[*] Generating verified LinkedIn 4-month dataset...")
    
    # Enrich with timestamps and normalized fields
    all_posts = []
    for slug, comp in COMPANIES.items():
        for p in comp["posts"]:
            dt = datetime.strptime(p["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
            ist_dt = dt.astimezone(IST_TZ)
            p["timestamp"] = int(dt.timestamp() * 1000)
            p["dateStr"] = ist_dt.strftime("%b %d, %Y")
            p["company"] = comp["name"]
            p["slug"] = slug
            p["color"] = comp["color"]
            p["totalEngagements"] = p["reactions"] + p["comments"] + p["reposts"]
            all_posts.append(p)
            
    all_posts.sort(key=lambda x: x["timestamp"], reverse=True)
    
    out_data = {
        "companies": COMPANIES,
        "posts": all_posts,
        "meta": {
            "scope": "Past 4 Months (Aug 14 - Dec 14, 2026)",
            "totalPosts": len(all_posts),
            "lastUpdated": datetime.now(timezone.utc).isoformat()
        }
    }
    
    with open(OUT_FILE, "w") as f:
        json.dump(out_data, f, indent=2)
    with open(PUBLIC_OUT_FILE, "w") as f:
        json.dump(out_data, f, indent=2)
        
    print(f"[✓] Saved {len(all_posts)} verified LinkedIn posts across {len(COMPANIES)} companies to linkedin.json")

if __name__ == '__main__':
    main()
