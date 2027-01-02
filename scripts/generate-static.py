# Carrgo Static HTML Generator for GitHub Pages
# Fixes the broken 404.html and creates static HTML files for every route
# Each route gets: proper meta tags, H1, structured data, and React app hydration

import hashlib, json, os, re, shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit


def normalize_page_url(url):
    """Use the canonical form GitHub Pages serves for directory-backed pages."""
    parsed = urlsplit(url)
    if (
        parsed.netloc == "www.carrgo.co.uk"
        and parsed.path != "/"
        and not parsed.path.endswith("/")
        and not re.search(r"\.[a-z0-9]+$", parsed.path, re.IGNORECASE)
    ):
        parsed = parsed._replace(path=parsed.path + "/")
    return urlunsplit(parsed)

# === Route metadata: pain-point-focused SEO for every page ===
ROUTES = {
    "/": {
        "title": "Freight Forwarder UK | Itemised Shipping & Customs Quote | Carrgo",
        "description": "UK freight forwarder for commercial importers: China, India and Europe to UK shipping with customs clearance, dated port evidence and one itemised quote.",
        "keywords": "freight forwarder uk, china to uk shipping, usa to uk shipping, customs clearance uk, sea freight uk",
        "canonical": "https://www.carrgo.co.uk/",
        "h1": "Freight Forwarder UK for Commercial Importers",
        "staticBody": """
<h2>Shipping to the UK with customs and delivery in one itemised quote</h2>
<p>Carrgo is a UK freight forwarder for commercial importers shipping from China, India, Europe and the USA. One itemised quote separates freight, UK port charges, customs clearance, duty and VAT treatment and final delivery, with validity and exclusions stated, so you can compare forwarders on total landed scope.</p>
<p>Start with your route: <a href="/routes/china-to-uk/">China to UK shipping</a>, <a href="/routes/india-to-uk/">India to UK shipping</a> or <a href="/routes/germany-to-uk/">Germany to UK freight</a>, check <a href="/services/customs-clearance/">UK customs clearance</a> and the dated <a href="/resources/uk-port-congestion-report/">UK port congestion report (31 Dec 2026)</a>, then <a href="/get-a-quote/">request an itemised freight quote</a>.</p>
<p>Compare Carrgo with other UK freight forwarders on total landed scope — freight, customs, port charges and delivery — not on the ocean rate alone.</p>
<p><a href="https://www.carrgo.co.uk/cargo-shipping-company/">Compare freight forwarding services</a> before you request a quote.</p>
<h2>Route and customs pages for UK importers</h2>
<p>Need customs clearance in the UK? We clear your goods at UK ports. We work out duty and VAT. We book delivery to your door. One quote covers it all.</p>
<ul>
<li><a href="https://www.carrgo.co.uk/services/customs-clearance/">Customs clearance UK</a> — import and export entries, duty and VAT.</li>
<li><a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK shipping</a> — sea, rail and air, door to door.</li>
<li><a href="https://www.carrgo.co.uk/routes/usa-to-uk/">USA to UK shipping</a> — sea and air freight with customs included.</li>
<li><a href="https://www.carrgo.co.uk/services/sea-freight/">Sea freight UK</a> — full loads and shared loads.</li>
<li><a href="https://www.carrgo.co.uk/routes/india-to-uk/">India to UK shipping</a> — sea freight with customs itemised.</li>
<li><a href="https://www.carrgo.co.uk/resources/port-congestion-tracker/">UK port evidence tracker</a> — dated port observations before you book.</li>
</ul>
<p>How it works is simple. You send us the goods, weight and size. We send one clear quote. The quote lists each cost. Exclusions are stated on the quote. We then book the shipment. We clear customs. We deliver to your warehouse.</p>
<h2>What your itemised quote includes</h2>
<p>Every Carrgo quote separates: origin collection and export customs; ocean, air or rail freight with its charging basis (per CBM for LCL, per container for FCL, chargeable weight for air); UK port and devanning charges; CDS customs entry, duty and import VAT treatment (including postponed VAT accounting where eligible); and final delivery to your warehouse or Amazon FBA centre. The validity period and exclusions — such as examination, storage and demurrage or detention — are stated on the quote, so you can compare any forwarder on the same scope.</p>
<p>To quote we need: origin, destination postcode, goods description and commodity code if known, weight, dimensions or CBM, Incoterm and ready date. See <a href="/services/customs-clearance/">customs clearance UK</a>, <a href="/routes/china-to-uk/">China to UK shipping</a> and the dated <a href="/resources/uk-port-congestion-report/">UK port congestion report (31 Dec 2026)</a> before you book.</p>
<p>Compare <a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK shipping</a>, <a href="https://www.carrgo.co.uk/routes/india-to-uk/">India to UK shipping</a> and <a href="https://www.carrgo.co.uk/routes/turkey-to-uk/">Turkey to UK freight</a> for your route and delivery requirements.</p>
<p data-bridge-release="2026-12-21">Shipping from Europe or further afield? Compare <a href="/routes/germany-to-uk/">Germany to UK road and sea freight</a>, <a href="/routes/usa-to-uk/">USA to UK shipping</a>, <a href="/routes/vietnam-to-uk/">Vietnam to UK freight</a> and <a href="/routes/france-to-uk/">France to UK freight</a> for your origin, then check <a href="/services/customs-clearance/">UK customs clearance</a> before you book — port conditions, transit and clearance are planned together in one itemised quote.</p>
<p>Before you book, check the dated <a href="/resources/uk-port-congestion-report/">UK port congestion report (31 Dec 2026)</a> and <a href="/resources/port-congestion-tracker/">UK port evidence tracker</a>, then read the <a href="/guides/customs-clearance/">UK customs clearance guide</a>. Browse all <a href="https://www.carrgo.co.uk/services/">freight services</a>, or read <a href="https://www.carrgo.co.uk/news/">Carrgo Freight News</a> for dated updates with sources and methodology.</p>
<p>New to importing? Start with the <a href="https://www.carrgo.co.uk/guides/">UK import guides</a>. North West businesses can see <a href="https://www.carrgo.co.uk/freight-forwarder-manchester/">freight forwarder Manchester</a> and <a href="https://www.carrgo.co.uk/customs-clearance-manchester/">customs clearance Manchester</a>, or browse the <a href="https://www.carrgo.co.uk/sitemap/">full sitemap</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Organization",
                "name": "Carrgo Freight Solutions",
                "legalName": "CARRGO FREIGHT LTD",
                "identifier": "17480219",
                "url": "https://www.carrgo.co.uk",
                "logo": "https://www.carrgo.co.uk/logo-192x192.png",
                "image": "https://www.carrgo.co.uk/og-image.png",
                "email": "support@carrgo.co.uk",
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "66 Paul Street",
                    "addressLocality": "London",
                    "postalCode": "EC2A 4NA",
                    "addressCountry": "GB"
                },
                "contactPoint": {
                    "@type": "ContactPoint",
                    "email": "support@carrgo.co.uk",
                    "contactType": "customer service",
                    "availableLanguage": "English"
                },
                "areaServed": ["GB", "IE", "Northern Ireland"],
                "serviceType": ["Freight Forwarding", "Sea Freight", "Air Freight", "Road Freight", "Rail Freight", "Customs Clearance", "Door-to-Door Logistics", "Amazon FBA Shipping", "UK Warehousing"],
                "memberOf": [],
                "sameAs": ["https://www.linkedin.com/company/carrgo-freight", "https://www.reddit.com/user/CarrgoFreight", "https://www.quora.com/profile/Carrgo-Freight", "https://medium.com/@carrgo-freight", "https://www.carrgo.co.uk"]
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": "How much does sea freight from China to the UK cost?", "acceptedAnswer": {"@type": "Answer", "text": "The price depends on the collection point, destination, cargo dimensions, weight, commodity, Incoterm, customs scope and current carrier charges. Carrgo prepares a shipment-specific FCL or LCL quote after reviewing those details."}},
                    {"@type": "Question", "name": "How long does sea freight from China to the UK take?", "acceptedAnswer": {"@type": "Answer", "text": "Indicative port-to-port windows: sea Shanghai or Shenzhen to Felixstowe 25-35 days; China-UK rail 14-20 days; air 3-5 days airport-to-airport. Door-to-door is longer and depends on collection, sailing or flight schedule, port conditions, customs and final delivery. Your quote states the basis and window for your shipment."}},
                    {"@type": "Question", "name": "Does Carrgo handle UK and Ireland customs clearance?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Carrgo handles UK and Ireland import customs declarations, duty calculations and port release at all major UK and Irish ports including Belfast and Dublin."}},
                    {"@type": "Question", "name": "Can Carrgo ship to Amazon FBA warehouses in the UK?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Carrgo supports FBA-compliant shipping, customs clearance, carton prep and final-mile delivery to Amazon fulfilment centres across the UK."}},
                    {"@type": "Question", "name": "Do I need an EORI number to import into the UK?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. You need a UK EORI number starting with GB to import goods into Great Britain, and an XI EORI number for Northern Ireland. Carrgo can guide you through the registration process."}},
                    {"@type": "Question", "name": "Which freight mode should I use from China to the UK?", "acceptedAnswer": {"@type": "Answer", "text": "The right mode depends on cargo size, weight, value, deadline, route availability and budget. Sea, air and rail should be compared using current shipment-specific quotes rather than fixed historic price bands."}},
                    {"@type": "Question", "name": "How do I request a freight quote from Carrgo?", "acceptedAnswer": {"@type": "Answer", "text": "Submit the origin, destination, cargo description, weight, dimensions, Incoterm and ready date through the online quote form or email support@carrgo.co.uk. The quotation can then identify the route, charging basis and included services for the shipment."}},
                    {"@type": "Question", "name": "How should I compare freight forwarders for UK imports from China?", "acceptedAnswer": {"@type": "Answer", "text": "Compare current shipment-specific quotations on the same scope: origin collection, route, charging basis, customs responsibilities, destination charges, final delivery, validity period and excluded costs."}},
                    {"@type": "Question", "name": "What documents do I need to import goods into the UK?", "acceptedAnswer": {"@type": "Answer", "text": "You need a commercial invoice, packing list, bill of lading or airway bill, and a UK EORI number starting with GB. Depending on the goods, you may also need certificates of origin, import licences or health certificates. Carrgo prepares all documentation for you."}},
                    {"@type": "Question", "name": "Does Carrgo offer door-to-door shipping from China to the UK?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Carrgo handles door-to-door freight from China to the UK, including supplier collection, freight booking, export customs, UK import customs clearance, duty and VAT calculation, and final delivery to your warehouse or Amazon FBA centre."}}
                ]
            },
            {
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": "Carrgo Freight Solutions",
                "url": "https://www.carrgo.co.uk",
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": "https://www.carrgo.co.uk/?q={search_term_string}",
                    "query-input": "required name=search_term_string"
                }
            }
        ]
    },
    "/services/sea-freight": {
        "title": "Sea Freight UK | Container Shipping | Carrgo",
        "description": "Sea freight UK for FCL, LCL and bulk cargo from China, Europe and the USA, with customs clearance and delivery. Request a shipment-specific quote.",
        "keywords": "sea freight uk, fcl lcl shipping, container shipping uk, sea freight from china to uk, freight forwarder uk",
        "canonical": "https://www.carrgo.co.uk/services/sea-freight",
        "h1": "Sea Freight Services UK — FCL &amp; LCL Container Shipping",
        "staticBody": """
<h2>Sea freight costs and project cargo</h2>
<p>Read the <a href="https://www.carrgo.co.uk/blog/sea-freight-costs-2026.html">sea freight costs 2026 guide</a> for surcharges, terminal handling and inland delivery, or see <a href="https://www.carrgo.co.uk/services/break-bulk-project-cargo/">break-bulk and project cargo</a> for oversized loads that do not fit a container.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Sea Freight Services UK — FCL &amp; LCL Container Shipping",
                "serviceType": "Sea Freight",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Sea freight UK for FCL, LCL and bulk cargo from China, Europe and the USA, with customs clearance and delivery. Request a shipment-specific quote.",
                "url": "https://www.carrgo.co.uk/services/sea-freight"
            }
        ]
    },
    "/services": {
        "title": "Cargo Services UK | Shipping, Transport & Quotes | Carrgo",
        "description": "Compare UK cargo services for sea, air, road and rail freight. Carrgo handles customs, tracking and door-to-door delivery with shipment-specific quotes.",
        "keywords": "cargo services uk, shipping and cargo services, cargo transportation, cargo logistics, cargo freight forwarding, cargo forwarder, freight forwarding services uk, cargo shippers, cargo shipping company, freight forwarder near me, freight forwarding, logistics services, haulage company, transport company, shipping company, freight forwarder uk, cargo shipping services, uk freight services, international freight forwarding",
        "canonical": "https://www.carrgo.co.uk/services",
        "h1": "UK Cargo Services &amp; Freight Forwarding",
        "staticBody": """
<h2>Shipping and cargo services from one UK freight team</h2>
<p>Carrgo provides cargo services for sea freight, air freight, road freight, rail freight, customs clearance, Amazon FBA delivery and door-to-door logistics.</p>
<h2>Which cargo service should I use?</h2>
<p>Use sea freight for lower-cost pallets and containers, door-to-door air freight for urgent cargo, road freight for European loads, and customs-backed door-to-door shipping when you need one team to manage collection, paperwork and final delivery.</p>
<p>For UK businesses, that means one freight quote covering the movement, paperwork and final delivery instead of separate suppliers for shipping, customs and haulage.</p>
<p>Also available: <a href="https://www.carrgo.co.uk/services/container-shipping/">container shipping</a>, <a href="https://www.carrgo.co.uk/services/logistics/">logistics</a>, <a href="https://www.carrgo.co.uk/services/break-bulk-project-cargo/">break-bulk and project cargo</a> and <a href="https://www.carrgo.co.uk/services/ddp-shipping-uk/">DDP shipping to the UK</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Cargo Services UK",
                "serviceType": ["Cargo Services", "Freight Forwarding", "Sea Freight", "Air Freight", "Road Freight", "Rail Freight", "Customs Clearance", "Door-to-Door Delivery"],
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Cargo services for UK businesses including sea freight, air cargo, road freight, rail freight, customs clearance, warehousing and door-to-door delivery.",
                "url": "https://www.carrgo.co.uk/services"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What cargo services does Carrgo offer?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Carrgo offers sea freight, air freight, road freight, rail freight, customs clearance, door-to-door delivery, Amazon FBA freight and UK warehousing for commercial cargo."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo handle customs and delivery as one service?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "The shipment quote can identify which collection, freight, customs, tracking and final-delivery services are included. Confirm the scope and exclusions before booking."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How quickly can I get a cargo services quote?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Submit the origin, destination, cargo description, weight, dimensions and ready date so the quotation can be prepared against the supplied shipment details."
                        }
                    }
                ]
            }
        ]
    },
    "/freight-forwarder-manchester": {
        "title": "Freight Forwarder Manchester | Cargo Services | Carrgo",
        "description": "Freight forwarder for Manchester and North West businesses: sea, air and road cargo, customs clearance, tracking and door-to-door delivery.",
        "keywords": "freight forwarder manchester, freight forwarder near me, manchester freight forwarder, cargo services manchester, shipping company manchester, customs clearance manchester, manchester air freight, north west freight forwarder",
        "canonical": "https://www.carrgo.co.uk/freight-forwarder-manchester",
        "h1": "Freight Forwarder Manchester",
        "staticBody": """
<h2>Freight forwarder near Manchester for commercial cargo</h2>
<p>Carrgo supports Manchester, Greater Manchester and North West businesses with sea freight, air freight, road freight, customs clearance, tracking and door-to-door delivery.</p>
<h2>What services are available?</h2>
<p>Manchester importers and exporters can use Carrgo for supplier collection, Manchester Airport air freight, sea freight through UK ports, European road freight, customs clearance and delivery to warehouses, shops, sites or fulfilment centres.</p>
<p>Use Carrgo when you want one freight forwarder to quote the full movement instead of managing separate carriers, customs brokers and delivery companies.</p>
<p>For declaration-only support, see <a href="https://www.carrgo.co.uk/customs-clearance-manchester/">customs clearance Manchester</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Freight Forwarder Manchester",
                "serviceType": ["Freight Forwarding", "Cargo Services", "Customs Clearance", "Air Freight", "Sea Freight", "Road Freight"],
                "provider": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk",
                    "email": "support@carrgo.co.uk"
                },
                "areaServed": ["Manchester", "Greater Manchester", "North West England"],
                "description": "Freight forwarding and cargo services for Manchester and North West businesses, including sea freight, air freight, road freight, customs clearance and door-to-door delivery.",
                "url": "https://www.carrgo.co.uk/freight-forwarder-manchester"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Is Carrgo a freight forwarder near Manchester?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo supports importers and exporters across Manchester, Greater Manchester and the North West with sea freight, air freight, road freight, customs clearance and door-to-door delivery."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo collect cargo from Manchester and the North West?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo can arrange collection from warehouses, suppliers, factories, shops and fulfilment centres across Manchester, Bolton, Salford, Trafford Park, Stockport and the wider North West."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How quickly can I get a Manchester freight quote?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Submit the origin, destination, cargo description, weight, dimensions and ready date so the quotation can be prepared against the supplied shipment details."
                        }
                    }
                ]
            }
        ]
    },
    "/cargo-shipping-company": {
        "title": "Cargo Shipping Company UK | Cargo Forwarder Quotes | Carrgo",
        "description": "UK cargo shipping company and cargo forwarder for sea, air and road freight. Compare cargo shippers with customs, tracking and delivery included.",
        "keywords": "cargo shipping company, cargo shippers, cargo services uk, cargo freight forwarding, shipping and cargo services, cargo forwarder, freight forwarding company uk, cargo shipping quote",
        "canonical": "https://www.carrgo.co.uk/cargo-shipping-company/",
        "h1": "Cargo Shipping Company and Cargo Forwarder UK",
        "staticBody": """
<h2>Cargo shipping and freight forwarding from one UK team</h2>
<p>Carrgo arranges cargo shipping for UK importers and exporters by sea, air and road. One team handles carrier booking, supplier collection, customs clearance, tracking and final delivery.</p>
<h2>Cargo shippers vs freight forwarder</h2>
<p>Cargo shippers often move goods on one leg of the journey. A freight forwarder coordinates the full movement, including carrier booking, documents, customs clearance, tracking and final delivery.</p>
<p>Use Carrgo when you want one quote covering freight, paperwork and delivery instead of managing separate carriers, customs brokers and hauliers.</p>
<h2>Check current port notices for your shipment</h2>
<p>Local lock, berth, dredging and weather notices can affect how a shipment is planned, even when no comparable port-wide queue or waiting-time measurement is available. Carrgo's <a href="https://www.carrgo.co.uk/resources/port-congestion-tracker/">UK and Ireland port evidence tracker</a> records dated operational sources and keeps unsupported numerical metrics unknown. <a href="https://www.carrgo.co.uk/get-a-quote/">Ask about your shipment</a> with the origin, destination, goods and approximate weight or volume.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Cargo Shipping Company UK",
                "serviceType": ["Cargo Shipping", "Freight Forwarding", "Sea Freight", "Air Cargo", "Road Freight", "Customs Clearance"],
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk",
                    "email": "support@carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "UK cargo shipping company for sea freight, air cargo, road freight, customs clearance, tracking and door-to-door delivery.",
                "url": "https://www.carrgo.co.uk/cargo-shipping-company/"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Is Carrgo a cargo shipping company?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo is a UK cargo shipping and freight forwarding company arranging sea freight, air cargo, road freight, customs clearance, tracking and final delivery for importers and exporters."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "What is the difference between cargo shippers and a freight forwarder?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Cargo shippers often move goods on one leg of the journey. A freight forwarder coordinates the full movement, including carrier booking, documents, customs clearance, tracking and final delivery."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How quickly can I get a cargo shipping quote?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Submit the origin, destination, cargo description, weight, dimensions and ready date so the quotation can be prepared against the supplied shipment details."
                        }
                    }
                ]
            }
        ]
    },
    "/routes": {
        "title": "International Freight Routes to and from the UK | Carrgo",
        "description": "Freight routes to and from the UK: China, Europe, USA, India, Turkey, UAE, Spain, Ireland, France and Belgium. Compare sea, air, road and rail.",
        "keywords": "freight routes uk, shipping routes to uk, international freight routes, uk import routes, cargo routes uk",
        "canonical": "https://www.carrgo.co.uk/routes",
        "h1": "Freight Routes to and from the UK",
        "staticBody": """
<h2>All freight routes to and from the UK</h2>
<p><a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK</a> | <a href="https://www.carrgo.co.uk/routes/france-to-uk/">France to UK</a> | <a href="https://www.carrgo.co.uk/routes/belgium-to-uk/">Belgium to UK</a> | <a href="https://www.carrgo.co.uk/routes/germany-to-uk/">Germany to UK</a> | <a href="https://www.carrgo.co.uk/routes/netherlands-to-uk/">Netherlands to UK</a> | <a href="https://www.carrgo.co.uk/routes/italy-to-uk/">Italy to UK</a> | <a href="https://www.carrgo.co.uk/routes/poland-to-uk/">Poland to UK</a> | <a href="https://www.carrgo.co.uk/routes/spain-to-uk/">Spain to UK</a> | <a href="https://www.carrgo.co.uk/routes/turkey-to-uk/">Turkey to UK</a> | <a href="https://www.carrgo.co.uk/routes/india-to-uk/">India to UK</a> | <a href="https://www.carrgo.co.uk/routes/pakistan-to-uk/">Pakistan to UK</a> | <a href="https://www.carrgo.co.uk/routes/vietnam-to-uk/">Vietnam to UK</a> | <a href="https://www.carrgo.co.uk/routes/uae-to-uk/">UAE to UK</a> | <a href="https://www.carrgo.co.uk/routes/usa-to-uk/">USA to UK</a> | <a href="https://www.carrgo.co.uk/routes/belfast-northern-ireland/">Belfast and Northern Ireland</a> | <a href="https://www.carrgo.co.uk/routes/dublin-ireland/">Dublin and Ireland</a> | <a href="https://www.carrgo.co.uk/routes/switzerland-to-uk/">Switzerland to UK</a> | <a href="https://www.carrgo.co.uk/routes/uk-to-france/">UK to France</a> | <a href="https://www.carrgo.co.uk/routes/uk-to-belgium/">UK to Belgium</a> | <a href="https://www.carrgo.co.uk/routes/uk-to-pakistan/">UK to Pakistan</a> | <a href="https://www.carrgo.co.uk/routes/uk-to-india/">UK to India</a></p>
<p>For dated China-UK rate context, see the <a href="https://www.carrgo.co.uk/resources/china-uk-rates-july-2026/">China-UK shipping rates July 2026 analysis</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/services/air-freight": {
        "title": "Door-to-Door Air Freight UK | Air Cargo Quotes | Carrgo",
        "description": "Door-to-door air freight to the UK, Ireland and Northern Ireland. Compare collection, customs and final delivery in a shipment-specific air cargo quote.",
        "keywords": "door to door air freight, air freight uk, express cargo shipping, urgent air freight, air cargo quotes, time critical delivery",
        "canonical": "https://www.carrgo.co.uk/services/air-freight",
        "h1": "Door-to-Door Air Freight UK",
        "staticBody": """
<h2>Door-to-door air freight for urgent cargo</h2>
<p>Carrgo arranges air freight to the UK with collection, airline booking, customs clearance and delivery to your warehouse, office, site or fulfilment centre.</p>
<h2>What is included in door-to-door air freight?</h2>
<p>A door-to-door air freight quote can include supplier collection, airport handling, airway bill documentation, UK customs clearance, tracking and final delivery. It is best for urgent stock, samples, spare parts and high-value commercial cargo.</p>
<p>Choose door-to-door air freight when stock, samples, spare parts or high-value cargo need a faster option than sea or road freight.</p>
<h2>Compare a complete door-to-door air freight quote</h2>
<p>Send the collection and delivery postcodes, number of pieces, packed dimensions, total weight, goods and cargo-ready date. Include your delivery deadline and tell us about batteries, liquids or other cargo that needs an acceptance check.</p>
<p>Ask for collection, airport handling, air carriage, customs clearance and final delivery to be itemised. Confirm the Incoterm, chargeable weight, quote validity, and whether duty, VAT, storage and specialist handling are included or excluded. Airport-to-airport transit is only one part of the delivery schedule.</p>
<p><a href="https://www.carrgo.co.uk/routes/china-to-uk/">Compare China to UK shipping options</a> or <a href="https://www.carrgo.co.uk/services/customs-clearance/">check the customs clearance scope</a> before booking. <a href="https://www.carrgo.co.uk/get-a-quote/">Request a door-to-door air freight quote</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Door-to-Door Air Freight UK",
                "serviceType": "Air Freight",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Door-to-door air freight to the UK for urgent cargo. Express and economy air cargo with collection, customs clearance, tracking and final delivery. Request a shipment-specific quote.",
                "url": "https://www.carrgo.co.uk/services/air-freight"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Do you offer door-to-door air freight?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo handles door-to-door air freight including supplier collection, airport handling, airway bill documentation, UK customs clearance, tracking and final delivery to your warehouse or fulfilment centre."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "What is included in door-to-door air freight?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "A door-to-door air freight quote can include supplier collection, airport handling, airway bill documentation, UK customs clearance, tracking and final delivery."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How long does door-to-door air freight take?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Express door-to-door air freight usually takes 1-3 days, while economy air freight typically takes 3-5 days depending on origin, airline capacity, customs clearance and final delivery location."
                        }
                    }
                ]
            }
        ]
    },
    "/services/road-freight": {
        "title": "Road Freight Forwarder UK | European Haulage | Carrgo",
        "description": "Road freight forwarder for UK and European haulage. FTL and LTL transport from Germany, Netherlands, France, Spain and Ireland.",
        "keywords": "road freight europe to uk, road freight forwarder, road freight uk, european haulage, groupage freight, ftl ltl uk",
        "canonical": "https://www.carrgo.co.uk/services/road-freight",
        "h1": "Road Freight Forwarder for UK &amp; Europe",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "staticBody": """
<h2>Road freight from Europe to the UK</h2>
<p>Carrgo arranges road freight from Europe to the UK for commercial importers: collection from European suppliers, ferry or Channel Tunnel routing, UK customs clearance and final delivery in one itemised quote. Full truckload (FTL) and part-load (LTL) groupage options are compared per shipment, so you only pay for the space and scope your cargo needs.</p>
<p>Importing from Spain? <a href="/routes/spain-to-uk/">Compare Spain to UK freight options</a>.</p>
<p>European road routes: <a href="/routes/italy-to-uk/">Italy to UK road freight</a> and <a href="/routes/poland-to-uk/">Poland to UK road freight</a>, with customs clearance and final delivery.</p>
""",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Road Freight Forwarder for UK &amp; Europe",
                "serviceType": "Road Freight",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Road freight forwarder for UK and European haulage. FTL and LTL transport from Germany, Netherlands, France, Spain and Ireland.",
                "url": "https://www.carrgo.co.uk/services/road-freight"
            }
        ]
    },
    "/services/rail-freight-china-uk": {
        "title": "Rail Freight China to UK | New Silk Road Shipping | Carrgo",
        "description": "Rail freight from China to the UK via the China-Europe corridor, with customs clearance, tracking and final delivery. Request a shipment-specific quote.",
        "keywords": "rail freight china to uk, new silk road shipping, china rail freight, intermodal shipping",
        "canonical": "https://www.carrgo.co.uk/services/rail-freight-china-uk",
        "h1": "Rail Freight China to UK — New Silk Road Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>Rail freight China to UK: what to send for a quote</h2>
<p>For rail freight from China to the UK, send the supplier collection point, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions, the Incoterm agreed with your supplier and the cargo-ready date. Carrgo then confirms the rail routing, UK customs scope, duty and import VAT handling, and final delivery on an itemised quote, with exclusions stated before you book.</p>
<p>Rail suits cargo where sea freight is too slow for the deadline but air freight is hard to justify on cost. Compare it against <a href="/routes/china-to-uk/">all China to UK shipping options</a> on the same scope before deciding.</p>
""",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Rail Freight China to UK — New Silk Road Shipping",
                "serviceType": "Rail Freight China Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Rail freight from China to the UK via the China-Europe corridor, with customs clearance, tracking and final delivery. Request a shipment-specific quote.",
                "url": "https://www.carrgo.co.uk/services/rail-freight-china-uk"
            }
        ]
    },
    "/services/customs-clearance": {
        "title": "Customs Clearance UK | Import & Export Quote | Carrgo",
        "description": "UK customs clearance at Felixstowe, Southampton, London Gateway and UK airports: CDS declarations, duty and VAT handled. Request an itemised quote.",
        "keywords": "customs clearance uk, customs declaration support, import customs clearance, export customs declaration, cds declaration, commodity code checks",
        "canonical": "https://www.carrgo.co.uk/services/customs-clearance",
        "h1": "Customs Clearance UK for Imports and Exports",
        "staticBody": """
<h2>Customs-clearance support based on the shipment facts</h2>
<p>Carrgo coordinates the information, documents and declaration scope needed for a UK import or export movement. The service can sit alongside sea, air or road freight, or support a customs-only enquiry where the transport details are already known.</p>
<p>No customs provider can guarantee a particular duty outcome, inspection decision or release time without the complete facts and the authorities' decision. Carrgo confirms the proposed scope, assumptions, representation route and exclusions against the shipment information supplied.</p>
<h2>Information needed to scope customs clearance</h2>
<ul>
<li><strong>Importer or exporter:</strong> legal name, address, EORI where required and the party responsible for the declaration.</li>
<li><strong>Goods:</strong> a clear description, intended use, material or composition, quantity and any known commodity code.</li>
<li><strong>Value and origin:</strong> commercial invoice, currency, Incoterm, freight elements, country of origin and evidence for any preference claim.</li>
<li><strong>Transport:</strong> packing list, transport document, route, port or terminal and expected arrival or departure details.</li>
<li><strong>Controls and payment:</strong> licences or certificates, plus the proposed duty and import-VAT payment method.</li>
</ul>
<p>If a detail is unknown, mark it as unknown rather than guessing. Any tariff, origin or tax treatment depends on the facts and supporting evidence.</p>
<h2>Official sources and related guidance</h2>
<p>Check the <a href="https://www.gov.uk/government/collections/customs-declaration-service">Customs Declaration Service</a>, <a href="https://www.gov.uk/guidance/appoint-someone-to-deal-with-customs-on-your-behalf">GOV.UK intermediary guidance</a>, <a href="https://www.gov.uk/trade-tariff">UK Trade Tariff</a>, <a href="https://www.gov.uk/eori">EORI guidance</a> and <a href="https://www.gov.uk/guidance/check-when-you-can-account-for-import-vat-on-your-vat-return">postponed VAT accounting guidance</a>.</p>
<p>For Carrgo guidance, see the <a href="/guides/commodity-codes/">commodity-code guide</a>, <a href="/resources/incoterms-guide/">Incoterms guide</a>, <a href="/services/sea-freight/">sea freight service</a> and <a href="/services/road-freight/">road freight service</a>.</p>
<p>Manchester importers can see <a href="https://www.carrgo.co.uk/customs-clearance-manchester/">customs clearance Manchester</a> and the step-by-step <a href="https://www.carrgo.co.uk/blog/uk-customs-clearance-process-2026.html">UK customs clearance process 2026 guide</a>.</p>
<p><a href="/get-a-quote/">Request a customs-clearance quote</a> with the origin, destination, goods, approximate weight or volume and available documents.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "UK Customs Clearance Support",
                "serviceType": "Customs clearance coordination",
                "provider": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk/"
                },
                "areaServed": "GB",
                "description": "Customs-clearance support for UK imports and exports, including document review, declaration coordination, tariff checks and release planning.",
                "url": "https://www.carrgo.co.uk/services/customs-clearance/"
            }
        ]
    },
    "/services/door-to-door": {
        "title": "Door-to-Door Freight UK | Factory to Warehouse | Carrgo",
        "description": "Door-to-door cargo for UK importers: supplier collection, sea, air, road or rail freight, customs clearance and final delivery.",
        "keywords": "door to door shipping china to uk, door to door freight, door to door cargo, door to door shipping uk, factory to warehouse shipping, complete logistics uk",
        "canonical": "https://www.carrgo.co.uk/services/door-to-door",
        "h1": "Door-to-Door Freight — Factory to Warehouse Delivery",
        "staticBody": """
<h2>Door-to-door freight from collection to delivery</h2>
<p>Carrgo manages door-to-door cargo and freight for UK importers, from supplier collection through export, international freight, UK customs clearance and final delivery.</p>
<h2>What does door-to-door freight include?</h2>
<p>A door-to-door freight quote can include supplier pickup, export paperwork, sea, air, road or rail freight, UK customs clearance, shipment tracking and delivery to your warehouse, shop, site or fulfilment centre.</p>
<p>This is the right option when you want one freight forwarder to manage the whole shipment instead of coordinating a cargo shipper, customs broker and haulier separately.</p>
<h2>Door-to-door shipping from China to the UK</h2>
<p>For door-to-door shipping from China to the UK, Carrgo coordinates supplier collection in China, the international leg by sea, rail or air depending on cargo size and deadline, UK customs clearance, and delivery to your warehouse, shop, site or fulfilment centre. The quote itemises each leg and states who is importer of record, how duty and import VAT are handled, and what is excluded, so the China to UK door-to-door price is comparable before you commit.</p>
<p>Compare the modes on the <a href="/routes/china-to-uk/">China to UK shipping</a> page, or see <a href="/services/rail-freight-china-uk/">rail freight from China to the UK</a> if sea is too slow and air is hard to justify.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Door-to-Door Freight — Factory to Warehouse Delivery",
                "serviceType": "Door To Door",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Door-to-door cargo for UK importers: supplier collection, sea, air, road or rail freight, customs clearance and final delivery.",
                "url": "https://www.carrgo.co.uk/services/door-to-door"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Do you offer door-to-door cargo services?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo offers door-to-door cargo services for UK importers, covering supplier collection, sea, air, road or rail freight, customs clearance, tracking and final delivery to your warehouse, shop, site or fulfilment centre."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "What is included in a door-to-door freight quote?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "A door-to-door freight quote can include collection, export paperwork, international freight, UK customs clearance, duty and VAT guidance, cargo tracking and final delivery. Carrgo confirms exactly what is included before you book."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Which Incoterms work best with door-to-door freight?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "For true door-to-door service, DDP or DAP usually work best. With DDP, Carrgo can handle duties and VAT. With EXW, Carrgo can collect from your supplier's factory."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo arrange door-to-door shipping from China to the UK?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo coordinates supplier collection in China, sea, rail or air freight, UK customs clearance and final delivery. The itemised quote states who is importer of record, how duty and import VAT are handled, and what is excluded."
                        }
                    }
                ]
            }
        ]
    },
    "/guides/commodity-codes": {
        "title": "Commodity Code Finder for UK Imports | HS Guide | Carrgo",
        "description": "Find the right commodity code or HS code for UK imports, and how codes affect duty, VAT, licences and customs delays.",
        "keywords": "commodity code, HS code UK, trade tariff, import classification, customs commodity code, UK import duty code",
        "canonical": "https://www.carrgo.co.uk/guides/commodity-codes",
        "h1": "How to Find a Commodity Code for UK Imports",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": "How to Find a Commodity Code for UK Imports",
                "description": "Find the right commodity code or HS code for UK imports and understand how it affects duty, VAT, licences and customs clearance.",
                "author": {"@type": "Organization", "name": "Carrgo Freight Solutions"},
                "publisher": {"@type": "Organization", "name": "Carrgo Freight Solutions", "url": "https://www.carrgo.co.uk"},
                "mainEntityOfPage": "https://www.carrgo.co.uk/guides/commodity-codes"
            }
        ]
    },
    "/services/amazon-fba-freight": {
        "title": "Amazon FBA Freight UK | Prep, Customs & Delivery | Carrgo",
        "description": "Amazon FBA freight to BHX4, EMA1, LBA1 and other UK fulfilment centres, with prep, labelling, customs and booked delivery. Request an itemised quote.",
        "keywords": "amazon fba freight uk, fba prep services, fba delivery, amazon fulfilment shipping",
        "canonical": "https://www.carrgo.co.uk/services/amazon-fba-freight",
        "h1": "Amazon FBA Freight UK — Prep &amp; Delivery to Fulfilment Centres",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Amazon FBA Freight UK — Prep &amp; Delivery to Fulfilment Centres",
                "serviceType": "Amazon Fba Freight",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Amazon FBA freight for UK sellers: FBA prep, labelling, palletisation and delivery to UK fulfilment centres including BHX4, EMA1 and LBA1.",
                "url": "https://www.carrgo.co.uk/services/amazon-fba-freight"
            }
        ]
    },
    "/services/warehousing": {
        "title": "Warehousing UK | Midlands Storage | Pick & Pack | Carrgo",
        "description": "UK warehousing in the Midlands with short and long-term storage, pick and pack, inventory management and fulfilment services.",
        "keywords": "warehousing uk, midlands storage, pick and pack uk, fulfilment warehouse",
        "canonical": "https://www.carrgo.co.uk/services/warehousing",
        "h1": "Warehousing UK — Midlands Storage &amp; Pick &amp; Pack Services",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Warehousing UK — Midlands Storage &amp; Pick &amp; Pack Services",
                "serviceType": "Warehousing",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "UK warehousing in the Midlands with short and long-term storage, pick and pack, inventory management and fulfilment services.",
                "url": "https://www.carrgo.co.uk/services/warehousing"
            }
        ]
    },
    "/services/container-shipping": {
        "title": "Container Shipping UK | FCL & LCL | 20ft & 40ft | Carrgo",
        "description": "Container shipping UK: 20ft, 40ft and 40ft HC containers with FCL and LCL options, customs clearance and delivery. Request a quote.",
        "keywords": "container shipping uk, fcl lcl containers, 20ft container, 40ft container",
        "canonical": "https://www.carrgo.co.uk/services/container-shipping",
        "h1": "Container Shipping UK — FCL &amp; LCL Container Services",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Container Shipping UK — FCL &amp; LCL Container Services",
                "serviceType": "Container Shipping",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Container shipping UK: 20ft, 40ft and 40ft HC containers with FCL and LCL options, customs clearance and delivery. Request a quote.",
                "url": "https://www.carrgo.co.uk/services/container-shipping"
            }
        ]
    },
    "/services/air-cargo": {
        "title": "Air Cargo UK | Express & Charter Freight | Carrgo",
        "description": "Air cargo UK: express and standard air freight with customs clearance and delivery for time-sensitive commercial cargo. Request a quote.",
        "keywords": "air cargo uk, express air freight, charter freight, air cargo quotes",
        "canonical": "https://www.carrgo.co.uk/services/air-cargo",
        "h1": "Air Cargo UK — Express &amp; Charter Freight Services",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Air Cargo UK — Express &amp; Charter Freight Services",
                "serviceType": "Air Cargo",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Air cargo UK: express and standard air freight with customs clearance and delivery for time-sensitive commercial cargo. Request a quote.",
                "url": "https://www.carrgo.co.uk/services/air-cargo"
            }
        ]
    },
    "/services/logistics": {
        "title": "Logistics UK | Supply Chain Solutions | Carrgo",
        "description": "End-to-end logistics for UK businesses: freight consolidation, multi-modal transport, customs clearance and final delivery in one plan.",
        "keywords": "logistics uk, supply chain solutions, freight consolidation, multi modal transport",
        "canonical": "https://www.carrgo.co.uk/services/logistics",
        "h1": "Logistics UK — End-to-End Supply Chain Solutions",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Logistics UK — End-to-End Supply Chain Solutions",
                "serviceType": "Logistics",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "End-to-end logistics for UK businesses: freight consolidation, multi-modal transport, customs clearance and final delivery in one plan.",
                "url": "https://www.carrgo.co.uk/services/logistics"
            }
        ]
    },
    "/routes/china-to-uk": {
        "title": "China to UK Shipping | Cost Factors & Customs Quote | Carrgo",
        "description": "China to UK shipping by sea and rail, FCL or LCL, with DDP customs scope and door delivery itemised before you book. Send cargo details for a quote.",
        "keywords": "china to uk shipping, shipping from china to uk, china to uk freight, sea freight china to uk, import from china",
        "canonical": "https://www.carrgo.co.uk/routes/china-to-uk",
        "h1": "Shipping from China to UK — Sea, Air &amp; Rail Freight",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>Sea, air and rail options from China</h2>
<p>Sea freight suits volume cargo, as a full container (FCL) or shared container space (LCL) for smaller orders. Air freight suits urgent, high-value or time-sensitive stock. Rail freight via the China-Europe corridor is a middle option where the route and cargo suit it. The right choice depends on cargo size, weight, value, deadline and current carrier charges, so Carrgo compares the options on a shipment-specific quote rather than publishing fixed price bands.</p>
<h2>What a China to UK quote needs</h2>
<p>Send the supplier collection point or origin port, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions or pallet count, the Incoterm agreed with your supplier (for example EXW, FOB, DAP or DDP) and the cargo-ready date. With those details the quote can itemise collection, international freight, UK customs clearance, duty and import VAT handling, and final delivery, and state what is excluded.</p>
<h2>Customs and delivery in the UK</h2>
<p>Importing into Great Britain needs a GB EORI number, and Northern Ireland uses an XI EORI. Carrgo can coordinate UK import declarations and final delivery to a warehouse, shop, site or fulfilment centre, including Amazon FBA delivery where required. See <a href="https://www.carrgo.co.uk/services/customs-clearance/">UK customs clearance</a>, <a href="https://www.carrgo.co.uk/services/ddp-shipping-uk/">DDP shipping to the UK</a> and <a href="https://www.carrgo.co.uk/routes/vietnam-to-uk/">Vietnam to UK shipping</a> if you are comparing sourcing countries.</p>
<p><a href="https://www.carrgo.co.uk/get-a-quote/">Request a China to UK freight quote</a> with your route, goods, weight or volume and timing.</p>
<p>Before booking a China shipment, check the <a href="/guides/customs-clearance/">UK customs clearance guide</a> for documents, EORI and the CDS entry process.</p>
"""
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Shipping from China to UK — Sea, Air &amp; Rail Freight",
                "serviceType": "China To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "China to UK shipping by sea and rail, FCL or LCL, with DDP customs scope and door delivery itemised before you book. Send cargo details for a quote.",
                "url": "https://www.carrgo.co.uk/routes/china-to-uk"
            }
        ]
    },
    "/routes/germany-to-uk": {
        "title": "Germany to UK Shipping | Road, Sea & Customs | Carrgo",
        "description": "Germany to UK freight by road and sea via Hamburg and Bremerhaven, with UK customs clearance and delivery itemised in one quote. Send shipment details.",
        "keywords": "germany to uk shipping, shipping from germany to uk, germany to uk freight, road freight germany uk",
        "canonical": "https://www.carrgo.co.uk/routes/germany-to-uk",
        "h1": "Germany to UK Shipping — Road &amp; Sea Freight",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>Germany to UK shipping by road and sea</h2>
<p>Carrgo arranges Germany to UK shipping for commercial importers by road groupage and full loads, and by sea from Hamburg and Bremerhaven where container volume suits it. The quote covers German collection, ferry or tunnel routing or the sea leg, UK customs clearance and final delivery, itemised so road and sea can be compared on the same scope.</p>
<h2>What a Germany to UK quote needs</h2>
<p>Send the collection postcode in Germany, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions, the Incoterm agreed with your supplier and the cargo-ready date. Importing into Great Britain needs a GB EORI number; Carrgo confirms the customs scope, duty and import VAT handling, and exclusions before you book. See <a href="/services/road-freight/">European road freight</a> and <a href="/services/customs-clearance/">UK customs clearance</a>.</p>
""",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Germany to UK Shipping — Road &amp; Sea Freight",
                "serviceType": "Germany To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Germany to UK freight by road and sea via Hamburg and Bremerhaven, with UK customs clearance and delivery itemised in one quote. Send shipment details.",
                "url": "https://www.carrgo.co.uk/routes/germany-to-uk"
            }
        ]
    },
    "/routes/netherlands-to-uk": {
        "title": "Netherlands to UK Shipping | Rotterdam Freight | Carrgo",
        "description": "Shipping from the Netherlands to the UK: road freight, Rotterdam sea freight and Amsterdam air cargo, with customs clearance.",
        "keywords": "netherlands to uk shipping, shipping from netherlands to uk, netherlands to uk freight, rotterdam to uk freight, rotterdam to uk shipping, shipping from holland to uk, dutch road freight uk, freight forwarder netherlands uk",
        "canonical": "https://www.carrgo.co.uk/routes/netherlands-to-uk",
        "h1": "Netherlands to UK Shipping — Rotterdam Road &amp; Sea Freight",
        "staticBody": """
<h2>Netherlands to UK shipping with customs included</h2>
<p>For Netherlands to UK shipping, send the Dutch collection postcode, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions, the Incoterm agreed with your supplier and the cargo-ready date. Carrgo itemises collection, the crossing, UK customs clearance and final delivery, and states exclusions before you book.</p>
<p>For most Dutch exports and UK imports, road freight from the Netherlands to the UK is the fastest practical option. Carrgo arranges collection from Rotterdam, Amsterdam, Eindhoven, Utrecht and Venlo, then manages ferry or tunnel routing, import paperwork and final UK delivery.</p>
<p>If you are comparing Rotterdam to UK freight, Dutch road freight and shipping from Holland to the UK, the right mode depends on shipment size and deadline. Use road freight for pallets and urgent commercial cargo, sea freight for container loads, and air freight for time-critical stock.</p>
<ul>
<li><strong>Fastest for pallets:</strong> Road freight, 1-3 days.</li>
<li><strong>Best for containers:</strong> Rotterdam sea freight, 3-5 days.</li>
<li><strong>Urgent stock:</strong> Amsterdam air freight, usually 1 day.</li>
<li><strong>Included:</strong> Dutch collection, UK customs and delivery.</li>
</ul>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Shipping from Netherlands to UK",
                "serviceType": "Netherlands To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Door-to-door road, sea and air freight from the Netherlands to the UK, including Rotterdam and Amsterdam collections, customs clearance and final UK delivery.",
                "url": "https://www.carrgo.co.uk/routes/netherlands-to-uk"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How long does road freight from Netherlands to UK take?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Road freight from the Netherlands to the UK takes 1 to 3 days door-to-door, with daily departures from Rotterdam, Amsterdam and other Dutch logistics hubs."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "What is the best way to ship pallets from Rotterdam to the UK?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "For most commercial pallets from Rotterdam to the UK, road freight is the best balance of speed and cost because it gives daily departures, 1 to 3 day delivery and direct warehouse-to-warehouse control."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo arrange door-to-door freight from Amsterdam or Rotterdam?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo arranges supplier collection from Amsterdam, Rotterdam, Eindhoven, Utrecht, Venlo and other Dutch logistics hubs, then manages ferry or tunnel routing, UK customs clearance and final UK delivery."
                        }
                    }
                ]
            }
        ]
    },
    "/routes/india-to-uk": {
        "title": "Sea Freight from India to UK | FCL, LCL & Customs | Carrgo",
        "description": "India to UK shipping by sea from Nhava Sheva, Mundra and Chennai to Felixstowe, Southampton and London Gateway, customs itemised. Request a quote.",
        "keywords": "india to uk shipping, shipping from india to uk, india to uk freight, sea freight india to uk, import from india",
        "canonical": "https://www.carrgo.co.uk/routes/india-to-uk",
        "h1": "India to UK Shipping — Sea &amp; Air Freight",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>India to UK shipping by sea and air</h2>
<p>Carrgo arranges India to UK shipping from Nhava Sheva, Mundra, Chennai and other Indian gateways to Felixstowe, Southampton and London Gateway, with UK customs clearance and final delivery. Sea freight suits volume cargo as a full container (FCL) or shared container space (LCL); air freight suits urgent or high-value stock. The right mode depends on cargo size, weight, value and deadline, so options are compared on a shipment-specific quote rather than fixed price bands.</p>
<h2>What an India to UK quote needs</h2>
<p>Send the supplier collection point or origin port, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions, the Incoterm agreed with your supplier and the cargo-ready date. Importing into Great Britain needs a GB EORI number; the quote itemises freight, customs scope, duty and import VAT handling, and delivery, and states what is excluded. See <a href="/services/customs-clearance/">UK customs clearance</a> and <a href="/services/sea-freight/">sea freight</a>.</p>
<p>Importing from India? Read the <a href="/guides/customs-clearance/">UK customs clearance guide: paperwork, duty and VAT steps</a> before your cargo sails.</p>
""",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "India to UK Shipping — Sea &amp; Air Freight",
                "serviceType": "India To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "India to UK shipping by sea freight in 20-28 days or air freight in 3-5 days from Mumbai, Chennai and Delhi, with customs clearance.",
                "url": "https://www.carrgo.co.uk/routes/india-to-uk"
            }
        ]
    },
    "/routes/usa-to-uk": {
        "title": "USA to UK Shipping | DDP & Customs | Carrgo",
        "description": "DDP shipping USA to UK: sea from New York, Savannah, Houston and LA to Felixstowe/Southampton, air 1-3 days, customs clearance included.",
        "keywords": "usa to uk freight forwarder, sea freight usa to uk, usa to uk shipping, shipping from usa to uk, cargo from usa to uk, air freight usa to uk, us freight forwarder uk, new york to felixstowe, los angeles to southampton, transatlantic freight",
        "canonical": "https://www.carrgo.co.uk/routes/usa-to-uk",
        "h1": "USA to UK Shipping — Sea &amp; Air Freight Forwarder",
        "staticBody": """
<h2>USA to UK freight forwarding with customs included</h2>
<p>For importers comparing USA to UK shipping options, the best route depends on coast, cargo size and urgency. East Coast sea freight is usually fastest by ocean, West Coast cargo normally takes longer via the Panama Canal, and air freight is the right option for urgent stock, samples and high-value goods.</p>
<p>Carrgo gives one quote covering freight, customs clearance and UK delivery, so you can compare sea freight USA to UK against air freight without chasing separate port, customs and haulage costs.</p>
<ul>
<li><strong>East Coast sea:</strong> indicative 10-15 days port-to-port to UK ports.</li>
<li><strong>West Coast sea:</strong> indicative 25-30 days port-to-port via Panama.</li>
<li><strong>Air freight:</strong> indicative 1-3 days airport-to-airport from major US airports.</li>
<li><strong>Included:</strong> US collection, UK customs and delivery.</li>
</ul>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "USA to UK Freight Forwarding",
                "serviceType": "Usa To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Sea and air freight forwarding from the USA to the UK, including US collection, UK customs clearance and final delivery.",
                "url": "https://www.carrgo.co.uk/routes/usa-to-uk"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How long does sea freight from the USA to UK take?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Indicative windows: sea freight from the US East Coast to the UK 10 to 15 days port-to-port; US West Coast via the Panama Canal 25 to 30 days port-to-port; air freight from major US airports to the UK 1 to 3 days airport-to-airport. Door-to-door is longer; your quote states the basis and window for your shipment."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How much does shipping a container from USA to UK cost?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "East Coast to UK FCL containers typically cost 1200 to 3000 pounds depending on season and shipment details. West Coast to UK ranges from 1800 to 4000 pounds. LCL is charged per cubic metre."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Do I need an EORI number to import from the USA to UK?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. A UK EORI number is mandatory for commercial imports into the UK from the USA. Carrgo can guide importers through the requirement before goods ship."
                        }
                    }
                ]
            }
        ]
    },
    "/routes/turkey-to-uk": {
        "title": "Turkey to UK Shipping | Road, Sea & Customs | Carrgo",
        "description": "Turkey to UK shipping by road, sea or air from Istanbul and other Turkish gateways, with customs, ATR support and UK delivery. Shipment-specific quotes.",
        "keywords": "turkey to uk shipping, turkey to uk freight, road freight from turkey to uk, best road freight from turkey to uk, cargo from turkey to uk, cargo from istanbul to uk, istanbul to uk shipping, shipping from turkey to uk, turkish freight forwarder, ambarli to felixstowe, turkey uk trade",
        "canonical": "https://www.carrgo.co.uk/routes/turkey-to-uk",
        "h1": "Turkey to UK Shipping: Road, Sea &amp; Air Cargo",
        "staticBody": """
<h2>Turkey to UK shipping for commercial cargo</h2>
<p>For Turkey to UK shipping, send the collection point in Turkey, the UK delivery postcode, a cargo description with the commodity code if known, weight and dimensions, the Incoterm agreed with your supplier and the cargo-ready date. Carrgo compares road, sea and air on one itemised quote covering collection, export paperwork, UK customs clearance and final delivery, with exclusions stated before you book.</p>
<h2>Best road freight from Turkey to UK for commercial cargo</h2>
<p>For most palletised Turkish imports, road freight is the best balance of speed and cost. Carrgo arranges supplier collection, export paperwork, ATR movement certificate support, UK customs clearance and delivery to your warehouse or fulfilment centre.</p>
<h2>Air freight to Turkey and from Istanbul to the UK</h2>
<p>Carrgo handles air freight from Istanbul to the UK for urgent stock and samples, and can also arrange UK to Turkey air freight exports with collection, airline booking, export paperwork and delivery planning.</p>
<p>Use road freight for fast pallets, sea freight for larger container loads, and air freight when speed matters more than cost.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Turkey to UK Road Freight & Cargo Shipping",
                "serviceType": "Turkey To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Road, sea and air freight forwarding from Turkey to the UK, including Istanbul cargo collections, ATR documentation, customs clearance and final UK delivery.",
                "url": "https://www.carrgo.co.uk/routes/turkey-to-uk"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How long does shipping from Turkey to the UK take?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Sea freight from Turkey to the UK takes 14-20 days port-to-port, road freight takes 5-7 days door-to-door, and air freight from Istanbul to the UK takes 2-3 days."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "What is the best road freight from Turkey to UK?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "For most palletised Turkish imports, road freight is the best balance of speed and cost. Carrgo arranges supplier collection, export paperwork, ATR support, UK customs clearance and final delivery."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo arrange air freight to Turkey from the UK?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo can arrange UK to Turkey air freight for urgent exports, samples and commercial cargo, including UK collection, airline booking, export paperwork and delivery planning through Istanbul and other Turkish gateways."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "How much does shipping from Turkey to UK cost?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Road freight from Turkey to the UK typically costs GBP 200-500 per pallet. Sea freight ranges from GBP 800-2,200 per container. Air freight is usually GBP 2.50-5 per kilogram."
                        }
                    }
                ]
            }
        ]
    },
    "/routes/uae-to-uk": {
        "title": "Shipping from UAE to UK | Dubai Freight | Sea & Air | Carrgo",
        "description": "Shipping from the UAE to the UK: Dubai and Abu Dhabi sea freight in 18-24 days or air freight in 2-4 days, with customs clearance.",
        "keywords": "shipping from uae to uk, dubai to uk freight, uae freight forwarding",
        "canonical": "https://www.carrgo.co.uk/routes/uae-to-uk",
        "h1": "Shipping from UAE to UK — Dubai Freight Services",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Shipping from UAE to UK — Dubai Freight Services",
                "serviceType": "Uae To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Shipping from the UAE to the UK: Dubai and Abu Dhabi sea freight in 18-24 days or air freight in 2-4 days, with customs clearance.",
                "url": "https://www.carrgo.co.uk/routes/uae-to-uk"
            }
        ]
    },
    "/routes/spain-to-uk": {
        "title": "Spain to UK Freight | Road, Sea & Customs | Carrgo",
        "description": "Compare Spain to UK pallet groupage, full truck loads and sea freight. Get a shipment-specific quote for collection, UK customs and delivery.",
        "keywords": "shipping from spain to uk, spain to uk freight, road freight spain uk",
        "canonical": "https://www.carrgo.co.uk/routes/spain-to-uk",
        "h1": "Spain to UK Freight: Road, Sea and Customs",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "staticBody": """
<h2>Compare Spain to UK freight options</h2>
<ul>
  <li><strong>Road groupage (shared truck):</strong> For one or several pallets when you do not need a full vehicle. Your freight shares trailer space and can move on a consolidation schedule.</li>
  <li><strong>Full truck load (dedicated vehicle):</strong> For larger loads or shipments that need dedicated trailer space. Share the loading requirements and delivery deadline so Carrgo can confirm availability.</li>
  <li><strong>Sea freight (shared or full container):</strong> For container-sized, heavier or less urgent consignments. Compare sailing schedules, port handling and inland delivery before deciding.</li>
</ul>
<p>For a shipment-specific quote, send the collection and delivery postcodes, goods description, pallet count, dimensions, gross weight and cargo-ready date.</p>
""",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Spain to UK Freight: Road, Sea and Customs",
                "serviceType": "Spain To Uk",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Compare Spain to UK pallet groupage, full truck loads and sea freight. Get a shipment-specific quote for collection, UK customs and delivery.",
                "url": "https://www.carrgo.co.uk/routes/spain-to-uk"
            }
        ]
    },
    "/routes/belfast-northern-ireland": {
        "title": "Belfast & Northern Ireland Shipping | Carrgo",
        "description": "Shipping between Northern Ireland and GB: Belfast, Larne and Londonderry freight by sea, road and air, with Windsor Framework paperwork.",
        "keywords": "shipping to northern ireland, belfast freight, ni protocol shipping, windsor framework",
        "canonical": "https://www.carrgo.co.uk/routes/belfast-northern-ireland",
        "h1": "Shipping to Belfast &amp; Northern Ireland — NI Protocol Compliant",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Shipping to Belfast &amp; Northern Ireland — NI Protocol Compliant",
                "serviceType": "Belfast Northern Ireland",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Shipping between Northern Ireland and GB: Belfast, Larne and Londonderry freight by sea, road and air, with Windsor Framework paperwork.",
                "url": "https://www.carrgo.co.uk/routes/belfast-northern-ireland"
            }
        ]
    },
    "/routes/dublin-ireland": {
        "title": "Shipping to Dublin & Ireland | Freight | Customs | Carrgo",
        "description": "Shipping between Ireland and the UK: Dublin, Cork, Rosslare and Shannon Foynes freight by sea, road and air, with customs clearance.",
        "keywords": "shipping to ireland, dublin freight, ireland customs clearance, cork shipping",
        "canonical": "https://www.carrgo.co.uk/routes/dublin-ireland",
        "h1": "Shipping to Dublin &amp; Ireland — Full Customs Clearance",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Shipping to Dublin &amp; Ireland — Full Customs Clearance",
                "serviceType": "Dublin Ireland",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                },
                "areaServed": "GB",
                "description": "Shipping between Ireland and the UK: Dublin, Cork, Rosslare and Shannon Foynes freight by sea, road and air, with customs clearance.",
                "url": "https://www.carrgo.co.uk/routes/dublin-ireland"
            }
        ]
    },
    "/resources/port-congestion-tracker": {
        "title": "UK Port Congestion Tracker | Updated 31 Dec 2026 | Carrgo",
        "description": "UK port congestion tracker for 17 UK and Ireland ports, checked 31 Dec 2026: Dublin 15 vessels inbound, Belfast 11, Immingham 10; dated evidence, not live.",
        "keywords": "uk port congestion evidence, port operating notices, felixstowe port status, southampton port status, liverpool port notices, dublin port notices",
        "canonical": "https://www.carrgo.co.uk/resources/port-congestion-tracker/",
        "h1": "UK Port Congestion Tracker — UK &amp; Ireland Ports", "staticBody": """<p>This tracker records dated UK port congestion evidence — port congestion in the UK and Ireland from primary-source operating notices, with unknowns kept unknown. For the latest dated edition see the <a href="/resources/uk-port-congestion-report/">UK port congestion report (31 Dec 2026)</a>.</p><p>Felixstowe snapshot (31 Dec 2026): 4 inbound / 17 events in the latest.json source used by the congestion report.</p><h2>Plan your shipment</h2><ul><li><a href="https://www.carrgo.co.uk/resources/uk-port-congestion-report/">UK port congestion report — 31 Dec 2026</a></li><li><a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK shipping</a></li><li><a href="https://www.carrgo.co.uk/routes/pakistan-to-uk/">Pakistan to UK freight</a></li><li><a href="https://www.carrgo.co.uk/routes/india-to-uk/">India to UK freight</a></li><li><a href="https://www.carrgo.co.uk/resources/post-brexit-customs-guide/">UK customs clearance guide</a></li><li><a href="https://www.carrgo.co.uk/routes/germany-to-uk/">Germany to UK freight</a></li><li><a href="https://www.carrgo.co.uk/routes/usa-to-uk/">USA to UK shipping</a></li><li><a href="https://www.carrgo.co.uk/routes/vietnam-to-uk/">Vietnam to UK freight</a></li><li><a href="https://www.carrgo.co.uk/routes/france-to-uk/">France to UK freight</a></li><li><a href="https://www.carrgo.co.uk/get-a-quote/">Get a freight quote</a></li></ul><section data-cite-dataset="2026-12-18"><h2>Cite this dataset</h2><p>Figshare DOI: <a href="https://doi.org/10.6084/m9.figshare.35491909">10.6084/m9.figshare.35491909</a>. Zenodo DOI: <a href="https://doi.org/10.5281/zenodo.25627250">10.5281/zenodo.25627250</a>. CC BY 4.0, dated 18 Dec 2026; inbound vessels observed is not a congestion score.</p></section><p>Port conditions affect each origin differently: European road freight can reroute between crossings, while deep-sea arrivals from China, Pakistan, Vietnam and the USA are tied to the discharge port. Check the dated evidence above, then plan the route and customs together.</p>""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "UK & Ireland Port Congestion Evidence",
                "description": "VesselAPI vessel-movement counts checked 18 December 2026 for 17 UK and Ireland ports. Unverified waiting times, scores and forecasts are shown as unknown.",
                "url": "https://www.carrgo.co.uk/resources/port-congestion-tracker/",
                "provider": {
                    "@type": "Organization",
                    "name": "Carrgo Freight Solutions",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/resources/shipping-guides": {
        "title": "Shipping Guides | UK Import & Export Documentation | Carrgo",
        "description": "Shipping guides for UK importers and exporters: paperwork, Incoterms, customs declarations, EORI, commodity codes and compliance.",
        "keywords": "shipping guides uk, import export documentation, shipping paperwork, freight documentation",
        "canonical": "https://www.carrgo.co.uk/resources/shipping-guides",
        "h1": "Shipping Guides — UK Import &amp; Export Documentation",
        "staticBody": """
<h2>Import guides and readiness checks</h2>
<p>Start with the <a href="https://www.carrgo.co.uk/guides/">UK import guides hub</a>, the <a href="https://www.carrgo.co.uk/blog/uk-customs-clearance-process-2026.html">UK customs clearance process 2026 guide</a> and the <a href="https://www.carrgo.co.uk/blog/sea-freight-costs-2026.html">sea freight costs 2026 guide</a>.</p>
<p>Platform readiness checks: <a href="https://www.carrgo.co.uk/business-central-import-duty-landed-cost-readiness/">Business Central import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/salesforce-freight-quote-readiness/">Salesforce freight quote readiness</a> | <a href="https://www.carrgo.co.uk/sap-business-one-import-duty-landed-cost-readiness/">SAP Business One import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/shipstation-uk-customs-delay-check/">ShipStation UK customs-delay check</a> | <a href="https://www.carrgo.co.uk/squarespace-import-duties-ddp-tariff-uk-sellers/">Squarespace import duties and DDP guide for UK sellers</a>.</p>
<p>North West importers can also see <a href="https://www.carrgo.co.uk/freight-forwarder-manchester/">freight forwarder Manchester</a> and <a href="https://www.carrgo.co.uk/customs-clearance-manchester/">customs clearance Manchester</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/container-size-guide": {
        "title": "Container Size Guide | 20ft, 40ft, HC | FCL & LCL | Carrgo",
        "description": "Container size guide: 20ft, 40ft and 40ft HC dimensions, capacities and weight limits, and how to choose between FCL and LCL.",
        "keywords": "container size guide, 20ft container, 40ft container, fcl vs lcl, container dimensions",
        "canonical": "https://www.carrgo.co.uk/resources/container-size-guide",
        "h1": "Container Size Guide — 20ft, 40ft &amp; High Cube Containers",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/incoterms-guide": {
        "title": "Incoterms Guide 2020 | EXW, FOB, CIF, DDP Explained | Carrgo",
        "description": "Incoterms guide: EXW, FOB, CIF, DDP and all 2020 Incoterms explained, including who pays for transport, insurance and customs.",
        "keywords": "incoterms guide, exw fob cif ddp, incoterms 2020 explained, shipping terms",
        "canonical": "https://www.carrgo.co.uk/resources/incoterms-guide",
        "h1": "Incoterms Guide 2020 — EXW, FOB, CIF, DDP Explained",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/freight-faqs": {
        "title": "Freight FAQs | Common Shipping Questions Answered | Carrgo",
        "description": "Freight forwarding FAQs: shipping costs, transit times, customs, documentation, Incoterms and insurance for UK importers and exporters.",
        "keywords": "freight faqs, shipping questions, common freight questions, freight forwarding faq",
        "canonical": "https://www.carrgo.co.uk/resources/freight-faqs",
        "h1": "Freight FAQs — Common Shipping Questions Answered",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/case-studies": {
        "title": "Case Studies Correction | Carrgo",
        "description": "Carrgo has withdrawn unverified case-study outcomes pending source records and publication consent.",
        "keywords": "",
        "canonical": "https://www.carrgo.co.uk/resources/case-studies",
        "h1": "Unverified Case-Study Claims Withdrawn",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "noindex": True,
        "staticBody": """
<p>Carrgo has removed the case-study outcomes previously shown at this URL because source records and publication consent were not available for independent verification.</p>
<p>This address remains available as a correction record. <a href="/get-a-quote/">Request a shipment-specific freight quote</a>.</p>
"""
    },
    "/resources/industries": {
        "title": "Industries We Serve | Freight Solutions by Sector | Carrgo",
        "description": "Freight solutions by industry: furniture, ecommerce, automotive, construction, electronics, medical, retail and manufacturing.",
        "keywords": "industries served freight, freight by sector, shipping solutions industry",
        "canonical": "https://www.carrgo.co.uk/resources/industries",
        "h1": "Industries We Serve — Freight Solutions by Sector",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/ecommerce": {
        "title": "Ecommerce Freight UK | Amazon FBA Shipping | Carrgo",
        "description": "Ecommerce freight for UK sellers: Amazon FBA prep, labelling and delivery to UK fulfilment centres, plus direct-to-consumer stock imports.",
        "keywords": "ecommerce freight uk, amazon fba shipping, online retail logistics, ecommerce delivery uk",
        "canonical": "https://www.carrgo.co.uk/industries/ecommerce",
        "h1": "Ecommerce Freight UK — Amazon FBA &amp; Online Retail Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/manufacturing": {
        "title": "Manufacturing Freight UK | Machinery Shipping | Carrgo",
        "description": "Manufacturing freight for raw materials, machinery and components by sea, air and road, with customs clearance and UK delivery.",
        "keywords": "manufacturing freight uk, raw materials shipping, machinery freight, factory logistics",
        "canonical": "https://www.carrgo.co.uk/industries/manufacturing",
        "h1": "Manufacturing Freight UK — Raw Materials &amp; Machinery Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/retail": {
        "title": "Retail Freight UK | Wholesale Shipping | Carrgo",
        "description": "Retail freight for stock replenishment and wholesale distribution: pallet shipping, container loads and seasonal surge planning.",
        "keywords": "retail freight uk, wholesale shipping, distribution logistics, retail logistics",
        "canonical": "https://www.carrgo.co.uk/industries/retail",
        "h1": "Retail Freight UK — Wholesale &amp; Distribution Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/automotive": {
        "title": "Automotive Freight UK | Car Parts Shipping | Carrgo",
        "description": "Automotive freight for car parts, tyres, accessories and vehicle components, with customs clearance and delivery across the UK.",
        "keywords": "automotive freight uk, car parts shipping, vehicle logistics, automotive logistics",
        "canonical": "https://www.carrgo.co.uk/industries/automotive",
        "h1": "Automotive Freight UK — Car Parts &amp; Vehicle Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/construction": {
        "title": "Construction Freight UK | Building Materials | Carrgo",
        "description": "Construction freight for building materials, machinery and tools, including flatbed and heavy-haul options for site delivery.",
        "keywords": "construction freight uk, building materials shipping, construction logistics, heavy haul",
        "canonical": "https://www.carrgo.co.uk/industries/construction",
        "h1": "Construction Freight UK — Building Materials &amp; Equipment Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/electronics": {
        "title": "Electronics Freight UK | Tech & Gadget Shipping | Carrgo",
        "description": "Electronics freight for fragile tech products, with protective packaging options, customs clearance and insured delivery choices.",
        "keywords": "electronics freight uk, tech shipping, gadget logistics, electronics logistics",
        "canonical": "https://www.carrgo.co.uk/industries/electronics",
        "h1": "Electronics Freight UK — Tech &amp; Gadget Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/medical": {
        "title": "Medical Freight UK | Pharma & Healthcare Shipping | Carrgo",
        "description": "Medical and pharmaceutical freight with cold-chain options, GDP-aware handling, customs clearance and secure UK delivery.",
        "keywords": "medical freight uk, pharmaceutical shipping, healthcare logistics, cold chain logistics",
        "canonical": "https://www.carrgo.co.uk/industries/medical",
        "h1": "Medical Freight UK — Pharmaceutical &amp; Healthcare Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/industries/furniture": {
        "title": "Furniture Freight UK | Flat-Pack Shipping | Carrgo",
        "description": "Furniture freight for flat-pack and upholstered goods, with protective wrapping, crating options and delivery across the UK.",
        "keywords": "furniture freight uk, flat pack shipping, upholstered furniture shipping, furniture logistics",
        "canonical": "https://www.carrgo.co.uk/industries/furniture",
        "h1": "Furniture Freight UK — Flat-Pack &amp; Upholstered Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/our-process": {
        "title": "Our Process | How Carrgo Works | Step-by-Step | Carrgo",
        "description": "How freight forwarding works with Carrgo: a 5-step process from quote request and booking to customs clearance and final delivery.",
        "keywords": "freight process, how freight forwarding works, shipping process steps, carrgo process",
        "canonical": "https://www.carrgo.co.uk/resources/our-process",
        "h1": "Our Process — How Carrgo Works Step-by-Step",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/resources/post-brexit-customs-guide": {
        "title": "Post-Brexit Customs Changes for UK Importers | Carrgo",
        "description": "What changed for UK importers after Brexit: EORI, CDS declarations, rules of origin, duty and VAT checks, and where delays still happen.",
        "keywords": "uk import customs clearance guide, post brexit customs guide, uk import rules 2026, eori number, commodity code, customs declaration service, import duty vat",
        "canonical": "https://www.carrgo.co.uk/resources/post-brexit-customs-guide",
        "h1": "UK Import Customs Clearance Guide — Post-Brexit Rules",
        "staticBody": """
<h2>What does a UK importer need for customs clearance?</h2>
<p>To clear goods into the UK, you normally need a GB EORI number, a correct commodity code, supplier invoice, packing list, goods value, country of origin, freight details and any licence or certificate needed for controlled products. Carrgo checks these before shipment and submits the import declaration through CDS.</p>
<ul>
<li>GB EORI number and importer details</li>
<li>Commodity code and goods description</li>
<li>Commercial invoice and packing list</li>
<li>Customs value, duty, VAT and origin evidence</li>
</ul>
<h2>Plan the route alongside customs</h2><ul><li><a href="https://www.carrgo.co.uk/resources/port-congestion-tracker/">UK port congestion tracker</a></li><li><a href="https://www.carrgo.co.uk/resources/uk-port-congestion-report/">UK port congestion report — 31 Dec 2026</a></li><li><a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK freight</a></li><li><a href="https://www.carrgo.co.uk/routes/pakistan-to-uk/">Pakistan to UK freight</a></li><li><a href="https://www.carrgo.co.uk/routes/india-to-uk/">India to UK freight</a></li><li><a href="https://www.carrgo.co.uk/quote/">Get a freight quote</a></li></ul><p>Need the declaration handled for you? See <a href="https://www.carrgo.co.uk/services/customs-clearance/">UK customs clearance service</a> for scope and documents.</p>
<p data-bridge-release="2026-12-21">Shipping from Europe or further afield? Compare <a href="https://www.carrgo.co.uk/routes/germany-to-uk/">Germany to UK road and sea freight</a>, <a href="https://www.carrgo.co.uk/routes/usa-to-uk/">USA to UK shipping</a>, <a href="https://www.carrgo.co.uk/routes/vietnam-to-uk/">Vietnam to UK freight</a> and <a href="https://www.carrgo.co.uk/routes/france-to-uk/">France to UK freight</a> alongside the route above, then check <a href="https://www.carrgo.co.uk/services/customs-clearance/">UK customs clearance</a> before you book — port conditions, transit and clearance are planned together in one itemised quote.</p>
<p><a href="https://www.carrgo.co.uk/get-a-quote/">Get customs clearance help</a></p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    ,
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "Guide",
                "name": "UK Import Customs Clearance Guide",
                "description": "A practical post-Brexit customs guide for UK importers covering EORI numbers, commodity codes, CDS import declarations, rules of origin, duty, VAT and common clearance delays.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                },
                "url": "https://www.carrgo.co.uk/resources/post-brexit-customs-guide"
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What do I need to import goods into the UK after Brexit?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Most UK importers need a GB EORI number, the right commodity code, a commercial invoice, packing list, shipment value, origin details, and any licences or certificates required for controlled goods. A customs declaration is then submitted through the Customs Declaration Service."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Do EU goods still need UK customs clearance?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Goods imported into Great Britain from the EU usually need an import declaration, commodity code, customs value and VAT or duty checks. Preferential duty may apply when goods meet the rules of origin under the relevant trade agreement."
                        }
                    },
                    {
                        "@type": "Question",
                        "name": "Can Carrgo handle UK import customs clearance for me?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Carrgo can review supplier documents, check commodity codes, prepare import declarations, calculate duty and VAT, and coordinate clearance with the freight movement so goods can be delivered without avoidable border delays."
                        }
                    }
                ]
            }
        ]
    },
    "/resources/testimonials": {
        "title": "Testimonials Correction | Carrgo",
        "description": "Carrgo has withdrawn unverified ratings and testimonials pending source records and publication consent.",
        "keywords": "",
        "canonical": "https://www.carrgo.co.uk/resources/testimonials",
        "h1": "Unverified Testimonials Withdrawn",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "noindex": True,
        "staticBody": """
<p>Carrgo has removed the ratings and testimonials previously shown at this URL because source records and publication consent were not available for independent verification.</p>
<p>This address remains available as a correction record. <a href="/get-a-quote/">Request a shipment-specific freight quote</a>.</p>
"""
    },
    "/tools/cost-calculator": {
        "title": "Free Port Delay Cost Calculator | Carrgo",
        "description": "Calculate the cost of port delays: demurrage, detention, storage and lost sales. Free importer cost calculator for UK container ports.",
        "keywords": "importer cost calculator, demurrage calculator, port delay costs, detention costs, container storage costs",
        "canonical": "https://www.carrgo.co.uk/tools/cost-calculator",
        "h1": "Importer Cost Calculator — Port Delay Cost Estimator",
        "staticBody": """
<h2>Importer readiness checks</h2>
<p>Before booking, check whether your systems hold the customs data a quote needs: <a href="https://www.carrgo.co.uk/business-central-import-duty-landed-cost-readiness/">Business Central import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/salesforce-freight-quote-readiness/">Salesforce freight quote readiness</a> | <a href="https://www.carrgo.co.uk/sap-business-one-import-duty-landed-cost-readiness/">SAP Business One import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/shipstation-uk-customs-delay-check/">ShipStation UK customs-delay check</a> | <a href="https://www.carrgo.co.uk/squarespace-import-duties-ddp-tariff-uk-sellers/">Squarespace import duties and DDP guide for UK sellers</a>.</p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/tools/port-comparison": {
        "title": "Port Comparison Tool | UK & Ireland Ports | Carrgo",
        "description": "Compare health scores, wait times, forecasts and capacity across all 18 UK & Ireland ports. Free port comparison tool. No subscription required.",
        "keywords": "port comparison, uk port comparison, compare port health scores, port congestion comparison",
        "canonical": "https://www.carrgo.co.uk/tools/port-comparison",
        "h1": "Port Comparison Tool — UK &amp; Ireland Port Intelligence",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/felixstowe": {
        "title": "Felixstowe Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Felixstowe port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "felixstowe port intelligence, felixstowe port congestion, felixstowe delays, port health score felixstowe",
        "canonical": "https://www.carrgo.co.uk/ports/felixstowe",
        "h1": "Felixstowe Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/southampton": {
        "title": "Southampton Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Southampton port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "southampton port intelligence, southampton port congestion, southampton delays, port health score southampton",
        "canonical": "https://www.carrgo.co.uk/ports/southampton",
        "h1": "Southampton Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/london-gateway": {
        "title": "London Gateway Port Intelligence | Health Score & Forecasts | Carrgo",
        "description": "Evidence-led London Gateway port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "london gateway port intelligence, london gateway port congestion, london gateway delays",
        "canonical": "https://www.carrgo.co.uk/ports/london-gateway",
        "h1": "London Gateway Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/liverpool": {
        "title": "Liverpool Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Liverpool port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "liverpool port intelligence, liverpool port congestion, liverpool delays, port health score liverpool",
        "canonical": "https://www.carrgo.co.uk/ports/liverpool",
        "h1": "Liverpool Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/bristol": {
        "title": "Bristol Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Bristol port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "bristol port intelligence, bristol port congestion, bristol delays, avonmouth port status",
        "canonical": "https://www.carrgo.co.uk/ports/bristol",
        "h1": "Bristol Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/tilbury": {
        "title": "Tilbury Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Tilbury port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "tilbury port intelligence, tilbury port congestion, tilbury delays, thames port status",
        "canonical": "https://www.carrgo.co.uk/ports/tilbury",
        "h1": "Tilbury Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/immingham": {
        "title": "Immingham Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Immingham port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "immingham port intelligence, immingham port congestion, humber port delays, port health score immingham",
        "canonical": "https://www.carrgo.co.uk/ports/immingham",
        "h1": "Immingham Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/grangemouth": {
        "title": "Grangemouth Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Grangemouth port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "grangemouth port intelligence, grangemouth port congestion, scotland port delays, port health score grangemouth",
        "canonical": "https://www.carrgo.co.uk/ports/grangemouth",
        "h1": "Grangemouth Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/holyhead": {
        "title": "Holyhead Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Holyhead port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "holyhead port intelligence, holyhead port congestion, irish sea port delays, holyhead ferry status",
        "canonical": "https://www.carrgo.co.uk/ports/holyhead",
        "h1": "Holyhead Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/belfast": {
        "title": "Belfast Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Belfast port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "belfast port intelligence, belfast port congestion, northern ireland port delays, port health score belfast",
        "canonical": "https://www.carrgo.co.uk/ports/belfast",
        "h1": "Belfast Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/larne": {
        "title": "Larne Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Larne port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "larne port intelligence, larne port congestion, larne harbour status, northern ireland ferry delays",
        "canonical": "https://www.carrgo.co.uk/ports/larne",
        "h1": "Larne Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/londonderry": {
        "title": "Londonderry Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Londonderry port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "londonderry port intelligence, derry port congestion, foyle port status, northern ireland port delays",
        "canonical": "https://www.carrgo.co.uk/ports/londonderry",
        "h1": "Londonderry Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/dublin": {
        "title": "Dublin Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Dublin port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "dublin port intelligence, dublin port congestion, ireland port delays, port health score dublin",
        "canonical": "https://www.carrgo.co.uk/ports/dublin",
        "h1": "Dublin Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/cork": {
        "title": "Cork Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Cork port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "cork port intelligence, cork port congestion, ireland port delays, ringaskiddy port status",
        "canonical": "https://www.carrgo.co.uk/ports/cork",
        "h1": "Cork Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/rosslare-europort": {
        "title": "Rosslare Europort Intelligence | Health Score & Forecasts | Carrgo",
        "description": "Evidence-led Rosslare Europort port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "rosslare europort intelligence, rosslare port congestion, ireland ferry delays, brexit bypass routes",
        "canonical": "https://www.carrgo.co.uk/ports/rosslare-europort",
        "h1": "Rosslare Europort Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/shannon-foynes": {
        "title": "Shannon Foynes Port Intelligence | Health Score & Forecasts | Carrgo",
        "description": "Evidence-led Shannon Foynes port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "shannon foynes port intelligence, limerick port congestion, ireland port delays, foynes port status",
        "canonical": "https://www.carrgo.co.uk/ports/shannon-foynes",
        "h1": "Shannon Foynes Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/ports/waterford": {
        "title": "Waterford Port Intelligence | Health Score, Forecasts & Delays | Carrgo",
        "description": "Evidence-led Waterford port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": "waterford port intelligence, waterford port congestion, ireland port delays, belview port status",
        "canonical": "https://www.carrgo.co.uk/ports/waterford",
        "h1": "Waterford Port Intelligence — Health Score &amp; Forecasts",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/about": {
        "title": "About Carrgo | UK Freight Forwarder | Carrgo",
        "description": "Carrgo coordinates sea, air, road and rail freight, customs support and delivery for UK and Ireland importers and exporters.",
        "keywords": "about carrgo, freight forwarder bolton, manchester logistics company, carrgo team",
        "canonical": "https://www.carrgo.co.uk/about",
        "h1": "About Carrgo — UK Freight Forwarder Based in Bolton",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/results": {
        "title": "Results Page Correction | Carrgo",
        "description": "Carrgo has withdrawn unverified client totals and outcome figures pending source records and publication consent.",
        "keywords": "",
        "canonical": "https://www.carrgo.co.uk/results",
        "h1": "Unverified Client Claims Withdrawn",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "noindex": True,
        "staticBody": """
<p>Carrgo has removed the client totals and outcome figures previously shown at this URL because source records and publication consent were not available for independent verification.</p>
<p>This address remains available as a correction record. <a href="/get-a-quote/">Request a shipment-specific freight quote</a>.</p>
"""
    },
    "/contact": {
        "title": "Contact Carrgo | Freight Forwarding Support | Carrgo",
        "description": "Contact Carrgo about a shipment-specific freight quote, customs requirements or shipment planning. Email support@carrgo.co.uk or use the online forms.",
        "keywords": "contact carrgo, freight quote uk, bolton freight contact, manchester shipping company",
        "canonical": "https://www.carrgo.co.uk/contact",
        "h1": "Contact Carrgo — Freight Forwarding Support",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>How to contact Carrgo</h2>
<p>Email <a href="mailto:support@carrgo.co.uk">support@carrgo.co.uk</a> or use the <a href="https://www.carrgo.co.uk/get-a-quote/">online quote form</a>. Carrgo is a UK freight forwarder for commercial importers and exporters, coordinating sea, air, road and rail freight with customs clearance and final delivery.</p>
<h2>What to include in your message</h2>
<p>For a shipment-specific quote, include the origin and destination, a description of the goods, approximate weight and dimensions or pallet count, the Incoterm if agreed, and your cargo-ready date. For customs questions, include the commodity code if known and whether the goods are for Great Britain or Northern Ireland. That detail lets Carrgo itemise freight, customs scope and delivery charges instead of estimating from a headline rate.</p>
<p>Compare <a href="https://www.carrgo.co.uk/services/">freight services</a>, <a href="https://www.carrgo.co.uk/routes/">shipping routes to and from the UK</a> and <a href="https://www.carrgo.co.uk/services/customs-clearance/">UK customs clearance</a> before you get in touch.</p>
<h2>Quote form</h2>
<p>Send the basics below, or email <a href="mailto:support@carrgo.co.uk">support@carrgo.co.uk</a>. Carrgo will ask for any extra shipment details after your enquiry arrives.</p>
<form data-static-quote-form action="https://formsubmit.co/support@carrgo.co.uk" method="POST">
<input type="hidden" name="_subject" value="New Freight Quote Enquiry - Carrgo Website">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="source_page" value="/contact/">
<p><label>Origin <input name="origin" required placeholder="City, country or supplier"></label></p>
<p><label>Destination <input name="destination" required placeholder="UK address, city or port"></label></p>
<p><label>Goods <input name="goods" required placeholder="Furniture, cartons, machinery"></label></p>
<p><label>Approximate weight / volume <input name="weight_volume" required placeholder="600 kg / 4 CBM"></label></p>
<p><label>Dimensions <input name="dimensions" placeholder="Pallet/carton size or I am not sure"></label></p>
<p><label>Name <input name="name" required autocomplete="name"></label></p>
<p><label>Email <input name="email" type="email" required autocomplete="email"></label></p>
<p><label>Phone <input name="phone" type="tel" autocomplete="tel"></label></p>
<p><button type="submit">Request a freight quote</button></p>
</form>
"""
    },
    "/get-a-quote": {
        "title": "Freight Quote UK: What to Send for an Itemised Price",
        "description": "Request a shipment-specific UK freight quote for sea, air, road or rail. Supply the route, goods, weight or volume and timing.",
        "keywords": "freight quote uk, shipping quote, get a freight quote, import quote uk, export quote",
        "canonical": "https://www.carrgo.co.uk/get-a-quote",
        "h1": "Get a Freight Quote — UK Import &amp; Export Shipping",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "staticBody": """
<h2>Request a shipment-specific freight quote</h2>
<p>Carrgo quotes per shipment because freight rates and transit times change with carrier capacity. A complete quote itemises collection, international freight, UK customs clearance, duty and import VAT handling where in scope, and final delivery, and states the exclusions and quote validity before you commit.</p>
<h2>Details that make the quote accurate</h2>
<ul>
<li>Origin: supplier collection point or port, and the country of origin</li>
<li>Destination: UK delivery postcode, warehouse, shop, site or fulfilment centre</li>
<li>Cargo: description, commodity code if known, weight, dimensions, pallet or carton count</li>
<li>Terms: Incoterm agreed with the supplier (EXW, FOB, DAP or DDP) and who is importer of record</li>
<li>Timing: cargo-ready date and any delivery deadline</li>
</ul>
<p>Not sure of the dimensions or equipment type yet? Say so in the form and Carrgo will quote on the information available, then confirm before booking. Compare <a href="https://www.carrgo.co.uk/services/sea-freight/">sea freight</a>, <a href="https://www.carrgo.co.uk/services/air-freight/">air freight</a>, <a href="https://www.carrgo.co.uk/routes/china-to-uk/">China to UK shipping</a> and <a href="https://www.carrgo.co.uk/services/ddp-shipping-uk/">DDP versus DAP</a>, or email <a href="mailto:support@carrgo.co.uk">support@carrgo.co.uk</a>.</p>
<h2>Quote form</h2>
<p>Send the basics below, or email <a href="mailto:support@carrgo.co.uk">support@carrgo.co.uk</a>. Carrgo will ask for any extra shipment details after your enquiry arrives.</p>
<form data-static-quote-form action="https://formsubmit.co/support@carrgo.co.uk" method="POST">
<input type="hidden" name="_subject" value="New Freight Quote Enquiry - Carrgo Website">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="source_page" value="/get-a-quote/">
<p><label>Origin <input name="origin" required placeholder="City, country or supplier"></label></p>
<p><label>Destination <input name="destination" required placeholder="UK address, city or port"></label></p>
<p><label>Goods <input name="goods" required placeholder="Furniture, cartons, machinery"></label></p>
<p><label>Approximate weight / volume <input name="weight_volume" required placeholder="600 kg / 4 CBM"></label></p>
<p><label>Dimensions <input name="dimensions" placeholder="Pallet/carton size or I am not sure"></label></p>
<p><label>Name <input name="name" required autocomplete="name"></label></p>
<p><label>Email <input name="email" type="email" required autocomplete="email"></label></p>
<p><label>Phone <input name="phone" type="tel" autocomplete="tel"></label></p>
<p><button type="submit">Request a freight quote</button></p>
</form>
"""
    },
    "/squarespace-import-duties-ddp-tariff-uk-sellers": {
        "title": "Squarespace Import Duties & DDP for UK Sellers | Carrgo",
        "description": "Squarespace doesn't clear UK customs for you. Learn how import duties, DDP/DDU choices and HS codes work for UK sellers — plus the practical workarounds.",
        "keywords": "squarespace import duties uk, squarespace ddp ddu, uk import duty squarespace, hs codes squarespace, uk customs ecommerce sellers",
        "canonical": "https://www.carrgo.co.uk/squarespace-import-duties-ddp-tariff-uk-sellers",
        "h1": "Squarespace Import Duties, DDP and Tariff Workarounds for UK Sellers",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Squarespace Import Duties, DDP and Tariff Workarounds for UK Sellers",
                "url": "https://www.carrgo.co.uk/squarespace-import-duties-ddp-tariff-uk-sellers",
                "description": "Squarespace handles your storefront — it doesn't clear UK customs for you. Guide to import duties, DDP/DDU choices and HS codes for UK Squarespace sellers.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/shipstation-uk-customs-delay-check": {
        "title": "ShipStation UK Customs-Delay Check for Sellers | Carrgo",
        "description": "Shipping into the UK via ShipStation? One missing HS code can park your parcel at the border. Send Carrgo your export for a customs-delay risk check.",
        "keywords": "shipstation uk customs, shipstation customs delay, uk import hs code check, shipstation uk sellers, uk customs clearance check",
        "canonical": "https://www.carrgo.co.uk/shipstation-uk-customs-delay-check",
        "h1": "ShipStation sellers shipping to the UK: check customs-delay risk before you print the label",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "ShipStation sellers shipping to the UK: check customs-delay risk before you print the label",
                "url": "https://www.carrgo.co.uk/shipstation-uk-customs-delay-check",
                "description": "Shipping into the UK via ShipStation? Send Carrgo your ShipStation export and we check destination, HS codes, country of origin, declared values, weights and documents for UK customs-delay risk.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/business-central-import-duty-landed-cost-readiness": {
        "title": "Import Duty & Landed Cost for Business Central | Carrgo",
        "description": "If purchase invoices live in Business Central but customs data doesn't, margins are guessing. Carrgo reviews the nine inputs behind your UK landed cost.",
        "keywords": "business central import duty, dynamics 365 landed cost, uk landed cost readiness, business central customs data, uk import duty review",
        "canonical": "https://www.carrgo.co.uk/business-central-import-duty-landed-cost-readiness",
        "h1": "Import Duty &amp; Landed Cost Readiness for Business Central Users",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Import Duty & Landed Cost Readiness for Business Central Users",
                "url": "https://www.carrgo.co.uk/business-central-import-duty-landed-cost-readiness",
                "description": "If your purchase invoices live in Dynamics 365 Business Central but your customs data doesn't, your margins are guessing. Carrgo reviews the nine inputs that decide your UK landed cost.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/salesforce-freight-quote-readiness": {
        "title": "Freight Quote Readiness for Salesforce Teams | Carrgo",
        "description": "Half of freight enquiries can't be quoted on first touch. Carrgo scores each Salesforce enquiry on nine fields and hands reps a missing-data checklist.",
        "keywords": "salesforce freight quote, freight quote readiness, uk freight enquiries salesforce, customs risk check, freight forwarder uk",
        "canonical": "https://www.carrgo.co.uk/salesforce-freight-quote-readiness",
        "h1": "Freight Quote Readiness for Salesforce Teams",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Freight Quote Readiness for Salesforce Teams",
                "url": "https://www.carrgo.co.uk/salesforce-freight-quote-readiness",
                "description": "Half of freight enquiries can't be quoted on first touch. Carrgo's readiness review scores each enquiry on nine fields and hands your reps a missing-data checklist, a customs-risk flag and the next best action.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/sap-business-one-import-duty-landed-cost-readiness": {
        "title": "Import Duty & Landed Cost for SAP Business One | Carrgo",
        "description": "SAP Business One runs your purchasing — but missing HS codes and Incoterms break landed cost. Carrgo reviews your import data readiness and flags gaps.",
        "keywords": "sap business one import duty, sap b1 landed cost, uk landed cost readiness, sap business one customs data, uk import duty review",
        "canonical": "https://www.carrgo.co.uk/sap-business-one-import-duty-landed-cost-readiness",
        "h1": "Import Duty &amp; Landed Cost Readiness for SAP Business One",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "structuredData": [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": "Import Duty & Landed Cost Readiness for SAP Business One",
                "url": "https://www.carrgo.co.uk/sap-business-one-import-duty-landed-cost-readiness",
                "description": "SAP Business One runs your purchasing — but if HS codes, Incoterms and freight costs aren't captured cleanly, your landed cost is wrong. Carrgo reviews your import data readiness.",
                "publisher": {
                    "@type": "Organization",
                    "name": "CARRGO FREIGHT LTD",
                    "url": "https://www.carrgo.co.uk"
                }
            }
        ]
    },
    "/sitemap": {
        "title": "Sitemap | Carrgo Freight Solutions | All Pages",
        "description": "Sitemap of Carrgo Freight Solutions: browse services, trade routes, ports, guides, resources and company pages.",
        "keywords": "carrgo sitemap, freight forwarder pages, website map carrgo",
        "canonical": "https://www.carrgo.co.uk/sitemap",
        "h1": "Sitemap — Carrgo Freight Solutions",
        "staticBody": """
<h2>Key freight service pages</h2>
<p><a href="https://www.carrgo.co.uk/cargo-shipping-company/">Cargo Shipping Company UK</a> helps UK importers and exporters compare cargo shippers, freight forwarding, customs clearance and delivery from one team.</p>
<h2>Guides, Manchester and readiness pages</h2>
<p><a href="https://www.carrgo.co.uk/guides/">UK import guides</a> | <a href="https://www.carrgo.co.uk/blog/sea-freight-costs-2026.html">Sea freight costs 2026</a> | <a href="https://www.carrgo.co.uk/blog/uk-customs-clearance-process-2026.html">UK customs clearance process 2026</a> | <a href="https://www.carrgo.co.uk/freight-forwarder-manchester/">Freight forwarder Manchester</a> | <a href="https://www.carrgo.co.uk/customs-clearance-manchester/">Customs clearance Manchester</a> | <a href="https://www.carrgo.co.uk/services/break-bulk-project-cargo/">Break-bulk and project cargo</a> | <a href="https://www.carrgo.co.uk/resources/china-uk-rates-july-2026/">China-UK shipping rates July 2026</a></p>
<p><a href="https://www.carrgo.co.uk/business-central-import-duty-landed-cost-readiness/">Business Central import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/salesforce-freight-quote-readiness/">Salesforce freight quote readiness</a> | <a href="https://www.carrgo.co.uk/sap-business-one-import-duty-landed-cost-readiness/">SAP Business One import duty and landed-cost readiness</a> | <a href="https://www.carrgo.co.uk/shipstation-uk-customs-delay-check/">ShipStation UK customs-delay check</a> | <a href="https://www.carrgo.co.uk/squarespace-import-duties-ddp-tariff-uk-sellers/">Squarespace import duties and DDP guide for UK sellers</a></p>
""",
        "ogImage": "https://www.carrgo.co.uk/og-image.png"
    },
    "/privacy": {
        "title": "Privacy Policy | Carrgo Freight Solutions | Data Protection",
        "description": "Carrgo Freight Solutions privacy policy. Learn how we collect, use, and protect your personal data. GDPR compliant. Your data is safe with us.",
        "keywords": "privacy policy carrgo, data protection, gdpr freight",
        "canonical": "https://www.carrgo.co.uk/privacy",
        "h1": "Privacy Policy — Carrgo Freight Solutions",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "noindex": True
    },
    "/terms": {
        "title": "Terms of Service | Carrgo Freight Solutions | Shipping Terms",
        "description": "Carrgo Freight Solutions terms of service. Read our shipping terms, conditions, and liability policies. Transparent freight forwarding terms.",
        "keywords": "terms of service carrgo, shipping terms, freight terms conditions",
        "canonical": "https://www.carrgo.co.uk/terms",
        "h1": "Terms of Service — Carrgo Freight Solutions",
        "ogImage": "https://www.carrgo.co.uk/og-image.png",
        "noindex": True
    }
}

# Port intelligence pages must never imply that synthetic client-side sample
# values are measured operational data. Keep static metadata aligned with the
# evidence-led tracker; unknown is not the same as normal operations.
ROUTES["/tools/port-comparison"].update({
    "title": "UK & Ireland Port Evidence Comparison | Carrgo",
    "description": "Compare evidence coverage for 17 UK and Ireland ports. Unverified waiting times, queues, berth utilisation, scores and forecasts are shown as unknown.",
    "keywords": "UK port status evidence, Ireland port notices, port congestion evidence, shipping disruption notices",
    "h1": "UK &amp; Ireland Port Evidence Comparison",
    "staticBody": """
<h2>Current numerical measurements are unverified</h2>
<p>Carrgo withholds untraceable health scores, waiting times, vessel queues, berth utilisation and forecasts. Unknown does not mean normal operations.</p>
<p><a href="/resources/port-congestion-tracker/">View dated port evidence and source limitations</a>.</p>
""",
})

PORT_EVIDENCE_NAMES = {
    "felixstowe": "Felixstowe", "southampton": "Southampton", "london-gateway": "London Gateway",
    "liverpool": "Liverpool", "bristol": "Bristol", "tilbury": "Tilbury", "immingham": "Immingham",
    "grangemouth": "Grangemouth", "holyhead": "Holyhead", "belfast": "Belfast", "larne": "Larne",
    "londonderry": "Londonderry", "dublin": "Dublin", "cork": "Cork",
    "rosslare-europort": "Rosslare Europort", "shannon-foynes": "Shannon Foynes", "waterford": "Waterford",
}
for slug, port_name in PORT_EVIDENCE_NAMES.items():
    route = f"/ports/{slug}"
    ROUTES[route].update({
        "title": f"{port_name} Port Status Evidence | Carrgo",
        "description": f"Evidence-led {port_name} port status page. Unverified waiting times, vessel queues, berth utilisation, scores and forecasts remain unknown.",
        "keywords": f"{port_name} port status, {port_name} port notices, {port_name} shipping disruption, {port_name} freight quote",
        "h1": f"{port_name} Port Status Evidence",
        "staticBody": f"""
<h2>Current congestion measurements: unknown</h2>
<p>No comparable, timestamped primary measurement has been verified for {port_name} port-wide waiting time, vessel queues, berth utilisation or congestion. Unknown does not mean normal operations.</p>
<p>Evidence basis: dated primary notices only; last full port-evidence refresh 31 Dec 2026 (VesselAPI quota 148/150 used, resets 18 Jan 2027 — freshness capped until then, no figure is estimated to fill the gap).</p><p><a href="/resources/port-congestion-tracker/">Check dated primary notices and limitations</a>, read the <a href="/resources/uk-port-congestion-report/">UK port congestion report archive (31 Dec 2026)</a>, or <a href="/get-a-quote/">ask about a shipment through {port_name}</a>.</p>
""",
    })


# --- Internal-pages improvement (approved 25 Dec 2026) ---
# Answer-first sections and lists for thin money/service/hub pages, using
# only facts already stated on the site (titles/descriptions above).
# No prices, transit times or statistics are added here.
def _append_body(route, html):
    body = ROUTES[route].get("staticBody", "") or ""
    if "data-internal-pages-20261225" in body:
        return
    ROUTES[route]["staticBody"] = body + html

_append_body("/services/sea-freight", """
<section data-internal-pages-20261225="sea-freight">
<h2>Sea freight to the UK: FCL, LCL and bulk cargo</h2>
<p>Sea freight suits volume cargo from China, Europe and the USA. Carrgo coordinates collection, freight booking, UK customs clearance and final delivery, with each cost itemised in the quote before you commit.</p>
<ul>
<li><strong>FCL (full container load):</strong> a whole container for larger orders.</li>
<li><strong>LCL (shared container space):</strong> part of a container for smaller orders.</li>
<li><strong>Bulk and oversized cargo:</strong> loads that do not fit a standard container.</li>
<li><strong>Customs and delivery:</strong> UK import declarations and delivery to a warehouse, shop, site or fulfilment centre.</li>
</ul>
<p>Compare <a href="/routes/china-to-uk/">China to UK shipping</a>, <a href="/routes/usa-to-uk/">USA to UK shipping</a> and <a href="/routes/india-to-uk/">India to UK shipping</a>, read <a href="/blog/sea-freight-fcl-lcl-port-delay-guide/">FCL vs LCL and port-delay planning</a> and <a href="/blog/ocean-freight-shipping-costs-surcharges/">why the quoted ocean rate is rarely the final cost</a>, then <a href="/get-a-quote/">request an itemised sea freight quote</a> with origin, destination, weight and dimensions.</p>
</section>
""")

_append_body("/services/air-freight", """
<section data-internal-pages-20261225="air-freight">
<h2>What a door-to-door air freight quote should itemise</h2>
<ul>
<li>Supplier collection and airport handling.</li>
<li>Air carriage and airway bill documentation.</li>
<li>UK customs clearance, including duty and import VAT handling where in scope.</li>
<li>Tracking and final delivery to your warehouse, office, site or fulfilment centre.</li>
<li>Exclusions, such as storage or specialist handling, stated before you commit.</li>
</ul>
<p>Read <a href="/blog/air-freight-services-when-to-use-air-cargo/">when speed justifies the cost of air cargo</a> before booking.</p>
</section>
""")

_append_body("/services/road-freight", """
<section data-internal-pages-20261225="road-freight">
<h2>European road freight routes</h2>
<p>Road freight suits European loads where collection, customs and final delivery are planned together. Carrgo quotes FTL (full truckload) and LTL (part-load) transport per shipment.</p>
<ul>
<li><a href="/routes/germany-to-uk/">Germany to UK</a>, <a href="/routes/netherlands-to-uk/">Netherlands to UK</a> and <a href="/routes/france-to-uk/">France to UK</a> road freight.</li>
<li><a href="/routes/italy-to-uk/">Italy to UK</a>, <a href="/routes/poland-to-uk/">Poland to UK</a>, <a href="/routes/spain-to-uk/">Spain to UK</a> and <a href="/routes/belgium-to-uk/">Belgium to UK</a> road freight and groupage.</li>
<li>Exports: <a href="/routes/uk-to-france/">UK to France</a> and <a href="/routes/uk-to-belgium/">UK to Belgium</a>, with export and import customs coordinated.</li>
<li><a href="/services/customs-clearance/">UK customs clearance</a> and final delivery included in the same itemised quote where in scope.</li>
</ul>
</section>
""")

_append_body("/services", """
<section data-internal-pages-20261225="services-hub">
<h2>All Carrgo freight services</h2>
<ul>
<li><a href="/services/sea-freight/">Sea freight</a> — FCL, LCL and bulk cargo with customs and delivery.</li>
<li><a href="/services/air-freight/">Air freight</a> — door-to-door air cargo for urgent and high-value goods.</li>
<li><a href="/services/road-freight/">Road freight</a> — FTL and LTL haulage between the UK and Europe.</li>
<li><a href="/services/rail-freight-china-uk/">Rail freight China to UK</a> — a middle option where route and cargo suit it.</li>
<li><a href="/services/customs-clearance/">Customs clearance</a> — import and export declarations, duty and VAT.</li>
<li><a href="/services/door-to-door/">Door-to-door freight</a> — supplier collection to final delivery.</li>
<li><a href="/services/container-shipping/">Container shipping</a> — 20ft, 40ft and high-cube FCL and LCL options.</li>
<li><a href="/services/logistics/">Logistics</a> — consolidation, multi-modal transport and final delivery in one plan.</li>
<li><a href="/services/warehousing/">Warehousing</a> — storage, pick and pack and fulfilment.</li>
<li><a href="/services/amazon-fba-freight/">Amazon FBA freight</a> — prep, labelling, customs and booked delivery.</li>
<li><a href="/services/ddp-shipping-uk/">DDP shipping to the UK</a> — who is importer of record, DDP vs DAP.</li>
<li><a href="/services/break-bulk-project-cargo/">Break-bulk and project cargo</a> — oversized loads that do not fit a container.</li>
</ul>
<h2>Exports from the UK</h2>
<ul>
<li><a href="/routes/uk-to-france/">UK to France</a> and <a href="/routes/uk-to-belgium/">UK to Belgium</a> road freight.</li>
<li><a href="/routes/uk-to-pakistan/">UK to Pakistan</a> and <a href="/routes/uk-to-india/">UK to India</a> sea and air freight.</li>
</ul>
<p>New to freight forwarding? Read <a href="/blog/freight-forwarding-services-explained/">what is included in freight forwarding services</a>, <a href="/blog/how-to-choose-cargo-shipping-company/">how to choose a cargo shipping company</a> and <a href="/blog/cargo-shipping-guide-uk-importers/">the cargo shipping guide for UK importers</a>.</p>
</section>
""")

_append_body("/resources/industries", """
<section data-internal-pages-20261225="industries-hub">
<h2>Freight by industry</h2>
<p>Each sector page explains the cargo, handling and customs points Carrgo plans around. The quote is still shipment-specific: origin, destination, goods, weight or volume and timing.</p>
<ul>
<li><a href="/industries/ecommerce/">Ecommerce freight</a> — Amazon FBA prep, labelling and delivery to UK fulfilment centres.</li>
<li><a href="/industries/manufacturing/">Manufacturing freight</a> — raw materials, machinery and components by sea, air and road.</li>
<li><a href="/industries/retail/">Retail freight</a> — stock replenishment, pallet shipping and container loads.</li>
<li><a href="/industries/automotive/">Automotive freight</a> — car parts, tyres, accessories and vehicle components.</li>
<li><a href="/industries/construction/">Construction freight</a> — building materials, machinery and tools for site delivery.</li>
<li><a href="/industries/electronics/">Electronics freight</a> — fragile tech products with protective packaging options.</li>
<li><a href="/industries/medical/">Medical freight</a> — pharmaceutical and healthcare cargo with cold-chain options.</li>
<li><a href="/industries/furniture/">Furniture freight</a> — flat-pack and upholstered goods with wrapping and crating options.</li>
</ul>
</section>
""")

_INDUSTRY_BODY = {
    "/industries/ecommerce": ("Ecommerce and Amazon FBA shipments",
        "Stock imports for online sellers, including Amazon FBA prep, labelling and delivery to UK fulfilment centres, plus direct-to-consumer stock imports.",
        ["Prep and labelling requirements for fulfilment-centre delivery.",
         "Customs clearance and who acts as importer of record.",
         "Delivery booking to the named fulfilment centre."]),
    "/industries/manufacturing": ("Manufacturing shipments",
        "Raw materials, machinery and components moved by sea, air and road, with customs clearance and UK delivery.",
        ["Machinery size and weight, and whether it fits a standard container.",
         "Commodity codes for components and materials.",
         "Delivery to factory, warehouse or site."]),
    "/industries/retail": ("Retail and wholesale shipments",
        "Stock replenishment and wholesale distribution, from pallet shipping to container loads and seasonal surge planning.",
        ["Pallet or container volumes and seasonal timing.",
         "Customs clearance and duty/VAT handling.",
         "Delivery to warehouse or distribution point."]),
    "/industries/automotive": ("Automotive shipments",
        "Car parts, tyres, accessories and vehicle components, with customs clearance and delivery across the UK.",
        ["Part descriptions and commodity codes.",
         "Palletised or containerised volumes.",
         "Delivery to warehouse, workshop or distributor."]),
    "/industries/construction": ("Construction shipments",
        "Building materials, machinery and tools, including flatbed and heavy-haul options for site delivery.",
        ["Load dimensions, weight and site access.",
         "Flatbed or heavy-haul equipment where the load needs it.",
         "Customs clearance for imported materials and machinery."]),
    "/industries/electronics": ("Electronics shipments",
        "Fragile tech products with protective packaging options, customs clearance and insured delivery choices.",
        ["Protective packaging for fragile goods.",
         "Batteries or other cargo needing an acceptance check.",
         "Insurance choices and delivery security."]),
    "/industries/medical": ("Medical and pharmaceutical shipments",
        "Pharmaceutical and healthcare freight with cold-chain options, GDP-aware handling, customs clearance and secure UK delivery.",
        ["Temperature requirements and cold-chain options.",
         "Licences or certificates for controlled products.",
         "Secure delivery and handling requirements."]),
    "/industries/furniture": ("Furniture shipments",
        "Flat-pack and upholstered goods with protective wrapping, crating options and delivery across the UK.",
        ["Flat-pack dimensions or upholstered volume.",
         "Protective wrapping and crating options.",
         "Delivery to warehouse, shop or site."]),
}
for _route, (_h2, _intro, _items) in _INDUSTRY_BODY.items():
    _lis = "".join(f"<li>{i}</li>" for i in _items)
    _append_body(_route, f"""
<section data-internal-pages-20261225="industry">
<h2>{_h2}: what to plan</h2>
<p>{_intro}</p>
<ul>{_lis}</ul>
<p>Compare <a href="/services/">freight services</a> and <a href="/services/customs-clearance/">UK customs clearance</a>, browse <a href="/resources/industries/">all industries Carrgo serves</a>, or <a href="/get-a-quote/">request a shipment-specific quote</a>.</p>
</section>
""")

_append_body("/about", """
<section data-internal-pages-20261225="about">
<h2>What Carrgo does</h2>
<p>Carrgo is a UK freight forwarder for commercial importers and exporters. One team coordinates the movement, paperwork and final delivery instead of separate suppliers for shipping, customs and haulage.</p>
<ul>
<li>Sea, air, road and rail freight, quoted per shipment.</li>
<li>UK customs clearance support for imports and exports.</li>
<li>Supplier collection and final delivery to warehouse, shop, site or fulfilment centre.</li>
<li>Dated UK port evidence, with sources and limitations stated.</li>
</ul>
<p>Compare <a href="/services/">freight services</a> and <a href="/routes/">shipping routes</a>, read <a href="/blog/freight-forwarding-services-explained/">what freight forwarding includes</a>, browse the <a href="/sitemap/">full sitemap</a>, or <a href="/get-a-quote/">request an itemised quote</a>.</p>
</section>
""")

_append_body("/guides/commodity-codes", """
<section data-internal-pages-20261225="commodity-codes">
<h2>Why the commodity code matters</h2>
<p>The commodity code (HS code) for your goods affects the duty rate, import VAT treatment and whether a licence or certificate is needed. A wrong code is a common cause of customs delay.</p>
<ul>
<li>Describe the goods clearly: what they are, what they are made of and what they are for.</li>
<li>Check the code against the UK Trade Tariff before goods move.</li>
<li>Keep the invoice, packing list and code consistent across documents.</li>
<li>Mark anything unknown as unknown rather than guessing.</li>
</ul>
<p>See the <a href="/guides/customs-clearance/">UK customs clearance guide</a>, <a href="/guides/eori-number/">EORI number guide</a> and <a href="/guides/import-vat/">import VAT guide</a>, or <a href="/services/customs-clearance/">ask Carrgo to scope clearance</a> for your shipment.</p>
</section>
""")

_append_body("/services/logistics", """
<section data-internal-pages-20261225="logistics">
<h2>End-to-end logistics in one plan</h2>
<p>Carrgo coordinates freight consolidation, multi-modal transport, customs clearance and final delivery for UK businesses under one shipment plan.</p>
<ul>
<li><strong>Consolidation:</strong> smaller orders combined where the route suits it.</li>
<li><strong>Multi-modal transport:</strong> sea, air, road and rail legs planned together.</li>
<li><strong>Customs clearance:</strong> declarations, duty and VAT handling where in scope.</li>
<li><strong>Final delivery:</strong> warehouse, shop, site or fulfilment centre.</li>
</ul>
<p>Compare <a href="/services/warehousing/">warehousing</a>, <a href="/services/door-to-door/">door-to-door freight</a> and <a href="/services/customs-clearance/">customs clearance</a>, or <a href="/get-a-quote/">request an itemised quote</a>.</p>
</section>
""")

_append_body("/services/container-shipping", """
<section data-internal-pages-20261225="container-shipping">
<h2>Container options: 20ft, 40ft and high cube</h2>
<ul>
<li><strong>FCL:</strong> a full 20ft, 40ft or 40ft high-cube container for larger orders.</li>
<li><strong>LCL:</strong> shared container space for smaller orders, charged on the space used.</li>
<li><strong>Customs and delivery:</strong> UK clearance and delivery itemised in the same quote.</li>
</ul>
<p>Read <a href="/blog/container-shipping-companies-vs-freight-forwarders/">container shipping companies vs freight forwarders</a> and the <a href="/resources/container-size-guide/">container size guide</a>, compare <a href="/services/sea-freight/">sea freight services</a>, or <a href="/get-a-quote/">request a container quote</a>.</p>
</section>
""")

_append_body("/services/warehousing", """
<section data-internal-pages-20261225="warehousing">
<h2>Storage, pick and pack and fulfilment</h2>
<ul>
<li>Short and long-term storage for imported stock.</li>
<li>Pick and pack and inventory management.</li>
<li>Fulfilment services linked to your inbound freight plan.</li>
</ul>
<p>Plan inbound freight and storage together: compare <a href="/services/sea-freight/">sea freight</a>, <a href="/services/logistics/">logistics</a> and <a href="/services/amazon-fba-freight/">Amazon FBA freight</a>, or <a href="/get-a-quote/">ask about your shipment</a>.</p>
</section>
""")

_append_body("/services/amazon-fba-freight", """
<section data-internal-pages-20261225="amazon-fba">
<h2>Amazon FBA freight: prep, customs and booked delivery</h2>
<ul>
<li>Prep and labelling for UK fulfilment-centre requirements.</li>
<li>Customs clearance and importer-of-record checks before goods move.</li>
<li>Booked delivery to the named fulfilment centre.</li>
</ul>
<p>See <a href="/industries/ecommerce/">ecommerce freight</a> and <a href="/services/customs-clearance/">UK customs clearance</a>, or <a href="/get-a-quote/">request an itemised FBA quote</a>.</p>
</section>
""")

_append_body("/services/rail-freight-china-uk", """
<section data-internal-pages-20261225="rail-freight">
<h2>Rail freight from China: when it suits</h2>
<p>Rail via the China-Europe corridor is a middle option between sea and air where the route and cargo suit it. The right choice depends on cargo size, weight, value and deadline.</p>
<ul>
<li>Compare rail against sea FCL/LCL and air on the same itemised scope.</li>
<li>Customs clearance and final UK delivery planned with the rail leg.</li>
<li>Tracking and exclusions stated in the quote before you commit.</li>
</ul>
<p>Compare <a href="/routes/china-to-uk/">all China to UK options</a> and <a href="/services/sea-freight/">sea freight</a>, or <a href="/get-a-quote/">request a shipment-specific quote</a>.</p>
</section>
""")

_append_body("/services/door-to-door", """
<section data-internal-pages-20261225="door-to-door">
<h2>Door-to-door freight, leg by leg</h2>
<ul>
<li>Supplier collection at origin.</li>
<li>Sea, air, road or rail freight, booked per shipment.</li>
<li>UK customs clearance, duty and import VAT handling where in scope.</li>
<li>Final delivery to warehouse, shop, site or fulfilment centre.</li>
</ul>
<p>Read <a href="/blog/door-to-door-cargo-shipping-explained/">door-to-door cargo explained</a>, compare <a href="/services/">all freight services</a>, or <a href="/get-a-quote/">request an itemised door-to-door quote</a>.</p>
</section>
""")

_append_body("/freight-forwarder-manchester", """
<section data-internal-pages-20261225="manchester">
<h2>Services for Manchester and North West importers</h2>
<ul>
<li><a href="/services/sea-freight/">Sea freight</a> through UK ports and <a href="/services/air-freight/">air freight</a> including Manchester Airport.</li>
<li><a href="/services/road-freight/">European road freight</a> and <a href="/services/customs-clearance/">UK customs clearance</a>.</li>
<li>Delivery to warehouses, shops, sites and fulfilment centres across the North West.</li>
</ul>
<p>Read <a href="/blog/how-to-choose-cargo-shipping-company/">how to choose a cargo shipping company</a> or <a href="/get-a-quote/">request a Manchester freight quote</a>.</p>
</section>
""")

_append_body("/cargo-shipping-company", """
<section data-internal-pages-20261225="cargo-company">
<h2>Guides for UK importers</h2>
<ul>
<li><a href="/blog/cargo-shipping-guide-uk-importers/">Cargo shipping: what it means and how to get it right</a>.</li>
<li><a href="/blog/international-freight-forwarding-guide/">International freight forwarding once a border is involved</a>.</li>
<li><a href="/blog/container-shipping-companies-vs-freight-forwarders/">Container shipping companies vs freight forwarders</a>.</li>
</ul>
</section>
""")

_append_body("/routes", """
<section data-internal-pages-20261225="routes-hub">
<h2>Choosing a route</h2>
<p>The best route depends on origin, cargo size, weight, value and deadline. European road freight can reroute between crossings; deep-sea arrivals are tied to the discharge port.</p>
<ul>
<li>Asia: <a href="/routes/china-to-uk/">China</a>, <a href="/routes/vietnam-to-uk/">Vietnam</a>, <a href="/routes/india-to-uk/">India</a> and <a href="/routes/pakistan-to-uk/">Pakistan</a> to the UK.</li>
<li>Europe: <a href="/routes/germany-to-uk/">Germany</a>, <a href="/routes/france-to-uk/">France</a>, <a href="/routes/netherlands-to-uk/">Netherlands</a>, <a href="/routes/italy-to-uk/">Italy</a> and <a href="/routes/poland-to-uk/">Poland</a> to the UK.</li>
<li>Exports: <a href="/routes/uk-to-france/">UK to France</a>, <a href="/routes/uk-to-belgium/">UK to Belgium</a>, <a href="/routes/uk-to-pakistan/">UK to Pakistan</a> and <a href="/routes/uk-to-india/">UK to India</a>.</li>
</ul>
<p>Read <a href="/blog/international-freight-forwarding-guide/">the international freight forwarding guide</a> and <a href="/blog/sea-freight-fcl-lcl-port-delay-guide/">FCL vs LCL and port-delay planning</a> before you book.</p>
</section>
""")

_append_body("/get-a-quote", """
<section data-internal-pages-20261225="quote-guide">
<h2>Before you request a quote</h2>
<p>Read <a href="/blog/accurate-freight-shipping-quote-guide/">getting an accurate freight shipping quote</a> and <a href="/blog/door-to-door-cargo-shipping-explained/">door-to-door cargo explained</a> so quotes are comparable on the same scope.</p>
</section>
""")

_append_body("/contact", """
<section data-internal-pages-20261225="contact-links">
<h2>Useful pages before you get in touch</h2>
<ul>
<li><a href="/blog/accurate-freight-shipping-quote-guide/">Getting an accurate freight shipping quote</a>.</li>
<li><a href="/sitemap/">Full sitemap</a> of Carrgo services, routes and guides.</li>
</ul>
</section>
""")

_append_body("/routes/china-to-uk", """
<section data-internal-pages-20261225="china-guides">
<h2>China to UK guides</h2>
<ul>
<li><a href="/blog/ocean-freight-shipping-costs-surcharges/">Ocean freight costs and surcharges explained</a>.</li>
<li><a href="/blog/air-freight-services-when-to-use-air-cargo/">When air cargo justifies the cost</a>.</li>
</ul>
</section>
""")

_append_body("/routes/usa-to-uk", """
<section data-internal-pages-20261225="usa-guides">
<h2>USA to UK guides</h2>
<ul>
<li><a href="/blog/air-freight-services-when-to-use-air-cargo/">When air cargo justifies the cost</a>.</li>
</ul>
</section>
""")


# --- Weak-pages Packages B/C (owner approved 31 Dec 2026) ---
# Evidence/process depth only: no invented capacity, prices or transit times.
def _append_bc(route, html):
    body = ROUTES[route].get("staticBody", "") or ""
    if "data-weak-pages-bc-20261231" in body:
        return
    ROUTES[route]["staticBody"] = body + html

_append_bc("/services/warehousing", """
<section data-weak-pages-bc-20261231="warehousing">
<h2>What to send for a warehousing quote</h2>
<p>Storage is quoted on the stock itself, not a headline rate. Send: pallet or carton count and dimensions, average and peak stock levels, expected inbound frequency, pick-and-pack order profile, any labelling or rework, and how long stock typically stays. That lets Carrgo itemise receiving, storage, handling and fulfilment separately, so a slow-moving line is not priced like fast-moving stock.</p>
<h2>Documents and stock control</h2>
<p>Inbound stock should arrive with a packing list that matches the cartons, plus the customs entry reference where Carrgo handled clearance, so goods-in can be reconciled against the declaration. Discrepancies found at receiving are reported before stock is put away, not discovered at pick. Inventory is managed so pick-and-pack orders draw on counted stock, and fulfilment is planned with the inbound freight rather than after it lands.</p>
<p>Compare <a href="/services/customs-clearance/">UK customs clearance</a> and <a href="/services/door-to-door/">door-to-door freight</a>, or <a href="/get-a-quote/">request an itemised warehousing quote</a>.</p>
</section>
""")

_append_bc("/services/container-shipping", """
<section data-weak-pages-bc-20261231="container-shipping">
<h2>FCL or LCL: how the choice is made</h2>
<p>Full container load (FCL) suits orders that fill a 20ft, 40ft or 40ft high-cube container, or cargo that should not be co-loaded. Less than container load (LCL) suits smaller orders: you pay for the space used, and the cargo is consolidated with other shipments, which adds handling at both ends. The quote states which basis is used and what consolidation, terminal handling and delivery charges are included, so an LCL price is never compared against an FCL price as if they were the same product.</p>
<h2>What a container quote needs</h2>
<p>Origin port or supplier collection point, UK delivery postcode, cargo description and commodity code if known, weight, dimensions or CBM, Incoterm and ready date. Importing into Great Britain needs a GB EORI number; duty and import VAT handling are itemised with the freight, not left as a surprise after arrival.</p>
<p>See the <a href="/resources/container-size-guide/">container size guide</a> and <a href="/services/sea-freight/">sea freight services</a>, or <a href="/get-a-quote/">request an itemised container quote</a>.</p>
</section>
""")

_append_bc("/services/sea-freight", """
<section data-weak-pages-bc-20261231="sea-freight">
<h2>How a sea freight quote is built</h2>
<p>A sea freight price is a chain, not a single rate: origin collection or port charges, ocean freight, UK terminal handling, customs clearance, duty and import VAT handling, and final delivery. Carrgo itemises each leg in the quote and states what is excluded, so two quotes can be compared line by line. Surcharges that can move between booking and sailing are named in the quote rather than absorbed silently.</p>
<h2>Documents that keep cargo moving</h2>
<p>Commercial invoice, packing list, bill of lading details and the commodity code drive the UK import declaration. Errors in weights, carton counts or commodity codes are the commonest cause of clearance delay, so documents are checked against the cargo description before the vessel arrives, not after it berths. Port conditions at the discharge port are checked against dated evidence before booking.</p>
<p>Check the <a href="/resources/port-congestion-tracker/">UK port evidence tracker</a> and <a href="/guides/customs-clearance/">UK customs clearance guide</a>, or <a href="/get-a-quote/">request an itemised sea freight quote</a>.</p>
</section>
""")

_append_bc("/routes/dublin-ireland", """
<section data-weak-pages-bc-20261231="dublin-ireland">
<h2>Ireland to UK: customs still applies</h2>
<p>Goods moving from Ireland into Great Britain are imports for customs purposes: a GB EORI number, commodity code, value and origin are needed for the declaration, and duty and import VAT treatment depends on the goods and any preference claimed. Northern Ireland movements follow different rules from Great Britain movements, so the quote states which regime your shipment is planned under. Send origin, delivery postcode, goods description, weight, dimensions, Incoterm and ready date for an itemised quote.</p>
<p>See <a href="/services/customs-clearance/">UK customs clearance</a> and <a href="/routes/belfast-northern-ireland/">Belfast and Northern Ireland freight</a>.</p>
</section>
""")

_append_bc("/routes/uae-to-uk", """
<section data-weak-pages-bc-20261231="uae-to-uk">
<h2>UAE to UK: what the quote itemises</h2>
<p>Sea freight from UAE gateways such as Jebel Ali is quoted as a chain: origin handling, ocean freight, UK terminal handling, customs clearance, duty and import VAT handling, and final delivery. Re-exported goods need particular care with origin and value evidence, because duty treatment follows the goods' origin, not the port they sailed from. Send supplier or port of loading, delivery postcode, commodity code if known, weight, dimensions or CBM, Incoterm and ready date.</p>
<p>Compare <a href="/services/sea-freight/">sea freight</a> and <a href="/services/customs-clearance/">UK customs clearance</a>, or <a href="/get-a-quote/">request an itemised quote</a>.</p>
</section>
""")

_append_bc("/routes/spain-to-uk", """
<section data-weak-pages-bc-20261231="spain-to-uk">
<h2>Spain to UK: road, ferry and customs</h2>
<p>Spain to UK freight is planned around the crossing and the customs entry together: goods need a GB EORI number, commodity code, value and origin for the UK declaration, and preference claims need the right origin evidence. The quote itemises collection, crossing, clearance, duty and import VAT handling, and delivery, and states what is excluded. Send collection point, delivery postcode, goods description, weight, dimensions, Incoterm and ready date.</p>
<p>See <a href="/services/road-freight/">road freight</a> and the <a href="/guides/customs-clearance/">UK customs clearance guide</a>, or <a href="/get-a-quote/">request an itemised quote</a>.</p>
</section>
""")

# Port hub links: every port evidence page linked from the comparison tool.
_port_links = "".join(
    f'<li><a href="/ports/{slug}/">{name} port status evidence</a></li>'
    for slug, name in PORT_EVIDENCE_NAMES.items())
_append_body("/tools/port-comparison", f"""
<section data-internal-pages-20261225="port-hub">
<h2>Port evidence pages</h2>
<ul>{_port_links}</ul>
<p>Each page states what is verified and what remains unknown. Unknown does not mean normal operations.</p>
</section>
""")


STATIC_REDIRECTS = {
    "/port-intelligence": "/resources/port-congestion-tracker",
    "/port-comparison": "/tools/port-comparison",
    "/cost-calculator": "/tools/cost-calculator",
    "/freight-quote": "/get-a-quote",
    "/air-freight": "/services/air-freight",
    "/services/air-cargo": "/services/air-freight",
    "/sea-freight": "/services/sea-freight",
    "/freight-forwarding": "/services",
    "/services/freight-forwarding": "/services",
    "/cargo-shippers": "/cargo-shipping-company",
    "/ports/bristolport.html": "/ports/bristol",
    "/ports/shenzhenport": "/routes/china-to-uk",
    "/routes/germanytolondon.html": "/routes/germany-to-uk",
    "/route-support/spainshippingtime.html": "/routes/spain-to-uk",
    "/ports/dublin-port": "/ports/dublin",
    "/ports/busan-port": "/routes/china-to-uk",
    "/route-support/turkey-shipping-cost.html": "/routes/turkey-to-uk",
    "/results.html": "/results",
    "/industries": "/resources/industries",
    "/industries/": "/resources/industries",
    "/assets/downloads/carrgo-uk-import-cost-tracker.xlsx/": "/tools/cost-calculator",
    "/routes/ireland-to-uk": "/routes/dublin-ireland",
    "/industries/startupimportlogistics.html": "/services/door-to-door",
    "/authors/adam-hayes": "/about",
    "/tools": "/tools/cost-calculator",
    "/tools/": "/tools/cost-calculator",
    "/leads/requestcallback": "/contact",
    "/problems/importdutyexplained.html": "/resources/post-brexit-customs-guide",
    "/resources/uk-import-customs-clearance-guide": "/resources/post-brexit-customs-guide",
    "/route-support/polandshippingtime.html": "/routes/poland-to-uk",
    "/services/expressfreight": "/services/air-freight",
    "/ports/hamburgport": "/routes/germany-to-uk",
    "/leads/palletquote": "/get-a-quote",
    "/route-support/uaeshippingtime.html": "/routes/uae-to-uk",
    "/services/seaandwarehousing.html": "/services/sea-freight",
    "/blog/china-uk-shipping-time-2026.html/": "/routes/china-to-uk",
    "/routes/northern-ireland-to-uk": "/routes/belfast-northern-ireland",
    "/ourprocess": "/resources/our-process",
    "/services/railandwarehousing.html": "/services/rail-freight-china-uk",
    "/leads/container-release": "/get-a-quote",
    "/ports/marseilleport": "/routes/france-to-uk",
    "/route-support/polandshippingcost": "/routes/poland-to-uk",
    "/routes/polandtomanchester": "/routes/poland-to-uk",
    "/ports/dubaitolondon": "/routes/uae-to-uk",
    "/services/roadandcustoms": "/services/road-freight",
    "/services/doortodoor": "/services/door-to-door",
    "/leads/containerquote": "/get-a-quote",
    "/ports/bangkoktolondon": "/routes",
    "/ports/shanghaitofelixstowe": "/routes/china-to-uk",
    "/routes/chinatomanchester": "/routes/china-to-uk",
    "/ports/barcelonaport": "/routes/spain-to-uk",
    "/freightforwarderuk": "/services",
    "/keywords/cheapseafreight": "/services/sea-freight",
    "/guides/freightdocuments": "/resources/shipping-guides",
    "/trust/whyswitch": "/results",
    "/route-support/usacustomsclearance": "/routes/usa-to-uk",
    "/services/amazonfba": "/services/amazon-fba-freight",
    "/ports/jebelaliport": "/routes/uae-to-uk",
    "/routes/vietnamtomanchester": "/routes/vietnam-to-uk",
    "/route-support/netherlandsshippingcost": "/routes/netherlands-to-uk",
    "/ports/shenzhentolondon": "/routes/china-to-uk",
    "/ports/amsterdamport": "/routes/netherlands-to-uk",
    "/routes/netherlandstomanchester": "/routes/netherlands-to-uk",
    "/freightfaqs": "/resources/freight-faqs",
    "/services/seaandwarehousing": "/services/sea-freight",
    "/services/expressandcustoms": "/services/air-freight",
    "/routes/spaintolondon": "/routes/spain-to-uk",
    "/routes/chinatosouthampton": "/routes/china-to-uk",
    "/keywords/containershippingcost": "/services/sea-freight",
    "/ports/singaporeport": "/routes",
    "/ports/shanghaiport": "/routes/china-to-uk",
    "/ports/antwerpport": "/routes/netherlands-to-uk",
    "/services/seaandcustoms": "/services/sea-freight",
    "/ports/gdanskport": "/routes/germany-to-uk",
    "/leads/samedayquote": "/get-a-quote",
    "/route-support/turkeyshippingcost": "/routes/turkey-to-uk",
    "/routes/belgiumtomanchester": "/routes/belgium-to-uk",
    "/industries/b2bbulkfreight": "/resources/industries",
    "/ports/veniceport": "/routes/italy-to-uk",
    "/routes/francetomanchester": "/routes/france-to-uk",
    "/route-support/chinashippingtime": "/routes/china-to-uk",
    "/services/airandroad": "/services/road-freight",
    "/routes/polandtolondon": "/routes/poland-to-uk",
    "/routes/netherlandstolondon": "/routes/netherlands-to-uk",
    "/routes/uaetouk": "/routes/uae-to-uk",
    "/industries/automotivepartsshipping": "/resources/industries",
    "/industries/consumergoods": "/resources/industries",
    "/services/containerdevanning": "/services/warehousing",
    "/servicesoverview": "/services",
    "/ports/london-port": "/ports/london-gateway",
    "/ports/valenciaport": "/routes/spain-to-uk",
    "/routes/indiatouk": "/routes/india-to-uk",
    "/routes/belgiumtouk": "/routes/belgium-to-uk",
    "/routes/turkeytolondon": "/routes/turkey-to-uk",
    "/route-support/usashippingcost": "/routes/usa-to-uk",
    "/route-support/belgiumshippingtime": "/routes/belgium-to-uk",
    "/ports/southamptonport": "/ports/southampton",
    "/tasks": "/contact",
    "/industries/packaging.html": "/resources/industries",
    "/ports/dublinport": "/ports/dublin",
    "/routes/chinatoliverpool.html": "/routes/china-to-uk",
    "/routes/chinatoliverpool": "/routes/china-to-uk",
    "/services/seaandhaulage": "/services/sea-freight",
    "/services/seafreight": "/services/sea-freight",
    "/ports/rotterdamtolondon": "/routes/netherlands-to-uk",
    "/keywords/fastairshipping": "/services/air-freight",
    "/services/airandwarehousing": "/services/air-freight",
    "/trust/freightsupport": "/results",
    "/ports/tilburyport.html": "/ports/tilbury",
    "/services/railfreight": "/services/rail-freight-china-uk",
    "/services/railandwarehousing": "/services/rail-freight-china-uk",
    "/ports/grimsbyport.html": "/ports/immingham",
    "/problems/lostcargo": "/contact",
    "/whyswitch": "/results",
    "/industries/textilesfabricshipping": "/resources/industries",
    "/ports/hongkongport": "/routes/china-to-uk",
    "/ports/istanbultolondon": "/routes/turkey-to-uk",
    "/routes/spaintomanchester": "/routes/spain-to-uk",
    "/routes/germanytobirmingham": "/routes/germany-to-uk",
    "/routes/chinatobirmingham": "/routes/china-to-uk",
    "/ports/imminghamport": "/ports/immingham",
    "/industries/fmcgdistribution": "/resources/industries",
    "/route-support/belgiumcustomsclearance": "/routes/belgium-to-uk",
    "/services/roadandwarehousing": "/services/road-freight",
    "/ports/bangkokport": "/routes",
    "/guides/shippingcosts": "/tools/cost-calculator",
    "/route-support/germanyshippingcost": "/routes/germany-to-uk",
    "/route-support/chinashippingcost": "/routes/china-to-uk",
    "/routes/indiatolondon": "/routes/india-to-uk",
    "/keywords/expresscourieruk": "/services/air-freight",
    "/route-support/polandcustomsclearance": "/routes/poland-to-uk",
    "/route-support/indiashippingcost": "/routes/india-to-uk",
    "/industries/constructionmaterialsimport": "/resources/industries",
    "/route-support/spainshippingtime": "/routes/spain-to-uk",
    "/keywords/affordableroadfreight": "/services/road-freight",
    "/keywords/customsclearancecost": "/tools/cost-calculator",
    "/ports/hochiminhport": "/routes",
    "/routes/turkeytouk": "/routes/turkey-to-uk",
    "/casestudies": "/resources/case-studies",
    "/route-support/netherlandscustomsclearance": "/routes/netherlands-to-uk",
    "/services/railandcustoms": "/services/rail-freight-china-uk",
    "/ports/dubaitouk": "/routes/uae-to-uk",
    "/route-support/spaincustomsclearance": "/routes/spain-to-uk",
    "/leads/containerrelease": "/get-a-quote",
    "/problems/importdutyexplained": "/resources/post-brexit-customs-guide",
    "/industries/dropshippinglogistics": "/resources/industries",
    "/route-support/uaecustomsclearance": "/routes/uae-to-uk",
    "/industries/furnitureimportgermany": "/routes/germany-to-uk",
    "/routes/vietnamtouk": "/routes/vietnam-to-uk",
    "/routes/spaintouk": "/routes/spain-to-uk",
    "/portsoverview": "/resources/port-congestion-tracker",
    # SEO-131 (owner approved 27 Dec 2026): GSC legacy 404s (49 clicks,
    # 28 Nov-25 Dec) to their exact current equivalents only.
    "/port-congestion-in-the-uk": "/resources/uk-port-congestion-report",
    "/freight-forwarding-services-uk": "/services",
    "/customs-clearance": "/services/customs-clearance",
    "/road-freight": "/services/road-freight",
    "/warehousing": "/services/warehousing",
    "/contact-us": "/contact",
    # Bing fixes 28 Dec 2026: legacy URLs Bing still reports (missing-H1 /
    # impression-earning) were hard 404s; send each to its exact live
    # canonical owner, which already carries exactly one H1.
    "/container-size-guide": "/resources/container-size-guide",
    "/services/sea-freight-shipping-uk": "/services/sea-freight",
    "/services/warehousing-uk": "/services/warehousing",
    "/shipping-calculator": "/tools/cost-calculator",
    "/china-to-uk-rates": "/resources/china-uk-rates-july-2026",
    "/routes/china-to-uk-rates": "/resources/china-uk-rates-july-2026",
    # CTR batch 31 Dec 2026: GSC impression-earning July rates news URL was a live 404; send to dated archive owner.
    "/news/china-to-uk-container-rates-july-2026": "/resources/china-uk-rates-july-2026",
}

# Redirect targets that are preserved static pages, not ROUTES entries
# (SEO-131): stub metadata only; the target page itself is not generated
# or altered by the redirect loop.
REDIRECT_TARGET_META = {
    "/resources/uk-port-congestion-report": {
        "h1": "UK Port Congestion Report",
        "description": "Dated UK port congestion report for 17 UK and Ireland ports, with method, sources and limitations stated.",
    },
    # Indexing/CTR fix 28 Dec 2026: exact route owners are preserved static
    # pages, not ROUTES entries; stub metadata only, targets unaltered.
    "/routes/poland-to-uk": {
        "h1": "Poland to UK Shipping",
        "description": "Road freight from Poland to the UK with customs clearance and delivery to warehouse or Amazon FBA. Shipment-specific quote.",
    },
    "/routes/belgium-to-uk": {
        "h1": "Shipping from Belgium to UK",
        "description": "Freight from Belgium to the UK via Zeebrugge, Antwerp and road groupage, with UK customs clearance and final delivery. Shipment-specific quote.",
    },
    "/routes/france-to-uk": {
        "h1": "Shipping from France to UK",
        "description": "Road freight from France to the UK via Calais-Dover and the Channel Tunnel, with customs clearance, groupage and full loads.",
    },
    "/routes/vietnam-to-uk": {
        "h1": "Shipping from Vietnam to UK",
        "description": "Sea FCL/LCL freight from Vietnam to the UK with supplier collection, customs clearance and warehouse delivery. Shipment-specific quote.",
    },
    "/routes/italy-to-uk": {
        "h1": "Shipping from Italy to UK",
        "description": "Road freight and groupage from Italy to the UK with customs clearance for furniture, machinery, food and retail cargo. Shipment-specific quote.",
    },
    # Bing fixes 28 Dec 2026: preserved static rates archive.
    "/resources/china-uk-rates-july-2026": {
        "h1": "China-UK Shipping Rates July 2026",
        "description": "Dated July 2026 China-UK shipping rates analysis for importers. Historical archive, not a current quotation; request a shipment-specific quote.",
    },
}


def expanded_redirects():
    """STATIC_REDIRECTS plus .html/bare twins (indexing fix 28 Dec 2026).

    The legacy site used .html URLs (15 such sources already in the map)
    and bare slugs inconsistently, so each known legacy slug is stubbed
    in both forms to the same exact target. Twins never override a real
    page: the stub loop skips any output that already holds non-stub
    content, and ROUTES pages are excluded here.
    """
    expanded = dict(STATIC_REDIRECTS)
    for source, target in STATIC_REDIRECTS.items():
        if source.endswith(".html"):
            twin = source[:-5]
        elif source.endswith("/") or "." in source.rsplit("/", 1)[-1]:
            continue
        else:
            twin = source + ".html"
        if twin not in expanded and twin not in ROUTES and twin.rstrip("/") != target.rstrip("/"):
            expanded[twin] = target
    return expanded


def write_route_file(gh_pages_dir, route, html):
    """Write either /path/index.html or an exact .html file for GitHub Pages."""

    cleaned = route.lstrip("/")
    if route == "/":
        output = gh_pages_dir / "index.html"
    elif cleaned.endswith(".html"):
        output = gh_pages_dir / cleaned
        output.parent.mkdir(parents=True, exist_ok=True)
    else:
        output = gh_pages_dir / cleaned / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)

    output.write_text(html, encoding="utf-8")
    return output


def sync_app_asset_references(gh_pages_dir, base_html):
    """Refresh app shell asset references in preserved static HTML pages."""

    current_index_js = re.search(r'src="(/assets/index-[^"]+\.js)"', base_html)
    current_index_css = re.search(r'href="(/assets/index-[^"]+\.css)"', base_html)
    current_router_js = re.search(r'href="(/assets/vendor-router-[^"]+\.js)"', base_html)
    current_icons_js = re.search(r'href="(/assets/vendor-icons-[^"]+\.js)"', base_html)

    replacements = []
    if current_index_js:
        replacements.append((r'/assets/index-[A-Za-z0-9_-]+\.js', current_index_js.group(1)))
    if current_index_css:
        replacements.append((r'/assets/index-[A-Za-z0-9_-]+\.css', current_index_css.group(1)))
    if current_router_js:
        replacements.append((r'/assets/vendor-router-[A-Za-z0-9_-]+\.js', current_router_js.group(1)))
    if current_icons_js:
        replacements.append((r'/assets/vendor-icons-[A-Za-z0-9_-]+\.js', current_icons_js.group(1)))

    if not replacements:
        print("WARNING: could not detect current app asset references")
        return

    # Keep every module in one content-addressed directory. Some prior builds
    # reused Vite filenames even when their bytes changed, allowing GitHub
    # Pages/CDN caches to mix old and new chunks. A directory digest avoids that
    # split-brain state while preserving relative ES-module imports.
    assets_dir = gh_pages_dir / "assets"
    app_assets = sorted(
        path for path in assets_dir.iterdir()
        if path.is_file() and path.suffix in {".js", ".css"}
    )
    digest = hashlib.sha256()
    for asset in app_assets:
        digest.update(asset.name.encode("utf-8"))
        digest.update(asset.read_bytes())
    build_dir_name = f"build-{digest.hexdigest()[:12]}"
    version_dir = assets_dir / build_dir_name
    version_dir.mkdir(exist_ok=True)
    for asset in app_assets:
        target = version_dir / asset.name
        shutil.copy2(asset, target)
        if target.suffix == ".js":
            content = target.read_text(encoding="utf-8")
            content = content.replace('"assets/', f'"assets/{build_dir_name}/')
            target.write_text(content, encoding="utf-8")

    replacements = [
        (pattern, f"/assets/{build_dir_name}/{Path(replacement).name}")
        for pattern, replacement in replacements
    ]

    changed = 0
    for html_path in gh_pages_dir.rglob("*.html"):
        page = html_path.read_text(encoding="utf-8")
        updated = page
        for pattern, replacement in replacements:
            updated = re.sub(pattern, replacement, updated)
        if updated != page:
            html_path.write_text(updated, encoding="utf-8")
            changed += 1

    print(f"Updated app asset references in {changed} HTML files")


def published_path_to_url(html_path, gh_pages_dir):
    rel = html_path.relative_to(gh_pages_dir).as_posix()
    if rel == "index.html":
        return "https://www.carrgo.co.uk/"
    if rel.endswith("/index.html"):
        return f"https://www.carrgo.co.uk/{rel[:-11]}/"
    if rel.endswith(".html"):
        return f"https://www.carrgo.co.uk/{rel}"
    return None


def update_sitemap_with_indexable_pages(gh_pages_dir):
    sitemap_path = gh_pages_dir / "sitemap.xml"
    if not sitemap_path.exists():
        return

    previous_lastmods = {}
    for entry in re.findall(r"<url>(.*?)</url>", sitemap_path.read_text(encoding="utf-8"), re.DOTALL):
        location = re.search(r"<loc>(.*?)</loc>", entry)
        modified = re.search(r"<lastmod>(.*?)</lastmod>", entry)
        if location and modified:
            previous_lastmods[normalize_page_url(location.group(1))] = modified.group(1)
    existing_entries = {}

    for html_path in gh_pages_dir.rglob("*.html"):
        if not html_path.is_file() or html_path.name == "404.html":
            continue

        html = html_path.read_text(encoding="utf-8")
        robots = re.search(r'<meta name="robots" content="([^"]*)"', html, re.IGNORECASE)
        if robots and "noindex" in robots.group(1).lower():
            continue
        if re.search(r'<meta http-equiv="refresh"|<h1>Redirecting</h1>', html, re.IGNORECASE):
            continue

        canonical = re.search(r'<link rel="canonical" href="([^"]+)"', html, re.IGNORECASE)
        loc = canonical.group(1) if canonical else published_path_to_url(html_path, gh_pages_dir)
        if not loc:
            continue

        loc = normalize_page_url(loc)
        if not loc.startswith("https://www.carrgo.co.uk/"):
            continue

        modified = previous_lastmods.get(loc)
        lastmod = f"<lastmod>{modified}</lastmod>" if modified else ""
        existing_entries[loc] = f"<url><loc>{loc}</loc>{lastmod}<changefreq>weekly</changefreq><priority>0.6</priority></url>"

    ordered = "\n  ".join(existing_entries[loc] for loc in sorted(existing_entries))
    sitemap_path.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  {ordered}\n</urlset>\n', encoding="utf-8")
    print(f"Updated sitemap with {len(existing_entries)} indexable URLs")



OG_IMAGE_URL = "https://www.carrgo.co.uk/og-image.png"
OG_IMAGE_TAGS = (
    f'<meta property="og:image" content="{OG_IMAGE_URL}" />'
    '<meta property="og:image:width" content="1200" />'
    '<meta property="og:image:height" content="630" />'
    '<meta property="og:image:type" content="image/png" />'
    f'<meta name="twitter:card" content="summary_large_image" />'
    f'<meta name="twitter:image" content="{OG_IMAGE_URL}" />'
)


def fix_preserved_static_pages(gh_pages_dir):
    """Pin-suitable og:image + trailing-slash canonicals on preserved static pages.

    Vite copies public/ port, route and service pages into dist/ unchanged and
    ROUTES generation only overwrites its own routes, so pages such as
    /routes/vietnam-to-uk/ and /services/ddp-shipping-uk/ keep whatever head
    they were authored with: often no twitter:image, no og:image dimensions
    (Pinterest and social crawlers then guess or skip the image) and, on older
    pages, a canonical without the trailing slash GitHub Pages serves.
    """
    fixed = 0
    for html_path in gh_pages_dir.rglob("*.html"):
        if html_path.name == "404.html":
            continue
        page = html_path.read_text(encoding="utf-8")
        if re.search(r'<meta http-equiv="refresh"|<h1>Redirecting</h1>', page, re.IGNORECASE):
            continue
        updated = page

        # Canonical and og:url: trailing-slash form GitHub Pages serves.
        def _slash(match):
            return match.group(1) + normalize_page_url(match.group(2)) + match.group(3)
        updated = re.sub(r'(<link rel="canonical" href=")([^"]+)(")', _slash, updated, flags=re.IGNORECASE)
        updated = re.sub(r'(<meta property="og:url" content=")([^"]+)(")', _slash, updated, flags=re.IGNORECASE)

        # og:image: point at the 1200x630 share image; add dimensions/twitter
        # image when missing so the page is pin-suitable.
        if 'property="og:image"' in updated:
            updated = re.sub(r'<meta property="og:image" content="[^"]*"\s*/?>',
                             f'<meta property="og:image" content="{OG_IMAGE_URL}" />', updated, count=1)
            if 'property="og:image:width"' not in updated:
                updated = updated.replace(
                    f'<meta property="og:image" content="{OG_IMAGE_URL}" />',
                    f'<meta property="og:image" content="{OG_IMAGE_URL}" />'
                    '<meta property="og:image:width" content="1200" />'
                    '<meta property="og:image:height" content="630" />'
                    '<meta property="og:image:type" content="image/png" />', 1)
        elif "</head>" in updated:
            updated = updated.replace("</head>", OG_IMAGE_TAGS + "</head>", 1)
        if 'name="twitter:image"' not in updated and 'property="og:image"' in updated:
            updated = re.sub(r'(<meta property="og:image:type" content="image/png" />)',
                             r'\1' + f'<meta name="twitter:image" content="{OG_IMAGE_URL}" />',
                             updated, count=1)

        # Internal absolute links: trailing slash, matching canonicals.
        def _link(match):
            return match.group(1) + normalize_page_url(match.group(2)) + match.group(3)
        updated = re.sub(r'(href=")(https://www\.carrgo\.co\.uk/[^"#?]+)(")', _link, updated)

        if updated != page:
            html_path.write_text(updated, encoding="utf-8")
            fixed += 1
    print(f"Fixed og:image/canonical on {fixed} preserved static pages")



def _remove_generic_sections(html_text):
    generic=["Questions answered","Related routes","Get a quote","Ready to ship"]
    for title in generic:
        while True:
            m=re.search(r"<h2[^>]*>\s*"+re.escape(title)+r"[^<]*</h2>",html_text,re.I)
            if not m: break
            start=html_text.rfind("<section",0,m.start())
            if start==-1 or m.start()-start>500:
                # remove heading and following block until next h2
                nxt=html_text.find("<h2",m.end())
                if nxt==-1: break
                html_text=html_text[:m.start()]+html_text[nxt:]
            else:
                depth=0; pos=start; end=None
                for mm in re.finditer(r"</?section\b[^>]*>",html_text[start:],re.I):
                    tag=mm.group(0)
                    if tag.startswith("</"):
                        depth-=1
                        if depth==0:
                            end=start+mm.end(); break
                    else:
                        depth+=1
                if end is None: break
                html_text=html_text[:start]+html_text[end:]
    return html_text

def apply_cannibalisation_passages(output_dir):
    base=Path(__file__).resolve().parent.parent/"data"/"cannibalisation-passages"
    routes={"routes/china-to-uk":"china-to-uk.html","routes/vietnam-to-uk":"vietnam-to-uk.html","routes/france-to-uk":"france-to-uk.html","routes/germany-to-uk":"germany-to-uk.html","routes/usa-to-uk":"usa-to-uk.html"}
    for slug,fname in routes.items():
        page=output_dir/slug/"index.html"
        if not page.exists():
            print("cannibalisation passage: missing",page); continue
        html_text=page.read_text(errors="ignore")
        if "data-cannibalisation-passage" in html_text: continue
        passage=(base/fname).read_text().strip()
        passage=f"<div data-cannibalisation-passage=\"{slug}\">{passage}</div>"
        html_text=_remove_generic_sections(html_text)
        if "</table>" in html_text:
            html_text=html_text.replace("</table>","</table>"+passage,1)
        elif "</main>" in html_text:
            html_text=html_text.replace("</main>",passage+"</main>",1)
        else:
            html_text=html_text.replace("</body>",passage+"</body>",1)
        page.write_text(html_text); print("cannibalisation passage applied",slug)
    exact_block=('<section data-exact-anchor-links="owner-routes"><h2>Plan your shipment around UK port conditions</h2>'
        '<p>Compare routes and clearance before you book: <a href="/routes/china-to-uk/">China to UK shipping</a>, '
        '<a href="/routes/pakistan-to-uk/">Pakistan to UK shipping</a>, <a href="/routes/india-to-uk/">India to UK shipping</a> and '
        '<a href="/routes/germany-to-uk/">Germany to UK freight</a>, <a href="/routes/usa-to-uk/">USA to UK shipping</a>, '
        '<a href="/routes/vietnam-to-uk/">Vietnam to UK freight</a>, <a href="/routes/france-to-uk/">France to UK freight</a> and '
        '<a href="/services/customs-clearance/">UK customs clearance</a>. Each route page lets you request an itemised quote '
        'with customs and delivery itemised separately.</p></section>')
    for rel in ("index.html","resources/uk-port-congestion-report/index.html","resources/port-congestion-tracker/index.html"):
        page=output_dir/rel
        if not page.exists(): continue
        html_text=page.read_text(encoding="utf-8",errors="ignore")
        if "Pakistan to UK shipping</a>" in html_text: continue
        if "</main>" in html_text: html_text=html_text.replace("</main>",exact_block+"</main>",1)
        elif "</body>" in html_text: html_text=html_text.replace("</body>",exact_block+"</body>",1)
        else: continue
        page.write_text(html_text,encoding="utf-8"); print("exact-anchor links applied",rel)
    bridges={
        "services/customs-clearance": ("customs", [("china","China"),("vietnam","Vietnam"),("france","France"),("germany","Germany"),("usa","USA")], "customs-docs", "Customs documents for a {} to UK shipment"),
        "services/ddp-shipping-uk": ("ddp", [("china","China"),("vietnam","Vietnam"),("france","France"),("germany","Germany"),("usa","USA")], "ddp-dap", "DDP or DAP from {}: who is importer of record"),
        "resources/port-congestion-tracker": ("arrival", [("china","China"),("vietnam","Vietnam"),("germany","Germany"),("usa","USA")], "arrival-checks", "UK arrival checks for {} to UK freight"),
        "get-a-quote": ("quote", [("china","China"),("vietnam","Vietnam"),("france","France"),("germany","Germany"),("usa","USA")], "cost-drivers", "What drives the cost of shipping from {} to the UK"),
        "routes": ("hub", [("china","China"),("vietnam","Vietnam"),("france","France"),("germany","Germany"),("usa","USA")], "cost-drivers", "What drives the cost of shipping from {} to the UK"),
    }
    for slug,(key,items,anchor,label) in bridges.items():
        page=output_dir/slug/"index.html"
        if not page.exists():
            print("bridge links: missing",page); continue
        html_text=page.read_text(errors="ignore")
        marker=f"data-bridge-links=\"{key}\""
        if marker in html_text: continue
        links="".join(f"<li><a href=\"/routes/{r}-to-uk/#{r}-{anchor}\">{label.format(name)}</a></li>" for r,name in items)
        block=f"<section {marker}><h2>Route guides</h2><ul>{links}</ul></section>"
        if "</main>" in html_text:
            html_text=html_text.replace("</main>",block+"</main>",1)
        else:
            html_text=html_text.replace("</body>",block+"</body>",1)
        page.write_text(html_text); print("bridge links applied",slug)

    # Bridges A/C/D + P1 dated-report/archive fixes (approved 24 Dec 2026, idempotent)
    _a='<section aria-labelledby="customs-by-route"><h2 id="customs-by-route">Customs readiness by shipping route</h2><p>The clearance process above applies to every import; what changes by origin is mode, collection and document readiness. See route-specific guidance for <a href="/routes/china-to-uk/">shipping from China to the UK</a>, <a href="/routes/vietnam-to-uk/">shipping from Vietnam to the UK</a>, <a href="/routes/france-to-uk/">shipping from France to the UK</a>, <a href="/routes/germany-to-uk/">shipping from Germany to the UK</a> and <a href="/routes/usa-to-uk/">shipping from the USA to the UK</a>, or compare all origins on the <a href="/routes/">freight routes hub</a>.</p></section>'
    _c='<section aria-labelledby="congestion-route-planning"><h2 id="congestion-route-planning">Using dated port evidence in route planning</h2><p>Check the date shown above before using this evidence to plan a shipment; unknown does not mean normal operations. Route pages explain arrival-port checks for <a href="/routes/china-to-uk/">China to UK</a>, <a href="/routes/vietnam-to-uk/">Vietnam to UK</a>, <a href="/routes/france-to-uk/">France to UK</a>, <a href="/routes/germany-to-uk/">Germany to UK</a> and <a href="/routes/usa-to-uk/">USA to UK</a> freight. Confirm the arrival port and delivery plan in a <a href="/get-a-quote/">shipment-specific quote</a>.</p></section>'
    _d='<section aria-labelledby="report-route-planning"><h2 id="report-route-planning">Planning a shipment from this dated report</h2><p>This report is a dated snapshot for the edition shown above. For arrival-port and delivery planning by origin, see <a href="/routes/china-to-uk/">China to UK</a>, <a href="/routes/vietnam-to-uk/">Vietnam to UK</a>, <a href="/routes/france-to-uk/">France to UK</a>, <a href="/routes/germany-to-uk/">Germany to UK</a> and <a href="/routes/usa-to-uk/">USA to UK</a>, and check the <a href="/resources/port-congestion-tracker/">dated port evidence tracker</a> for methodology and limitations.</p></section>'
    _orphans=["2026-09-11","2026-09-18","2026-09-25","2026-10-09","2026-10-16","2026-10-23","2026-10-30"]
    _arch='<section aria-labelledby="archive-earlier-editions"><h2 id="archive-earlier-editions">Earlier dated editions</h2><ul>'+''.join(f'<li><a href="/resources/uk-port-congestion-report/{d}/">UK port congestion report — {d} edition</a></li>' for d in _orphans)+'</ul></section>'
    for _rel,_block,_marker,_anchor in [
        ("guides/customs-clearance/index.html",_a,"customs-by-route","<h2>Related Guides</h2>"),
        ("resources/port-congestion-tracker/index.html",_c,"congestion-route-planning",'<p><a href="/data/port-evidence/2026-10-30.json">'),
        ("resources/uk-port-congestion-report/index.html",_d,"report-route-planning",None),
        ("resources/uk-port-congestion-report/archive/index.html",_arch,"archive-earlier-editions",None),
    ]:
        _page=output_dir/_rel
        if not _page.exists(): continue
        _html=_page.read_text(encoding="utf-8",errors="ignore")
        # Only relabel a page that actually carries the 23 Dec scores
        # edition; the current 18 Dec inbound report has no scores and
        # keeps its own dated title/meta (approved removal, 25 Dec 2026).
        if _rel.endswith("uk-port-congestion-report/index.html") and ("2026-12-23" in _html or "Average health score" in _html):
            _html=_html.replace("UK Port Congestion Report — Live Weekly Data | Carrgo","UK Port Congestion Report — Weekly Data, 23 Dec 2026 | Carrgo")
            _html=_html.replace("Live congestion data for 17 UK and Ireland ports on 2026-12-23.","Dated weekly snapshot for 17 UK and Ireland ports on 2026-12-23, checked that date; not live conditions.")
            _html=re.sub(r'(<meta name="description" content=")[^"]*(")', r"\g<1>Dated snapshot, 17 UK and Ireland ports, 23 Dec 2026, checked that date; not live conditions. Free to cite with attribution. Methodology included.\g<2>", _html, count=1)
            _html=re.sub(r'(<meta property="og:description" content=")[^"]*(")', r"\g<1>Dated snapshot, 17 UK and Ireland ports, 23 Dec 2026, checked that date; not live conditions. Free to cite with attribution. Methodology included.\g<2>", _html, count=1)
            _html=_html.replace("<h2>Live data and related tools</h2>","<h2>Dated data and related tools</h2>")
            _html=_html.replace("For live figures that update continuously:","For the dated evidence tracker and methodology:")
            _html=_html.replace(">Live port congestion tracker</a>",">Dated port evidence tracker</a>")
            if "Methodology:" not in _html:
                _html=_html.replace("Average health score:</strong> 77.4 / 100","Average health score:</strong> 77.4 / 100. Methodology: 0-100 composite of vessels waiting, berth utilisation and average waiting time for the 2026-12-23 edition; dated snapshot, not live conditions (see How the health score is calculated below).")
        if _rel.endswith("archive/index.html"):
            _html=_html.replace("<h2>Live data and tools</h2>","<h2>Dated data and tools</h2>").replace(">Live tracker</a>",">Dated tracker</a>")
            if all(d in _html for d in _orphans): _marker=None
        if _marker and _marker not in _html:
            if _anchor and _anchor in _html: _html=_html.replace(_anchor,_block+_anchor,1)
            elif "</main>" in _html: _html=_html.replace("</main>",_block+"</main>",1)
            elif "</body>" in _html: _html=_html.replace("</body>",_block+"</body>",1)
        _page.write_text(_html,encoding="utf-8"); print("bridges/P1 applied",_rel)


    # SEO-104 (approved 26 Dec 2026): benchmark reconciliation, source-verified
    _bench = ('<section data-congestion-benchmark="2026-12-16"><h2>How this compares with published waiting times</h2>'
        '<p>Industry reporting of seaexplorer data dated 16 Dec 2026 put average vessel waiting at Felixstowe at 1.83 days (arrival delay 5.71 days), London Gateway at 2.00 days and Southampton at 2.38 days, with Felixstowe, London Gateway and Southampton on reduced operations. Carrgo\'s score is a dated composite snapshot, not a live waiting-time feed; use the waiting-time figures for booking decisions and confirm with your carrier or terminal. Source: <a href="https://mykn.kuehne-nagel.com/news/article/shipping-lines-suspend-southampton-calls-as">Kuehne+Nagel myKN, 16 Dec 2026</a>.</p>'
        '<p>Carrier changes reported mid-Dec 2026 include MSC removing Felixstowe from its Mexico Gulf Express service (Le Havre substituted) and suspended Southampton calls — check the rotation before booking. Source: Kuehne+Nagel myKN, 16 Dec 2026 (link above).</p></section>')
    _rp = output_dir / "resources/uk-port-congestion-report/index.html"
    if _rp.exists():
        _rh = _rp.read_text(encoding="utf-8", errors="ignore")
        if "data-congestion-benchmark" not in _rh:
            if "</main>" in _rh: _rh = _rh.replace("</main>", _bench + "</main>", 1)
            elif "</body>" in _rh: _rh = _rh.replace("</body>", _bench + "</body>", 1)
            _rp.write_text(_rh, encoding="utf-8"); print("congestion benchmark applied")

    # Approved 24 Dec 2026 items 2+4 (idempotent): stale 16 Dec edition
    # noindex/canonical, authority-page quote links, blog bridges, and
    # Organization/Breadcrumb schema completion (WebSite home-only).
    _org = {"@context": "https://schema.org", "@type": "Organization",
            "name": "Carrgo Freight Solutions", "url": "https://www.carrgo.co.uk/",
            "logo": "https://www.carrgo.co.uk/logo-192x192.png",
            "email": "support@carrgo.co.uk"}
    _quote_cta = ('<section data-quote-cta="authority"><h2>Planning a shipment?</h2>'
        '<p>Reading Carrgo\'s dated port and customs updates is free. If you are moving cargo, '
        '<a href="/get-a-quote/">request a shipment-specific freight quote</a> with the origin, '
        'destination, goods and approximate weight or volume, or <a href="/contact/">contact Carrgo</a> '
        'about customs and shipment planning.</p></section>')
    _blog_bridge = ('<section data-blog-bridge="1"><h2>Plan your shipment</h2>'
        '<p>Compare <a href="/routes/china-to-uk/">China to UK shipping</a>, check '
        '<a href="/services/customs-clearance/">UK customs clearance</a> and the dated '
        '<a href="/resources/port-congestion-tracker/">UK port evidence tracker</a>, then '
        '<a href="/get-a-quote/">request a shipment-specific quote</a> or '
        '<a href="/contact/">contact Carrgo</a> with your route, goods, weight or volume and timing.</p></section>')
    for _page in sorted(output_dir.rglob("*.html")):
        if _page.name == "404.html":
            continue
        _rel = _page.relative_to(output_dir).as_posix()
        _html = _page.read_text(encoding="utf-8", errors="ignore")
        _orig = _html
        if re.search(r'<meta http-equiv="refresh"|<h1>Redirecting</h1>|Redirecting to', _html, re.I):
            continue
        # Item 2: stale 16 Dec score edition -> noindex + canonical to main report
        if _rel == "resources/uk-port-congestion-report/2026-12-16/index.html":
            _html = re.sub(r'<meta name="robots" content="[^"]*"\s*/?>',
                           '<meta name="robots" content="noindex, follow" />', _html, count=1, flags=re.I)
            if 'name="robots"' not in _html:
                _html = _html.replace("</head>", '<meta name="robots" content="noindex, follow" /></head>', 1)
            _html = re.sub(r'(<link rel="canonical" href=")[^"]+(")',
                           r'\g<1>https://www.carrgo.co.uk/resources/uk-port-congestion-report/\g<2>', _html, count=1)
            _html = re.sub(r'(<meta property="og:url" content=")[^"]+(")',
                           r'\g<1>https://www.carrgo.co.uk/resources/uk-port-congestion-report/\g<2>', _html, count=1)
            if "data-stale-edition-note" not in _html:
                _note = ('<p data-stale-edition-note="2026-12-16"><strong>Superseded edition:</strong> '
                         'this 16 December 2026 score edition is kept as a record only and is not the current '
                         'methodology. See the <a href="/resources/uk-port-congestion-report/">current UK port '
                         'congestion report</a> and the <a href="/resources/port-congestion-tracker/">dated port '
                         'evidence tracker</a> for the latest dated evidence and limitations.</p>')
                _html = _html.replace("</main>", _note + "</main>", 1) if "</main>" in _html else _html.replace("</body>", _note + "</body>", 1)
        _robots = re.search(r'<meta name="robots" content="([^"]*)"', _html, re.I)
        if _robots and "noindex" in _robots.group(1).lower():
            if _html != _orig:
                _page.write_text(_html, encoding="utf-8"); print("approved234 applied", _rel)
            continue
        # Item 4a: authority pages get a quote link
        if _rel in ("news/index.html", "news/methodology-sources-corrections/index.html",
                    "news/uk-freight-update-2026-12-21/index.html", "press/index.html"):
            if "data-quote-cta" not in _html and "/get-a-quote/" not in _html:
                _html = _html.replace("</main>", _quote_cta + "</main>", 1) if "</main>" in _html else _html.replace("</body>", _quote_cta + "</body>", 1)
        # Item 4b: blog isolation bridges (contact + route/service/tracker/quote)
        if _rel.startswith("blog/") and _rel != "blog/index.html" and "data-blog-bridge" not in _html:
            _html = _html.replace("</main>", _blog_bridge + "</main>", 1) if "</main>" in _html else _html.replace("</body>", _blog_bridge + "</body>", 1)
        # Item 4c: schema completion
        if _rel != "index.html":
            def _drop_website(m):
                try:
                    _d = json.loads(m.group(1))
                except Exception:
                    return m.group(0)
                return "" if isinstance(_d, dict) and _d.get("@type") == "WebSite" else m.group(0)
            _html = re.sub(r'<script type="application/ld\+json">(.*?)</script>', _drop_website, _html, flags=re.S)
        _add = ""
        if '"Organization"' not in _html:
            _add += '<script type="application/ld+json">' + json.dumps(_org, ensure_ascii=False) + '</script>'
        if '"BreadcrumbList"' not in _html and _rel != "index.html":
            _parts = [p for p in _rel.replace("/index.html", "").replace(".html", "").split("/") if p]
            _items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.carrgo.co.uk/"}]
            _cum = ""
            for _i, _part in enumerate(_parts, start=2):
                _cum += "/" + _part
                _items.append({"@type": "ListItem", "position": _i,
                               "name": _part.replace("-", " ").title(),
                               "item": normalize_page_url("https://www.carrgo.co.uk" + _cum)})
            _add += '<script type="application/ld+json">' + json.dumps(
                {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": _items},
                ensure_ascii=False) + '</script>'
        if _add and "</head>" in _html:
            _html = _html.replace("</head>", _add + "</head>", 1)
        if _html != _orig:
            _page.write_text(_html, encoding="utf-8"); print("approved234 applied", _rel)


def apply_package_b_and_christmas(output_dir):
    """Approved 25 Dec 2026 (idempotent): congestion trust labelling
    (Package B) + Christmas/New Year terminal explainer box.

    Scores in the 23 Dec 2026 edition are Carrgo estimates pending
    vessel-data verification scheduled for 28 Dec 2026 and must not be
    cited yet. The suggested citation uses the page canonical exactly
    (https://www.carrgo.co.uk/resources/uk-port-congestion-report/).

    Approved removal 25 Dec 2026: that scores labelling (meta, reps and
    the "How to read these scores" trust section) applies only when the
    report page actually contains the 23 Dec scores edition. The current
    report is the 18 Dec 2026 inbound-vessels edition with no scores, so
    any leftover trust section is stripped and its dated meta is kept.
    The Christmas terminal box still applies either way.
    """
    christmas = (
        '<section data-christmas-terminal-update="2026-12-25" '
        'aria-labelledby="christmas-terminal-update">'
        '<h2 id="christmas-terminal-update">Christmas and New Year terminal '
        'closures &mdash; checked 25 December 2026</h2>'
        '<p><strong>Developing &mdash; check with your terminal and carrier '
        'before travelling or booking:</strong> holiday opening times can '
        'change, and landside and shipside hours differ by terminal. This is '
        'a dated summary of carrier notices, not a statement of live '
        'conditions and not a congestion score.</p><ul>'
        '<li><strong>CMA CGM UK</strong> (notice dated 25 November 2026, '
        'checked 25 December 2026): most UK and Ireland ports and terminals '
        'close early on Christmas Eve (24 December) and New Year&rsquo;s Eve '
        '(31 December), with closing times varying by location; terminals '
        'are closed on 25 and 26 December and on 1 January, reopening at '
        'the times in CMA CGM&rsquo;s table. '
        '<a href="https://www.cma-cgm.com/local/united-kingdom/news/329/'
        'port-amp-terminal-opening-times-christmas-and-new-year-2026-" '
        'rel="noopener">CMA CGM: Port &amp; Terminal Opening Times &ndash; '
        'Christmas and New Year 2026</a>.</li>'
        '<li><strong>Maersk</strong> (advisory dated 14 December 2026, '
        'checked 25 December 2026): London Gateway, Tilbury and Southampton '
        'were closed for Maersk dry empty-container returns, with empty '
        'storage at southern ports and depots almost exhausted. Reefer '
        'returns were stated to be unaffected at Southampton Port, London '
        'Gateway Pentalver and Felixstowe Pentalver; limited dry acceptance '
        'by size and type was listed at some alternative locations, and '
        'hauliers were encouraged to send dry empties to Liverpool where '
        'possible. No reopening date was stated in that notice. '
        '<a href="https://www.maersk.com/news/articles/2026/12/14/'
        'empty-container-storage-capacity" rel="noopener">Maersk: Empty '
        'Container Storage Capacity, 14 December 2026</a>.</li></ul>'
        '<p><strong>What to check before dispatch:</strong> confirm the '
        'collection or delivery booking and terminal hours, the agreed '
        'empty-return depot and whether it accepts your container size and '
        'type, and your free-time and demurrage/detention position with the '
        'carrier in writing &mdash; a closure notice is not by itself a '
        'waiver of charges. Re-check both sources above before relying on '
        'them, as holiday arrangements change quickly.</p></section>'
    )

    # --- Congestion report: Package B trust labelling ---
    report = output_dir / "resources/uk-port-congestion-report/index.html"
    if report.exists():
        html = report.read_text(encoding="utf-8", errors="ignore")
        orig = html
        has_scores = ("2026-12-23" in html or "Average health score" in html
                      or "health score of 42" in html)
        if not has_scores:
            # No scores on this edition: remove any leftover scores
            # trust section and keep the page's own dated meta.
            html = re.sub(r'<section data-congestion-trust="package-b".*?</section>',
                          "", html, flags=re.S)
        else:
            meta = ("Dated snapshot, 17 UK and Ireland ports, 23 Dec 2026; not "
                    "live conditions. Scores are estimates pending vessel-data "
                    "verification 28 Dec \u2014 do not cite yet.")
            # Meta/OG: drop the free-to-cite invitation for unverified scores.
            html = re.sub(r'(<meta name="description" content=")[^"]*(")',
                          r"\g<1>" + meta + r"\g<2>", html, count=1)
            html = re.sub(r'(<meta property="og:description" content=")[^"]*(")',
                          r"\g<1>" + meta + r"\g<2>", html, count=1)
            reps = [
                # Schema: soften + dateModified for the labelling update.
                ('"description": "Health scores, vessel queues, berth utilisation and waiting times for 17 UK and Ireland ports, published by Carrgo Freight Solutions."',
                 '"description": "Estimated health scores, vessel queues, berth utilisation and waiting times for 17 UK and Ireland ports (23 Dec 2026 edition), published by Carrgo Freight Solutions. Scores are Carrgo estimates pending vessel-data verification on 28 Dec 2026 and should not be cited yet."'),
                ('"dateModified": "2026-12-23"', '"dateModified": "2026-12-25"'),
                ('"license": "https://creativecommons.org/licenses/by/4.0/", ', ''),
                ('"description": "0-100 composite of vessel queue, berth utilisation and waiting time."',
                 '"description": "0-100 Carrgo estimate from vessel queue, berth utilisation and waiting time; pending vessel-data verification on 28 Dec 2026, do not cite yet."'),
                # FAQ schema: no right-now/currently, no cite-yes.
                ('"name": "Which UK port is most congested right now?"',
                 '"name": "Which UK port had the lowest estimated score in the 23 December 2026 edition?"'),
                ('"text": "As of 2026-12-23, Grangemouth is the most congested UK or Ireland port tracked by Carrgo, with a health score of 42 out of 100, 6 vessels waiting and typical waits of 4-6 days."',
                 '"text": "In the 23 December 2026 edition, Grangemouth had the lowest estimated Carrgo score, 42 out of 100. Scores are Carrgo estimates pending vessel-data verification on 28 December 2026 and should not be cited yet; this is not a statement of conditions today."'),
                ('"text": "Holyhead currently has the best conditions, scoring 90 out of 100 with waits of 0-1 days."',
                 '"text": "In the 23 December 2026 edition, Holyhead had the highest estimated Carrgo score, 90 out of 100. Scores are estimates pending vessel-data verification on 28 December 2026 and should not be cited yet."'),
                ('"text": "The health score is a 0-100 composite of vessels waiting, berth utilisation and average waiting time. Above 75 is normal, 50-74 is moderate, and below 50 indicates congestion."',
                 '"text": "The health score is a 0-100 Carrgo estimate based on vessels waiting, berth utilisation and average waiting time for the dated edition. Above 75 is treated as normal, 50-74 as moderate, and below 50 as congested. Scores are pending vessel-data verification on 28 December 2026."'),
                ('"text": "Yes. This dataset is free to cite and republish with attribution to Carrgo Freight Solutions and a link to carrgo.co.uk."',
                 '"text": "Not yet for the scores. The 23 December 2026 scores are Carrgo estimates pending vessel-data verification on 28 December 2026, so please do not cite or republish the scores, waits or queues until Carrgo confirms verification. You may link to the report page itself, with its date, at https://www.carrgo.co.uk/resources/uk-port-congestion-report/"'),
                # Visible meta line + headings + answer.
                ('<strong>Free to cite with attribution</strong>',
                 '<strong>Scores are Carrgo estimates &mdash; do not cite yet</strong>'),
                ('<h2>Which UK port is most congested right now?</h2>',
                 '<h2>Which UK port had the lowest estimated score in this edition?</h2>'),
                ('As of 2026-12-23, Carrgo tracks 17 UK and Ireland ports with an average health score of 77.4 out of 100. Grangemouth is the most congested at 42, with waits of 4-6 days. Holyhead is clearest at 90.',
                 'Estimated figures for the 2026-12-23 edition (pending vessel-data verification on 28 December 2026 &mdash; do not cite yet): across 17 UK and Ireland ports the average estimated health score was 77.4 out of 100. Grangemouth had the lowest estimated score at 42; Holyhead had the highest at 90. This dated edition is not a statement of conditions today.'),
                ('Source: Carrgo port intelligence.</caption>',
                 'Source: Carrgo estimates for this dated edition, pending vessel-data verification on 28 Dec 2026 &mdash; do not cite yet.</caption>'),
                ('<th>Score now</th>', '<th>Score (23 Dec est.)</th>'),
                ('Change in Carrgo port health score over the last 7 and 30 days.',
                 'Change in estimated Carrgo port health score over the last 7 and 30 days.'),
                # Methodology: measured -> estimated inputs + limitation.
                ('The Carrgo port health score is a 0-100 composite of three measured inputs:',
                 'The Carrgo port health score is a 0-100 estimate based on three inputs for the dated edition &mdash;'),
                ('Book against current conditions rather than last quarter\'s assumptions.\n      Congestion at UK ports moves week to week, which is why this report is\n      republished weekly rather than left static.',
                 'Book against dated evidence and a fresh carrier/terminal check rather than last quarter\'s assumptions. Congestion at UK ports moves week to week, which is why this report is republished as dated editions rather than left static &mdash; and why the scores above should not be used as live conditions.'),
                # Citation box: wait, canonical-exact suggested citation.
                ('<h3 style="margin-top:0">Citation &amp; reuse licence</h3>',
                 '<h3 style="margin-top:0">Citation &amp; reuse &mdash; please wait for verification</h3>'),
                ("""      <p>This dataset is published for public reference and is
            <strong>free to cite, quote and republish with attribution</strong>
            (CC BY 4.0). Journalists, analysts and other freight businesses are welcome
            to use it.</p>""",
                 """      <p><strong>Please do not cite, quote or republish the scores,
            waits or queues in this 23 December 2026 edition yet.</strong> They are
            Carrgo estimates pending vessel-data verification scheduled for
            28 December 2026. Carrgo will update this page once that verification
            is complete; if the figures cannot be verified, this labelling stays
            and the edition will be corrected or withdrawn. You may link to this
            page itself, with its date, in the meantime.</p>"""),
                ('<p><strong>Suggested citation:</strong><br>',
                 '<p><strong>Suggested citation for this page (not for the unverified scores):</strong><br>'),
                ("""      <p><strong>Want the raw data?</strong> Every edition is published as open
            CSV and JSON on GitHub:""",
                 """      <p><strong>Raw data:</strong> the same limitation applies to the
            score fields in the CSV and JSON on GitHub &mdash; do not reuse them
            until verification is confirmed:"""),
                ('carrgo-uk-port-congestion-data</a> — machine-readable, versioned, and free\n        to use under the same licence.</p>',
                 'carrgo-uk-port-congestion-data</a>.</p>'),
            ]
            for old, new in reps:
                html = html.replace(old, new)
            if 'data-congestion-trust="package-b"' not in html:
                trust = (
                    '<section data-congestion-trust="package-b" '
                    'aria-labelledby="congestion-trust"><h2 id="congestion-trust">'
                    'How to read these scores &mdash; estimates, pending '
                    'verification</h2><p><strong>The scores, waits, queues and '
                    'berth-use figures in this 23 December 2026 edition are '
                    'Carrgo estimates, not verified measurements.</strong> They '
                    'are pending vessel-data verification scheduled for '
                    '28 December 2026. Until Carrgo confirms that verification '
                    'on this page, treat the figures as indicative only and '
                    '<strong>do not cite or republish them</strong>. This is a '
                    'dated edition, not live conditions. For dated primary-source '
                    'notices and limitations, see the '
                    '<a href="/resources/port-congestion-tracker/">port evidence '
                    'tracker</a>.</p></section>'
                )
                anchor = '<h2>Which UK port had the lowest estimated score in this edition?</h2>'
                html = html.replace(anchor, trust + anchor, 1) if anchor in html \
                    else html.replace('</body>', trust + '</body>', 1)
        if 'data-christmas-terminal-update' not in html:
            anchor = '<h2>What importers should do about it</h2>'
            html = html.replace(anchor, christmas + anchor, 1) if anchor in html \
                else html.replace('</body>', christmas + '</body>', 1)
        if html != orig:
            report.write_text(html, encoding="utf-8")
            print("package B + Christmas applied: report")

    # --- Tracker + news: Christmas box only (no scores cited) ---
    for rel, anchor in (
        ("resources/port-congestion-tracker/index.html",
         '<h2>Methodology and limitations</h2>'),
        ("news/index.html", '<h2>Original data series</h2>'),
    ):
        page = output_dir / rel
        if not page.exists():
            print("package B: missing", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        if 'data-christmas-terminal-update' in html:
            continue
        if anchor in html:
            html = html.replace(anchor, christmas + anchor, 1)
        elif '</main>' in html:
            html = html.replace('</main>', christmas + '</main>', 1)
        else:
            html = html.replace('</body>', christmas + '</body>', 1)
        page.write_text(html, encoding="utf-8")
        print("Christmas box applied:", rel)


def build_redirect_html(source_route, target_route, target_meta):
    """Create a GitHub Pages-compatible redirect page for legacy URLs."""

    target_url = normalize_page_url(f"https://www.carrgo.co.uk{target_route}")
    title = f"Redirecting to {target_meta.get('h1', 'Carrgo Freight Solutions')}"
    description = target_meta.get("description", "Carrgo Freight Solutions")

    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="robots" content="noindex, follow" />
  <link rel="canonical" href="{target_url}" />
  <meta http-equiv="refresh" content="0; url={target_url}" />
  <script>location.replace("{target_url}");</script>
</head>
<body>
  <main style="max-width:720px;margin:48px auto;padding:24px;font-family:system-ui,sans-serif;line-height:1.6">
    <h1>Redirecting</h1>
    <p>The page <code>{source_route}</code> has moved.</p>
    <p><a href="{target_url}">Continue to {target_url}</a></p>
  </main>
</body>
</html>
"""


def build_html(route, meta, base_html, is_404=False):
    """Build a static HTML page for a given route."""
    
    title = meta["title"]
    description = meta["description"]
    keywords = meta.get("keywords", "")
    canonical = normalize_page_url(meta["canonical"])
    h1 = meta.get("h1", title.split("|")[0].strip())
    static_body = meta.get("staticBody", "")
    if "<h2" not in static_body:
        static_body = f"<h2>{h1}: what UK importers need to know</h2>\n<p>{description}</p>\n" + static_body
    if "data-bridge-release" not in static_body and route not in ("/",):
        static_body += (
            '<h2>Plan your shipment with Carrgo</h2>'
            '<p>Carrgo coordinates collection, freight booking, UK customs clearance and final delivery '
            'for commercial importers, with each cost itemised in the quote before you commit. '
            'Compare <a href="/routes/china-to-uk/">China to UK shipping</a>, '
            '<a href="/routes/germany-to-uk/">Germany to UK freight</a> and '
            '<a href="/routes/usa-to-uk/">USA to UK shipping</a>, check dated '
            '<a href="/resources/port-congestion-tracker/">UK port conditions</a>, or '
            '<a href="/get-a-quote/">request an itemised freight quote</a> with your origin, '
            'destination, cargo weight and dimensions.</p>'
        )
    og_image = meta.get("ogImage", "https://www.carrgo.co.uk/og-image.png")
    noindex = meta.get("noindex", False)
    structured_data = meta.get("structuredData", [])
    
    robots = "noindex, nofollow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
    
    # Build breadcrumb schema for all pages except homepage
    breadcrumb_sd = ""
    if route != "/":
        parts = route.strip("/").split("/")
        if len(parts) >= 1:
            item_list = []
            # Home
            item_list.append({
                "@type": "ListItem",
                "position": 1,
                "name": "Home",
                "item": "https://www.carrgo.co.uk/"
            })
            # Build cumulative path
            cumulative = ""
            for i, part in enumerate(parts, start=2):
                cumulative += "/" + part
                # Clean up name
                name = part.replace("-", " ").title()
                # Special name mappings
                if part == "sea-freight":
                    name = "Sea Freight"
                elif part == "air-freight":
                    name = "Air Freight"
                elif part == "road-freight":
                    name = "Road Freight"
                elif part == "rail-freight-china-uk":
                    name = "Rail Freight China to UK"
                elif part == "customs-clearance":
                    name = "Customs Clearance"
                elif part == "door-to-door":
                    name = "Door-to-Door"
                elif part == "amazon-fba-freight":
                    name = "Amazon FBA Freight"
                elif part == "container-shipping":
                    name = "Container Shipping"
                elif part == "air-cargo":
                    name = "Air Cargo"
                elif part == "china-to-uk":
                    name = "China to UK"
                elif part == "germany-to-uk":
                    name = "Germany to UK"
                elif part == "netherlands-to-uk":
                    name = "Netherlands to UK"
                elif part == "india-to-uk":
                    name = "India to UK"
                elif part == "usa-to-uk":
                    name = "USA to UK"
                elif part == "turkey-to-uk":
                    name = "Turkey to UK"
                elif part == "uae-to-uk":
                    name = "UAE to UK"
                elif part == "spain-to-uk":
                    name = "Spain to UK"
                elif part == "belfast-northern-ireland":
                    name = "Belfast & Northern Ireland"
                elif part == "dublin-ireland":
                    name = "Dublin & Ireland"
                elif part == "port-congestion-tracker":
                    name = "Port Congestion Tracker"
                elif part == "shipping-guides":
                    name = "Shipping Guides"
                elif part == "container-size-guide":
                    name = "Container Size Guide"
                elif part == "incoterms-guide":
                    name = "Incoterms Guide"
                elif part == "freight-faqs":
                    name = "Freight FAQs"
                elif part == "case-studies":
                    name = "Case Studies"
                elif part == "our-process":
                    name = "Our Process"
                elif part == "post-brexit-customs-guide":
                    name = "Post-Brexit Customs Guide"
                elif part == "testimonials":
                    name = "Testimonials"
                elif part == "cost-calculator":
                    name = "Cost Calculator"
                elif part == "port-comparison":
                    name = "Port Comparison"
                elif part == "ecommerce":
                    name = "Ecommerce"
                elif part == "manufacturing":
                    name = "Manufacturing"
                elif part == "retail":
                    name = "Retail"
                elif part == "automotive":
                    name = "Automotive"
                elif part == "construction":
                    name = "Construction"
                elif part == "electronics":
                    name = "Electronics"
                elif part == "medical":
                    name = "Medical"
                elif part == "furniture":
                    name = "Furniture"
                elif part == "felixstowe":
                    name = "Felixstowe Port"
                elif part == "southampton":
                    name = "Southampton Port"
                elif part == "london-gateway":
                    name = "London Gateway"
                elif part == "liverpool":
                    name = "Liverpool Port"
                elif part == "bristol":
                    name = "Bristol Port"
                elif part == "tilbury":
                    name = "Tilbury Port"
                elif part == "immingham":
                    name = "Immingham Port"
                elif part == "grangemouth":
                    name = "Grangemouth Port"
                elif part == "holyhead":
                    name = "Holyhead Port"
                elif part == "belfast":
                    name = "Belfast Port"
                elif part == "larne":
                    name = "Larne Port"
                elif part == "londonderry":
                    name = "Londonderry Port"
                elif part == "dublin":
                    name = "Dublin Port"
                elif part == "cork":
                    name = "Cork Port"
                elif part == "rosslare-europort":
                    name = "Rosslare Europort"
                elif part == "shannon-foynes":
                    name = "Shannon Foynes"
                elif part == "waterford":
                    name = "Waterford Port"
                
                item_list.append({
                    "@type": "ListItem",
                    "position": i,
                    "name": name,
                    "item": normalize_page_url(f"https://www.carrgo.co.uk{cumulative}")
                })
            
            breadcrumb_schema = {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": item_list
            }
            breadcrumb_sd = f'<script type="application/ld+json">{json.dumps(breadcrumb_schema, ensure_ascii=False)}</script>\n'
    
    # Build structured data scripts
    sd_scripts = ""
    for sd in structured_data:
        sd_scripts += f'<script type="application/ld+json">{json.dumps(sd, ensure_ascii=False)}</script>\n'
    sd_scripts += breadcrumb_sd
    
    # Build the <head> meta block
    meta_block = f"""<title>{title}</title>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="description" content="{description}" />
<meta name="keywords" content="{keywords}" />
<meta name="author" content="CARRGO FREIGHT LTD" />
<meta name="robots" content="{robots}" />
<link rel="canonical" href="{canonical}" />
<link rel="alternate" hreflang="en-gb" href="{canonical}" />
<link rel="preconnect" href="https://fonts.googleapis.com" crossorigin />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{description}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{og_image}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:type" content="image/png" />
<meta property="og:image:alt" content="{title}" />
<meta property="og:locale" content="en_GB" />
<meta property="og:site_name" content="Carrgo Freight Solutions" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{description}" />
<meta name="twitter:image" content="{og_image}" />
<meta name="twitter:image:alt" content="{title}" />
<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
<meta name="theme-color" content="#1A6DFF" />
{sd_scripts}"""
    
    # Calculate relative asset path
    depth = route.count("/") - 1 if route != "/" else 0
    prefix = "../" * depth if depth > 0 else ""
    
    # Replace the entire <head> content from <title> to first <script type="module">
    pattern = re.compile(r'<title>.*?</title>.*?(?=<script type="module")', re.DOTALL)
    html = pattern.sub(meta_block + '\n', base_html, count=1)
    
    # Adjust relative paths for nested routes
    if depth > 0:
        html = html.replace('src="./assets/', f'src="{prefix}assets/')
        html = html.replace('href="./assets/', f'href="{prefix}assets/')
    
    # Prerender-lite (22 Dec 2026): static content inside #root so non-rendering
    # crawlers index it; React createRoot clears the container on mount, and
    # no-JS visitors still see the content. Do NOT wrap in <noscript> only.
    noscript = f'''<div id="root">
<div style="max-width:800px;margin:40px auto;padding:20px;font-family:system-ui,sans-serif;line-height:1.6">
<h1>{h1}</h1>
<p>{description}</p>
{static_body}
<p><strong>Carrgo</strong> is the trading name of CARRGO FREIGHT LTD (company 17480219), registered at 66 Paul Street, London, England, EC2A 4NA.</p>
<p><a href="https://www.carrgo.co.uk/get-a-quote/">Request a shipment-specific quote</a> | <a href="https://www.carrgo.co.uk/contact/">Contact us</a></p>
<p><strong>Who we help:</strong> UK importers, exporters, procurement managers, logistics managers, manufacturers, ecommerce businesses, Amazon FBA sellers, wholesalers, retailers, and customs-clearance customers.</p>
<p><strong>Services:</strong> <a href="https://www.carrgo.co.uk/services/sea-freight/">Sea Freight</a> | <a href="https://www.carrgo.co.uk/services/air-freight/">Air Freight</a> | <a href="https://www.carrgo.co.uk/services/road-freight/">Road Freight</a> | <a href="https://www.carrgo.co.uk/services/customs-clearance/">Customs Clearance</a> | <a href="https://www.carrgo.co.uk/resources/port-congestion-tracker/">Port Tracker</a></p>
</div>
</div>
'''
    
    html = html.replace('<div id="root"></div>', noscript)
    
    return html


def apply_ctr_citation_20261225(output_dir):
    """Approved SEO-006/031/033 (25 Dec 2026, idempotent): CTR title for
    congestion report + citable DOI block on dataset/tracker pages.
    Own distribution only; not an independent citation claim."""
    report = output_dir / "resources/uk-port-congestion-report/index.html"
    if report.exists():
        h = report.read_text(encoding="utf-8", errors="ignore")
        h = h.replace("<title>UK Port Congestion Report | Carrgo</title>",
                      "<title>UK Port Congestion Report 31 Dec 2026 | 17 Ports | Carrgo</title>")
        report.write_text(h, encoding="utf-8")
    cite = ('<section data-cite-dataset="2026-12-18"><h2>Cite this dataset</h2>'
            '<p>UK and Ireland ports: inbound vessels observed, 18 December 2026. '
            'Figshare DOI: <a href="https://doi.org/10.6084/m9.figshare.35491909">10.6084/m9.figshare.35491909</a>. '
            'Zenodo DOI: <a href="https://doi.org/10.5281/zenodo.25627250">10.5281/zenodo.25627250</a>. '
            'CC BY 4.0. Dated snapshot checked 18 Dec 2026; inbound vessels observed is not a congestion score.</p></section>')
    for rel in ("news/uk-ireland-port-inbound-data-2026-12-18/index.html",
                "resources/port-congestion-tracker/index.html"):
        page = output_dir / rel
        if not page.exists(): continue
        h = page.read_text(encoding="utf-8", errors="ignore")
        if "data-cite-dataset" in h: continue
        h = h.replace("</main>", cite + "</main>", 1) if "</main>" in h else h.replace("</body>", cite + "</body>", 1)
        page.write_text(h, encoding="utf-8"); print("ctr/citation applied", rel)



def apply_internal_pages_20261225(output_dir):
    """Approved 25 Dec 2026 (idempotent): on-page fixes for preserved
    pages the ROUTES dict does not generate, plus a heading guarantee.

    - Trim the two meta descriptions over 155 chars (description, og and
      twitter copies kept in sync).
    - Trim titles over 60 chars (title, og:title, twitter:title synced).
    - Date each congestion-report archive edition H1 so no two pages
      share an H1; the main report keeps its current-edition H1.
    - Link every dated edition from the tracker and main report so
      archive editions are not single-inlink pages.
    - Guarantee heading structure on indexable pages: at least one H2,
      no empty H2/H3, no H3 before the first H2.
    """
    meta_trims = {
        "routes/uk-to-belgium/index.html":
            "Freight from the UK to Belgium via ferry, Channel Tunnel and "
            "container services to Antwerp and Zeebrugge, with customs "
            "coordinated. Get a quote.",
        "routes/uk-to-france/index.html":
            "Road freight from the UK to France via Dover-Calais and "
            "Channel Tunnel, with UK export and French import customs "
            "coordinated. Get a quote.",
    }
    title_trims = {
        "UK-India CETA Tariffs 2027: 1 January Step-Down Guide | Carrgo":
            "UK-India CETA Tariffs 2027: Step-Down Guide | Carrgo",
        "UK &amp; Ireland Port Inbound Vessels Data — 18 Dec 2026 | Carrgo":
            "UK &amp; Ireland Port Inbound Data — 18 Dec 2026 | Carrgo",
        "UK & Ireland Port Inbound Vessels Data — 18 Dec 2026 | Carrgo":
            "UK & Ireland Port Inbound Data — 18 Dec 2026 | Carrgo",
        "Shipping from France to UK | DDP Door-to-Door &amp; Customs | Carrgo":
            "Shipping from France to UK | DDP &amp; Customs | Carrgo",
        "Shipping from France to UK | DDP Door-to-Door & Customs | Carrgo":
            "Shipping from France to UK | DDP & Customs | Carrgo",
        "Shipping from Germany to UK | DDP Door-to-Door &amp; Customs | Carrgo":
            "Shipping from Germany to UK | DDP &amp; Customs | Carrgo",
        "Shipping from Germany to UK | DDP Door-to-Door & Customs | Carrgo":
            "Shipping from Germany to UK | DDP & Customs | Carrgo",
        "Shipping from Switzerland to UK | Road Freight &amp; Customs | Carrgo":
            "Shipping from Switzerland to UK | Road &amp; Customs | Carrgo",
        "Shipping from Switzerland to UK | Road Freight & Customs | Carrgo":
            "Shipping from Switzerland to UK | Road & Customs | Carrgo",
        "Shipping from USA to UK | DDP Door-to-Door &amp; Customs | Carrgo":
            "Shipping from USA to UK | DDP &amp; Customs | Carrgo",
        "Shipping from USA to UK | DDP Door-to-Door & Customs | Carrgo":
            "Shipping from USA to UK | DDP & Customs | Carrgo",
        "Free Port Delay Cost Calculator | Demurrage &amp; Detention | Carrgo":
            "Free Port Delay Cost Calculator | Carrgo",
        "Free Port Delay Cost Calculator | Demurrage & Detention | Carrgo":
            "Free Port Delay Cost Calculator | Carrgo",
    }
    editions = ["2026-09-11", "2026-09-18", "2026-09-25", "2026-10-09",
                "2026-10-16", "2026-10-23", "2026-10-30", "2026-12-18",
                "2026-12-23", "2026-12-31"]
    edition_links = (
        '<section data-internal-pages-20261225="editions">'
        '<h2>Dated report editions</h2><ul>'
        + "".join(
            f'<li><a href="/resources/uk-port-congestion-report/{d}/">'
            f'UK port congestion report — {d} edition</a></li>'
            for d in editions)
        + '</ul><p>Each edition is a dated snapshot. Check the date '
          'before using it to plan a shipment; unknown does not mean '
          'normal operations.</p></section>')

    for page in sorted(output_dir.rglob("*.html")):
        if page.name == "404.html":
            continue
        rel = page.relative_to(output_dir).as_posix()
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        if re.search(r'<meta http-equiv="refresh"|<h1>Redirecting</h1>',
                     html, re.I):
            continue
        if rel in meta_trims:
            new_meta = meta_trims[rel]
            for pat in (r'(<meta name="description" content=")[^"]*(")',
                        r'(<meta property="og:description" content=")[^"]*(")',
                        r'(<meta name="twitter:description" content=")[^"]*(")'):
                html = re.sub(pat, r"\g<1>" + new_meta + r"\g<2>", html,
                              count=1)
        for old_title, new_title in title_trims.items():
            if old_title in html:
                html = html.replace(old_title, new_title)
        # Date archive-edition H1s (genuine duplicates before this fix).
        m = re.match(r"resources/uk-port-congestion-report/(\d{4}-\d{2}-\d{2})/index\.html$", rel)
        if m:
            dated = ("UK &amp; Ireland Port Congestion Report — "
                     + m.group(1) + " edition")
            html = re.sub(r"(<h1[^>]*>)[^<]*(</h1>)",
                          r"\g<1>" + dated + r"\g<2>", html, count=1)
        if rel in ("resources/port-congestion-tracker/index.html",
                   "resources/uk-port-congestion-report/index.html"):
            if 'data-internal-pages-20261225="editions"' not in html:
                html = (html.replace("</main>", edition_links + "</main>", 1)
                        if "</main>" in html
                        else html.replace("</body>", edition_links + "</body>", 1))
        robots = re.search(r'<meta name="robots" content="([^"]*)"', html, re.I)
        if robots and "noindex" in robots.group(1).lower():
            if html != orig:
                page.write_text(html, encoding="utf-8")
                print("internal-pages applied", rel)
            continue
        # Heading guarantee: no empty headings, H3 only after an H2,
        # and at least one H2 on every indexable page.
        html = re.sub(r"<h([23])[^>]*>\s*</h\1>", "", html, flags=re.I)
        first_h2 = re.search(r"<h2[\s>]", html, re.I)
        first_h3 = re.search(r"<h3[\s>]", html, re.I)
        if first_h3 and (not first_h2 or first_h3.start() < first_h2.start()):
            head, tail = html[:first_h3.start()], html[first_h3.start():]
            tail = re.sub(r"<h3(\s[^>]*)?>", r"<h2\1>", tail, count=1, flags=re.I)
            tail = re.sub(r"</h3>", "</h2>", tail, count=1, flags=re.I)
            html = head + tail
            first_h2 = re.search(r"<h2[\s>]", html, re.I)
        if not first_h2:
            block = ('<section data-internal-pages-20261225="heading">'
                     '<h2>Plan your shipment with Carrgo</h2>'
                     '<p>Compare <a href="/services/">freight services</a> '
                     'and <a href="/routes/">shipping routes</a>, check '
                     '<a href="/services/customs-clearance/">UK customs '
                     'clearance</a>, or <a href="/get-a-quote/">request a '
                     'shipment-specific quote</a>.</p></section>')
            html = (html.replace("</main>", block + "</main>", 1)
                    if "</main>" in html
                    else html.replace("</body>", block + "</body>", 1))
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("internal-pages applied", rel)


def apply_instagram_internal_linking_20261226(output_dir):
    """Owner-approved 26 Dec 2026: internal-linking tactic for 17 Carrgo
    keywords (pallets/air-freight keywords removed by owner). One owner
    page per keyword; up to 3 relevant source pages link to it. Where the
    exact phrase already exists unlinked in body copy it is linked in
    place; otherwise one natural sentence is added (grouped into a single
    paragraph per source page). Idempotent via data-il-20261226 markers.
    No new pages, no address/phone/WhatsApp, no cross-brand links."""
    entries = [('freight forwarders', 'blog/container-shipping-companies-vs-freight-forwarders/', '/', 'inplace', 'freight forwarders', 'Compare Carrgo with other freight forwarders on total landed scope before you book.'), ('freight forwarders', 'services/container-shipping/', '/', 'inplace', 'freight forwarders', 'See how Carrgo compares with other freight forwarders for UK imports.'), ('freight forwarders', 'blog/freight-forwarding-services-explained/', '/', 'inplace', 'freight forwarders', 'Compare freight forwarders on scope, customs and delivery, not the ocean rate alone.'), ('freight forwarding', 'services/', '/', 'inplace', 'freight forwarding', 'Start with Carrgo freight forwarding for sea, air, road and rail imports.'), ('freight forwarding', 'resources/our-process/', '/', 'inplace', 'freight forwarding', 'This is how freight forwarding with Carrgo works, from quote to delivery.'), ('freight forwarding', 'blog/international-freight-forwarding-guide/', '/', 'inplace', 'freight forwarding', 'For freight forwarding into the UK, compare route, customs and delivery in one quote.'), ('cargo freight forwarder', 'blog/how-to-choose-cargo-shipping-company/', '/cargo-shipping-company/', 'sentence', 'cargo freight forwarder', 'Choosing a cargo freight forwarder comes down to route coverage, customs scope and itemised pricing.'), ('cargo freight forwarder', 'services/door-to-door/', '/cargo-shipping-company/', 'sentence', 'cargo freight forwarder in the UK', 'Carrgo acts as your cargo freight forwarder in the UK from supplier collection to final delivery.'), ('cargo freight forwarder', 'freight-forwarder-manchester/', '/cargo-shipping-company/', 'sentence', 'cargo freight forwarder', 'North West importers can use Carrgo as their cargo freight forwarder for sea, air and road cargo.'), ('logistics services', 'industries/ecommerce/', '/services/logistics/', 'sentence', 'logistics services', 'Our logistics services join inbound freight, customs and fulfilment delivery in one plan.'), ('logistics services', 'services/door-to-door/', '/services/logistics/', 'sentence', 'logistics services', 'Door-to-door freight sits inside wider logistics services covering consolidation and final delivery.'), ('logistics services', 'industries/manufacturing/', '/services/logistics/', 'sentence', 'UK logistics services', 'Manufacturers can plan raw-material imports through Carrgo UK logistics services.'), ('warehousing uk', 'services/logistics/', '/services/warehousing/', 'sentence', 'Warehousing UK', 'See Warehousing UK for storage, pick and pack alongside your inbound freight.'), ('warehousing uk', 'services/amazon-fba-freight/', '/services/warehousing/', 'sentence', 'warehousing UK', 'FBA sellers can combine freight with warehousing UK storage before booked delivery.'), ('warehousing uk', 'guides/customs-clearance/', '/services/warehousing/', 'sentence', 'UK warehousing', 'After clearance, UK warehousing can hold stock for pick, pack and onward delivery.'), ('ship from usa to uk', 'services/sea-freight/', '/routes/usa-to-uk/', 'sentence', 'ship from USA to UK', 'If you need to ship from USA to UK by sea, compare FCL and LCL options with customs included.'), ('ship from usa to uk', 'blog/cargo-shipping-guide-uk-importers/', '/routes/usa-to-uk/', 'sentence', 'shipping from the USA to the UK', 'For shipping from the USA to the UK, check sea and air options against your ready date.'), ('ship from usa to uk', 'resources/freight-faqs/', '/routes/usa-to-uk/', 'sentence', 'ship from the USA to the UK', 'To ship from the USA to the UK, send origin, weight and dimensions for an itemised quote.'), ('container shipping', 'services/sea-freight/', '/services/container-shipping/', 'inplace', 'container shipping', 'Compare container shipping options for FCL and LCL loads.'), ('container shipping', 'cargo-shipping-company/', '/services/container-shipping/', 'inplace', 'container shipping', 'For full and shared loads, compare container shipping with customs and delivery.'), ('container shipping', 'routes/pakistan-to-uk/', '/services/container-shipping/', 'inplace', 'container shipping', 'Compare container shipping from Pakistan with air options for your cargo.'), ('cargo shipping', 'blog/cargo-shipping-guide-uk-importers/', '/cargo-shipping-company/', 'inplace', 'cargo shipping', 'Carrgo cargo shipping covers collection, freight, customs and delivery in one quote.'), ('cargo shipping', 'blog/door-to-door-cargo-shipping-explained/', '/cargo-shipping-company/', 'inplace', 'cargo shipping', 'Door-to-door cargo shipping is quoted with customs and final delivery included.'), ('cargo shipping', 'freight-forwarder-manchester/', '/cargo-shipping-company/', 'inplace', 'cargo shipping', 'Manchester importers can arrange cargo shipping by sea, air and road through Carrgo.'), ('international shipping', 'routes/', '/services/', 'sentence', 'international shipping', 'Browse international shipping services by mode, then choose your route.'), ('international shipping', 'blog/international-freight-forwarding-guide/', '/services/', 'sentence', 'international shipping services', 'Carrgo international shipping services cover freight, customs and final delivery.'), ('international shipping', 'resources/shipping-guides/', '/services/', 'sentence', 'international shipping', 'Plan international shipping with the right documents, Incoterm and customs scope.'), ('logistics uk', 'services/warehousing/', '/services/logistics/', 'sentence', 'Logistics UK', 'Logistics UK planning joins storage with inbound freight and final delivery.'), ('logistics uk', 'resources/our-process/', '/services/logistics/', 'sentence', 'logistics in the UK', 'Our process covers logistics in the UK from booking through customs to delivery.'), ('logistics uk', 'industries/retail/', '/services/logistics/', 'sentence', 'UK logistics', 'Retailers can coordinate seasonal imports through Carrgo UK logistics.'), ('shipping quote', 'blog/accurate-freight-shipping-quote-guide/', '/get-a-quote/', 'inplace', 'shipping quote', 'Request a shipping quote with origin, weight and dimensions for an itemised price.'), ('shipping quote', 'contact/', '/get-a-quote/', 'inplace', 'shipping quote', 'For a shipping quote, send your cargo details through the quote form.'), ('shipping quote', 'salesforce-freight-quote-readiness/', '/get-a-quote/', 'sentence', 'shipping quote', 'When your data is ready, request a shipping quote for the actual shipment.'), ('international shipping quote', 'blog/accurate-freight-shipping-quote-guide/', '/get-a-quote/', 'sentence', 'international shipping quote', 'An international shipping quote should separate freight, customs, port charges and delivery.'), ('international shipping quote', 'routes/china-to-uk/', '/get-a-quote/', 'sentence', 'international shipping quote', 'Request an international shipping quote for your China shipment with customs scope stated.'), ('international shipping quote', 'services/ddp-shipping-uk/', '/get-a-quote/', 'sentence', 'international shipping quote', 'Ask for an international shipping quote that states who is importer of record.'), ('freight forwarder uk', 'services/road-freight/', '/', 'inplace', 'freight forwarder uk', 'Carrgo is a freight forwarder UK businesses use for European road freight and customs.'), ('freight forwarder uk', 'about/', '/', 'sentence', 'freight forwarder in the UK', 'Carrgo is a freight forwarder in the UK for commercial importers and exporters.'), ('freight forwarder uk', 'resources/freight-faqs/', '/', 'sentence', 'UK freight forwarder', 'As a UK freight forwarder, Carrgo quotes freight, customs and delivery together.'), ('freight forwarding companies', 'blog/freight-forwarding-services-explained/', '/', 'sentence', 'freight forwarding companies', 'Compare freight forwarding companies on included scope before choosing a quote.'), ('freight forwarding companies', 'blog/how-to-choose-cargo-shipping-company/', '/', 'sentence', 'freight forwarding companies in the UK', 'Shortlist freight forwarding companies in the UK by route coverage and itemised pricing.'), ('freight forwarding companies', 'resources/our-process/', '/', 'sentence', 'freight forwarding companies', 'Unlike many freight forwarding companies, Carrgo states exclusions on the quote.'), ('freight forwarder near me', 'contact/', '/', 'sentence', 'freight forwarder near me', 'Searching for a freight forwarder near me? Carrgo serves UK importers and exporters nationwide.'), ('freight forwarder near me', 'freight-forwarder-manchester/', '/', 'sentence', 'UK freight forwarder', 'If you want a UK freight forwarder rather than a local-only agent, start with Carrgo.'), ('freight forwarder near me', 'about/', '/', 'sentence', 'freight forwarder near you', 'Looking for a freight forwarder near you for commercial cargo? See what Carrgo covers.'), ('china to uk shipping', 'blog/sea-freight-fcl-lcl-port-delay-guide/', '/routes/china-to-uk/', 'sentence', 'shipping from China to the UK', 'For shipping from China to the UK, plan FCL or LCL around current port conditions.'), ('china to uk shipping', 'guides/woocommerce-importing/', '/routes/china-to-uk/', 'sentence', 'China to UK shipping', 'WooCommerce importers can plan China to UK shipping with customs and delivery included.'), ('china to uk shipping', 'resources/china-uk-rates-july-2026/', '/routes/china-to-uk/', 'sentence', 'China to UK shipping', 'For current China to UK shipping options, request a shipment-specific quote.'), ('customs clearance uk', 'guides/customs-clearance/', '/services/customs-clearance/', 'inplace', 'customs clearance uk', 'Use Carrgo customs clearance UK services for import and export entries.'), ('customs clearance uk', 'resources/post-brexit-customs-guide/', '/services/customs-clearance/', 'sentence', 'customs clearance in the UK', 'Carrgo handles customs clearance in the UK for commercial imports and exports.'), ('customs clearance uk', 'blog/uk-customs-clearance-process-2026.html', '/services/customs-clearance/', 'sentence', 'Customs clearance UK', 'Customs clearance UK scope, documents and duty treatment are confirmed on your quote.')]
    by_source = {}
    for entry in entries:
        by_source.setdefault(entry[1], []).append(entry)
    for source, items in by_source.items():
        rel = source if source.endswith(".html") else source + "index.html"
        page = output_dir / rel
        if not page.exists():
            print("internal-linking MISSING source", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        added_sentences = []
        for keyword, _source, owner, mode, anchor, sentence in items:
            slug = re.sub(r"[^a-z0-9]+", "-", keyword.lower()).strip("-")
            marker = 'data-il-20261226="' + slug + '"'
            if marker in html:
                continue
            linked = False
            if mode == "inplace":
                # Link first unlinked exact-phrase occurrence in body text
                # (outside links, headings, scripts and the head).
                head_end = html.lower().find("</head>")
                body = html[head_end:] if head_end != -1 else html
                prefix = html[:len(html) - len(body)]
                parts = re.split(r"(<a\b[^>]*>.*?</a>|<h[1-3]\b[^>]*>.*?</h[1-3]>|<script\b[^>]*>.*?</script>)",
                                 body, flags=re.I | re.S)
                for i, part in enumerate(parts):
                    if re.match(r"<(a|h[1-3]|script)\b", part, re.I):
                        continue
                    # Only search text segments, never tag attributes.
                    segs = re.split(r"(<[^>]+>)", part)
                    for j, seg in enumerate(segs):
                        if seg.startswith("<"):
                            continue
                        m = re.search(r"(?<![A-Za-z])" + re.escape(anchor) + r"(?![A-Za-z])", seg, re.I)
                        if m:
                            segs[j] = (seg[:m.start()]
                                       + '<a href="' + owner + '" ' + marker + ">"
                                       + seg[m.start():m.end()] + "</a>"
                                       + seg[m.end():])
                            parts[i] = "".join(segs)
                            linked = True
                            break
                    if linked:
                        break
                if linked:
                    html = prefix + "".join(parts)
            if not linked:
                m = re.search(re.escape(anchor), sentence, re.I)
                sent = (sentence[:m.start()]
                        + '<a href="' + owner + '" ' + marker + ">"
                        + sentence[m.start():m.end()] + "</a>"
                        + sentence[m.end():])
                added_sentences.append(sent)
        if added_sentences:
            block = ('<section data-il-20261226-block="1"><h2>Related Carrgo services</h2><p>'
                     + " ".join(added_sentences) + "</p></section>")
            if "data-il-20261226-block" not in html:
                anchor_tag = "<p><strong>Carrgo</strong> is the trading name"
                if anchor_tag in html:
                    html = html.replace(anchor_tag, block + anchor_tag, 1)
                elif "</main>" in html:
                    html = html.replace("</main>", block + "</main>", 1)
                else:
                    html = html.replace("</body>", block + "</body>", 1)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("internal-linking applied", rel)


def apply_keyword_internal_linking_20261227(output_dir):
    """Owner-approved 27 Dec 2026 (SEO-112 to SEO-118): internal links
    for 7 Carrgo keywords (volume unverified; pallet/air-freight
    keywords remain removed). One existing owner page per keyword;
    3 relevant source pages link to it with a natural sentence each,
    grouped into a single paragraph per source page. Idempotent via
    data-il-20261227 markers. No new pages, no address/phone/WhatsApp,
    no cross-brand links, no rates or transit-time claims."""
    entries = [
        ('road freight europe uk', 'routes/', '/services/road-freight/', 'road freight from Europe to the UK', 'For road freight from Europe to the UK, compare groupage and full loads with customs and delivery included.'),
        ('road freight europe uk', 'services/logistics/', '/services/road-freight/', 'European road freight to the UK', 'European road freight to the UK can sit inside a wider logistics plan with storage and final delivery.'),
        ('road freight europe uk', 'industries/manufacturing/', '/services/road-freight/', 'road freight from Europe to the UK', 'Manufacturers importing components can plan road freight from Europe to the UK with customs in one quote.'),
        ('rail freight china uk', 'routes/china-to-uk/', '/services/rail-freight-china-uk/', 'rail freight from China to the UK', 'Where sea is too slow for the deadline, compare rail freight from China to the UK on the same itemised scope.'),
        ('rail freight china uk', 'services/door-to-door/', '/services/rail-freight-china-uk/', 'China to UK rail freight', 'Door-to-door plans can use China to UK rail freight where the route and cargo suit it.'),
        ('rail freight china uk', 'resources/freight-faqs/', '/services/rail-freight-china-uk/', 'rail freight China to UK', 'For rail freight China to UK, send origin, weight and dimensions for a shipment-specific quote.'),
        ('door to door shipping china uk', 'routes/china-to-uk/', '/services/door-to-door/', 'door-to-door shipping from China to the UK', 'If you want one team end to end, ask for door-to-door shipping from China to the UK with customs scope stated.'),
        ('door to door shipping china uk', 'services/ddp-shipping-uk/', '/services/door-to-door/', 'door-to-door shipping from China', 'DDP terms pair with door-to-door shipping from China where the importer-of-record position is agreed first.'),
        ('door to door shipping china uk', 'blog/door-to-door-cargo-shipping-explained/', '/services/door-to-door/', 'door-to-door shipping to the UK', 'For China cargo, door-to-door shipping to the UK joins supplier collection, freight, customs and delivery.'),
        ('germany to uk shipping', 'industries/furniture/', '/routes/germany-to-uk/', 'Germany to UK shipping', 'Furniture importers sourcing in Germany can plan Germany to UK shipping with customs and delivery itemised.'),
        ('germany to uk shipping', 'routes/netherlands-to-uk/', '/routes/germany-to-uk/', 'Germany to UK shipping', 'Sourcing across both countries? Compare Germany to UK shipping alongside the Dutch route.'),
        ('germany to uk shipping', 'resources/post-brexit-customs-guide/', '/routes/germany-to-uk/', 'shipping from Germany to the UK', 'Post-Brexit, shipping from Germany to the UK needs a GB EORI and a UK import declaration.'),
        ('netherlands to uk shipping', 'routes/germany-to-uk/', '/routes/netherlands-to-uk/', 'Netherlands to UK shipping', 'Sourcing across both countries? Compare Netherlands to UK shipping alongside the German route.'),
        ('netherlands to uk shipping', 'industries/ecommerce/', '/routes/netherlands-to-uk/', 'Netherlands to UK shipping', 'Ecommerce sellers restocking from Dutch suppliers can plan Netherlands to UK shipping with customs included.'),
        ('netherlands to uk shipping', 'routes/belgium-to-uk/', '/routes/netherlands-to-uk/', 'shipping from the Netherlands to the UK', 'Benelux sourcing often compares Belgium with shipping from the Netherlands to the UK via Rotterdam.'),
        ('turkey to uk shipping', 'routes/', '/routes/turkey-to-uk/', 'Turkey to UK shipping', 'Turkey to UK shipping by road, sea or air is quoted per shipment with customs scope stated.'),
        ('turkey to uk shipping', 'industries/retail/', '/routes/turkey-to-uk/', 'Turkey to UK shipping', 'Retailers sourcing textiles and homeware can plan Turkey to UK shipping around seasonal deadlines.'),
        ('turkey to uk shipping', 'services/customs-clearance/', '/routes/turkey-to-uk/', 'shipping from Turkey to the UK', 'For shipping from Turkey to the UK, ATR documentation and the import declaration are planned together.'),
        ('india to uk shipping', 'routes/pakistan-to-uk/', '/routes/india-to-uk/', 'India to UK shipping', 'South Asia sourcing often compares Pakistan with India to UK shipping from Nhava Sheva, Mundra and Chennai.'),
        ('india to uk shipping', 'industries/manufacturing/', '/routes/india-to-uk/', 'India to UK shipping', 'Manufacturers importing components can compare India to UK shipping by sea and air on one scope.'),
        ('india to uk shipping', 'resources/shipping-guides/', '/routes/india-to-uk/', 'shipping from India to the UK', 'Before booking shipping from India to the UK, check documents, Incoterm and customs scope.'),
    ]
    by_source = {}
    for entry in entries:
        by_source.setdefault(entry[1], []).append(entry)
    for source, items in by_source.items():
        rel = source + "index.html"
        page = output_dir / rel
        if not page.exists():
            print("keyword-linking MISSING source", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        added = []
        for keyword, _source, owner, anchor, sentence in items:
            slug = re.sub(r"[^a-z0-9]+", "-", keyword.lower()).strip("-")
            marker = 'data-il-20261227="' + slug + '"'
            if marker in html:
                continue
            m = re.search(re.escape(anchor), sentence, re.I)
            assert m, (keyword, anchor)
            added.append(sentence[:m.start()]
                         + '<a href="' + owner + '" ' + marker + ">"
                         + sentence[m.start():m.end()] + "</a>"
                         + sentence[m.end():])
        if added:
            block = ('<section data-il-20261227-block="1"><h2>Related Carrgo routes and services</h2><p>'
                     + " ".join(added) + "</p></section>")
            if "data-il-20261227-block" not in html:
                anchor_tag = "<p><strong>Carrgo</strong> is the trading name"
                if anchor_tag in html:
                    html = html.replace(anchor_tag, block + anchor_tag, 1)
                elif "</main>" in html:
                    html = html.replace("</main>", block + "</main>", 1)
                else:
                    html = html.replace("</body>", block + "</body>", 1)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("keyword-linking applied", rel)



def apply_seo131_20261227(output_dir):
    """Owner-approved 27 Dec 2026 (SEO-131): congestion/quote experiment.

    GSC 28 Nov-25 Dec: congestion queries already win (uk port congestion
    pos 6.3, CTR 8.6%; port congestion uk pos 6.9, CTR 9.7%), so the
    report/tracker titles, H1s and metas are left untouched and the
    legacy /port-congestion-in-the-uk/ 404 consolidates into the report
    via STATIC_REDIRECTS. The one clearly missing piece is on the quote
    owner: /get-a-quote/ never used the exact "cargo quote" phrase
    (109 impressions, pos 58.1, CTR 0.9%). Add one short section there
    naming what a cargo quote needs and linking the congestion report
    and customs scope. Idempotent via data-seo131 marker. No rates,
    transit times, superlatives, address, phone or WhatsApp added."""
    page = output_dir / "get-a-quote/index.html"
    if not page.exists():
        print("seo131 MISSING get-a-quote/index.html")
        return
    html = page.read_text(encoding="utf-8", errors="ignore")
    if 'data-seo131="cargo-quote"' in html:
        return
    block = (
        '<section data-seo131="cargo-quote"><h2>Cargo quote for UK '
        'imports and exports</h2><p>For a cargo quote, send the origin, '
        'UK destination postcode, goods description and commodity code '
        'if known, weight, dimensions or volume, Incoterm and '
        'cargo-ready date. Carrgo itemises collection, freight, '
        '<a href="/services/customs-clearance/">UK customs clearance</a> '
        'and final delivery, and states exclusions before you commit. '
        'Before booking, check the dated '
        '<a href="/resources/uk-port-congestion-report/">UK port '
        'congestion report</a> for the arrival port, then request the '
        'quote on the same scope so port conditions, customs and '
        'delivery are planned together.</p></section>')
    anchor_tag = "<p><strong>Carrgo</strong> is the trading name"
    if anchor_tag in html:
        html = html.replace(anchor_tag, block + anchor_tag, 1)
    elif "</main>" in html:
        html = html.replace("</main>", block + "</main>", 1)
    else:
        html = html.replace("</body>", block + "</body>", 1)
    page.write_text(html, encoding="utf-8")
    print("seo131 applied get-a-quote/index.html")



def apply_seo135_20261227(output_dir):
    """Owner-approved 27 Dec 2026 (SEO-135): Carrgo GEO package.

    Direct answer near the top plus visible FAQs aligned word-for-word
    with new FAQPage schema on the four owner pages the 27 Dec GEO audit
    found without FAQPage: China route, customs guide, get-a-quote and
    freight FAQs. Content is grounded in facts already on those pages;
    no rates, transit times, superlatives, reviews, address, phone or
    WhatsApp added, and no pallet or air-freight targeting. The UK port
    congestion report is a ranking winner already carrying a dated
    direct answer with limitations, so it is deliberately untouched.
    The SEO-131 cargo-quote section on /get-a-quote/ is preserved (this
    pass runs after it). Idempotent via data-seo135 markers."""
    pages = {
        "routes/china-to-uk/index.html": (
            "Shipping from China to the UK is quoted per shipment, not at "
            "a fixed headline rate, because cost depends on mode, volume, "
            "scope and current carrier charges. Sea freight suits volume "
            "cargo as a full container (FCL) or shared container space "
            "(LCL) for smaller orders, and rail freight via the "
            "China-Europe corridor is a middle option where the route and "
            "cargo suit it. A Carrgo quote itemises collection, "
            "international freight, UK customs clearance, duty and import "
            "VAT handling and final delivery, and states what is excluded.",
            [
                ("How much does it cost to ship goods from China to the UK?",
                 "There is no single fixed price. The cost is driven by "
                 "mode, volume and scope, so Carrgo quotes each China to "
                 "UK shipment individually and itemises collection, "
                 "international freight, UK customs clearance, duty and "
                 "import VAT handling and final delivery, stating what "
                 "is excluded before you commit."),
                ("Sea freight or rail freight from China to the UK: which is better?",
                 "Sea freight as a full container (FCL) suits volume "
                 "cargo and shared container space (LCL) suits smaller "
                 "orders. Rail freight via the China-Europe corridor is "
                 "a middle option where the route and cargo suit it. "
                 "Choose by cargo size, weight, value and deadline, and "
                 "compare options on the same itemised scope."),
                ("What documents does a China to UK shipment need for UK customs?",
                 "A commercial invoice showing what you are buying, from "
                 "whom and for how much; a packing list with contents, "
                 "weight and dimensions; the transport document; your "
                 "EORI number; and the commodity code for the goods, "
                 "which affects duty, VAT and any restrictions."),
                ("DDP or DAP from China: who is importer of record?",
                 "DDP (delivered duty paid) bundles freight, UK duty and "
                 "import VAT handling into one price to your door. Under "
                 "DAP (delivered at place) you act as importer of record "
                 "and reclaim import VAT through your VAT return where "
                 "eligible. State the Incoterm agreed with your "
                 "supplier when you request your quote."),
            ],
        ),
        "guides/customs-clearance/index.html": (
            "UK customs clearance is the process of declaring imported "
            "goods to HMRC through the Customs Declaration Service "
            "(CDS), paying any duty and import VAT owed and presenting "
            "the correct paperwork, so the goods can be released for "
            "delivery. You need an EORI number, a commercial invoice, a "
            "packing list, the transport document and the commodity "
            "code for the goods. A customs broker or freight forwarder "
            "can submit the declaration on your behalf.",
            [
                ("How does UK customs clearance work for importers?",
                 "The declaration is submitted through the Customs "
                 "Declaration Service (CDS), any duty and import VAT "
                 "owed is paid or accounted for, HMRC may select the "
                 "shipment for a check, and once cleared the goods are "
                 "released for delivery to your warehouse. A forwarder "
                 "can submit the declaration before the goods arrive."),
                ("What paperwork do you need for UK customs clearance?",
                 "A commercial invoice showing what you are buying, from "
                 "whom and for how much; a packing list listing what is "
                 "in each box with weight and dimensions; the transport "
                 "document from the carrier; your EORI number; and the "
                 "commodity code for the goods. A certificate of origin "
                 "or import licence is sometimes also required."),
                ("Do I need an EORI number to import into the UK?",
                 "Importing into Great Britain needs a GB EORI number, "
                 "and Northern Ireland uses an XI EORI. Apply before "
                 "you import, because a missing EORI number is a common "
                 "cause of customs delay."),
                ("Freight forwarder vs customs broker: what is the difference?",
                 "A customs broker makes the customs declaration on your "
                 "behalf. A freight forwarder handles transport and "
                 "clearance together, so importers who want one point "
                 "of contact for collection, freight, customs and "
                 "delivery use a forwarder."),
                ("What causes UK customs clearance delays?",
                 "Common causes are a wrong commodity code, a missing "
                 "commercial invoice, an EORI number not provided, duty "
                 "or VAT unpaid, and restricted goods shipped without "
                 "the required licence. Checking documents and the "
                 "commodity code before shipping avoids most delays."),
            ],
        ),
        "get-a-quote/index.html": (
            "For an accurate freight quote, send the origin, UK delivery "
            "postcode, goods description and commodity code if known, "
            "weight and dimensions or volume, the Incoterm agreed with "
            "your supplier and the cargo-ready date. Carrgo quotes per "
            "shipment because freight rates and transit times change "
            "with carrier capacity, and a complete quote itemises "
            "collection, international freight, UK customs clearance, "
            "duty and import VAT handling where in scope, and final "
            "delivery, stating the exclusions and quote validity before "
            "you commit.",
            [
                ("What information do I need for an accurate freight quote?",
                 "The supplier collection point or origin port and "
                 "country of origin; the UK delivery postcode; a cargo "
                 "description with the commodity code if known; weight "
                 "and dimensions or volume; the Incoterm agreed with "
                 "the supplier and who is importer of record; and the "
                 "cargo-ready date and any delivery deadline."),
                ("What hidden charges should I check in a freight quote?",
                 "Check that the quote itemises collection, "
                 "international freight, UK customs clearance, duty and "
                 "import VAT handling where in scope, and final "
                 "delivery, and that it states the exclusions and quote "
                 "validity. Quotes are only comparable on the same "
                 "scope, so a lower headline price may simply exclude "
                 "customs or delivery."),
                ("Why is there no fixed price list for freight?",
                 "Freight rates and transit times change with carrier "
                 "capacity, route, cargo size and weight, so Carrgo "
                 "quotes per shipment on the actual cargo details "
                 "rather than publishing fixed price bands."),
                ("What if I do not know the exact dimensions yet?",
                 "Say so when you request the quote. Carrgo will quote "
                 "on the information available, then confirm the "
                 "details before booking."),
            ],
        ),
        "resources/freight-faqs/index.html": (
            "Freight forwarding cost, transit and customs treatment "
            "depend on the individual shipment, so there is no single "
            "fixed price that applies to every load. Carrgo coordinates "
            "collection, freight booking, UK customs clearance and "
            "final delivery for commercial importers, with each cost "
            "itemised in the quote and exclusions stated before you "
            "commit. Send the origin, destination, goods, weight or "
            "volume and timing for a shipment-specific quote.",
            [
                ("How much does freight forwarding cost?",
                 "It depends on the route, mode, cargo size and weight "
                 "and the scope included, so freight is quoted per "
                 "shipment. A complete quote itemises collection, "
                 "international freight, UK customs clearance, duty and "
                 "import VAT handling where in scope, and final "
                 "delivery, and states the exclusions."),
                ("What information makes a freight quote accurate?",
                 "The origin, UK delivery postcode, goods description "
                 "and commodity code if known, weight and dimensions or "
                 "volume, the Incoterm agreed with the supplier and the "
                 "cargo-ready date."),
                ("What documents do I need to import goods into the UK?",
                 "A commercial invoice, a packing list with weight and "
                 "dimensions, the transport document, your EORI number "
                 "(GB for Great Britain, XI for Northern Ireland) and "
                 "the commodity code for the goods."),
                ("What is the difference between DDP and DAP shipping to the UK?",
                 "DDP (delivered duty paid) bundles freight, UK duty "
                 "and import VAT handling into one price to your door. "
                 "Under DAP (delivered at place) you act as importer "
                 "of record and reclaim import VAT through your VAT "
                 "return where eligible."),
                ("Where can I find dated UK port congestion data?",
                 "Carrgo publishes a dated UK port congestion report "
                 "and port evidence tracker. Each edition is a dated "
                 "snapshot, not live conditions, so check the date "
                 "shown and the stated limitations before using it to "
                 "plan a shipment."),
            ],
        ),
    }
    for rel, (direct, faqs) in pages.items():
        page = output_dir / rel
        if not page.exists():
            print("seo135 MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        if 'data-seo135=' in html:
            continue
        direct_block = ('<section data-seo135="direct-answer"><p>'
                        "<strong>Direct answer:</strong> " + direct +
                        "</p></section>")
        if "</h1>" in html:
            html = html.replace("</h1>", "</h1>" + direct_block, 1)
        faq_html = "".join(
            "<h3>" + q + "</h3><p>" + a + "</p>" for q, a in faqs)
        faq_block = ('<section data-seo135="faq"><h2>Frequently asked '
                     "questions</h2>" + faq_html + "</section>")
        anchor_tag = "<p><strong>Carrgo</strong> is the trading name"
        if anchor_tag in html:
            html = html.replace(anchor_tag, faq_block + anchor_tag, 1)
        elif "</main>" in html:
            html = html.replace("</main>", faq_block + "</main>", 1)
        else:
            html = html.replace("</body>", faq_block + "</body>", 1)
        schema = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        }
        script = ('<script type="application/ld+json">'
                  + json.dumps(schema, ensure_ascii=False) + "</script>")
        if "</head>" in html:
            html = html.replace("</head>", script + "</head>", 1)
        page.write_text(html, encoding="utf-8")
        print("seo135 applied", rel)

def apply_def0001_20261227(output_dir):
    """DEF-0001 (owner approved 27 Dec 2026, "Fix all"): close the residual
    gaps left after the 24 Dec approved-234 pass.

    1. Stale 16 Dec 2026 congestion-score edition: already noindex +
       canonical to the current report + absent from sitemap, but the
       superseded note sat at the very bottom (no </main> on that page)
       and the page still invited citation ("Permanent record", "Free to
       cite", CC BY licence + suggested citation), claimed "live figures
       that update continuously", asked which port is most congested
       "right now", and carried Dataset + FAQPage JSON-LD. This pass puts
       a superseded banner directly under the H1, withdraws the citation
       invitation and live/right-now wording, re-dates the visible FAQ,
       and drops the Dataset/FAQPage schema (Breadcrumb kept). The dated
       table/scores stay as an honest archive record; nothing is deleted
       silently and the congestion winner/tracker are not touched.
    2. Quote/contact form: the static formsubmit.co form already exists in
       the server HTML inside #root (usable with no JavaScript; the React
       app replaces #root when JS runs), but required fields were not
       labelled as required, the phone field was not marked optional, and
       there was no explicit no-JS instruction. This pass labels required/
       optional fields in text, adds an aria-label and a <noscript> block
       with a prefilled mailto fallback to the existing support address.
       SEO-131 cargo-quote section and SEO-135 FAQ are preserved.
    Idempotent: safe to run on every build.
    """
    # --- 1. Stale 16 Dec edition ---
    stale = output_dir / "resources/uk-port-congestion-report/2026-12-16/index.html"
    if stale.exists():
        html = stale.read_text(encoding="utf-8", errors="ignore")
        orig = html
        # Re-assert non-indexable + canonical to current report (winner).
        html = re.sub(r'<meta name="robots" content="[^"]*"\s*/?>',
                      '<meta name="robots" content="noindex, follow" />',
                      html, count=1, flags=re.I)
        if 'name="robots"' not in html:
            html = html.replace("</head>",
                                '<meta name="robots" content="noindex, follow" /></head>', 1)
        html = re.sub(r'(<link rel="canonical" href=")[^"]+(")',
                      r'\g<1>https://www.carrgo.co.uk/resources/uk-port-congestion-report/\g<2>',
                      html, count=1)
        html = re.sub(r'(<meta property="og:url" content=")[^"]+(")',
                      r'\g<1>https://www.carrgo.co.uk/resources/uk-port-congestion-report/\g<2>',
                      html, count=1)
        # Superseded banner directly under the H1 (was bottom-of-page only).
        if "data-def0001-banner" not in html:
            banner = ('<p data-def0001-banner="2026-12-16"><strong>Superseded edition — '
                      'do not cite:</strong> this 16 December 2026 congestion-score edition '
                      'is kept as a dated archive record only. Its health scores, waits and '
                      'berth-use figures use a withdrawn methodology and must not be cited '
                      'or used to plan a shipment. See the '
                      '<a href="/resources/uk-port-congestion-report/">current UK port '
                      'congestion report</a> and the '
                      '<a href="/resources/port-congestion-tracker/">dated port evidence '
                      'tracker</a> for the latest dated evidence and limitations.</p>')
            html = re.sub(r"(</h1>)", r"\g<1>" + banner, html, count=1, flags=re.I)
        # Withdraw citation invitation / live / right-now wording.
        replacements = [
            ("Permanent record for 2026-12-16", "Superseded record for 2026-12-16"),
            ("<strong>Free to cite with attribution</strong>",
             "<strong>Not for citation — superseded methodology</strong>"),
            ("Free to cite with attribution", "Not for citation — superseded methodology"),
            ("Which UK port is most congested right now?",
             "Which UK port scored most congested in this superseded 2026-12-16 edition?"),
            ("Which UK ports are getting worse this week?",
             "Which UK ports were scored as getting worse in this superseded edition?"),
            ("Holyhead currently has the best conditions",
             "Holyhead had the highest score in this superseded edition"),
            ("Can I cite this port congestion data?",
             "Can I cite this superseded edition?"),
            ("Yes. This dataset is free to cite and republish with attribution to "
             "Carrgo Freight Solutions and a link to carrgo.co.uk.",
             "No. This edition is superseded and its scores must not be cited. "
             "Cite the current UK port congestion report instead, with its check date."),
            ("<h2>Live data and related tools</h2>", "<h2>Dated data and related tools</h2>"),
            ("This report is a dated snapshot. For live figures that update continuously:",
             "This report is a superseded dated snapshot. For the latest dated evidence:"),
            ("Live port congestion tracker", "Dated port evidence tracker"),
        ]
        for old, new in replacements:
            html = html.replace(old, new)
        # Citation licence section -> withdrawal notice (keep heading anchor
        # text honest; drop the suggested-citation invitation).
        html = re.sub(
            r"<h3[^>]*>Citation &amp; reuse licence</h3>.*?(?=</div>\s*<h2>|<h2>|</main>|</body>)",
            "<h3>Citation withdrawn for this edition</h3>"
            "<p>The citation and reuse licence previously shown here is withdrawn for "
            "this superseded edition: do not cite, quote or republish its health "
            "scores, waits or berth-use figures. For citable data use the "
            "<a href=\"/resources/uk-port-congestion-report/\">current UK port "
            "congestion report</a> and keep its check date with any figure.</p>",
            html, count=1, flags=re.S | re.I)
        # Drop Dataset/FAQPage JSON-LD (rich-result/citation invitations on a
        # noindex superseded page); keep BreadcrumbList and anything else.
        def _drop_stale_schema(m):
            try:
                data = json.loads(m.group(1))
            except Exception:
                return m.group(0)
            if isinstance(data, dict) and data.get("@type") in ("Dataset", "FAQPage"):
                return ""
            return m.group(0)
        html = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                      _drop_stale_schema, html, flags=re.S)
        if html != orig:
            stale.write_text(html, encoding="utf-8")
            print("def0001 applied resources/uk-port-congestion-report/2026-12-16/index.html")
    else:
        print("def0001 MISSING stale 2026-12-16 edition")

    # --- 2. Quote/contact no-JS form fallback ---
    noscript = (
        '<noscript><div data-def0001-noscript="quote-form">'
        "<h3>If the form does not work without JavaScript</h3>"
        "<p>The form above works without JavaScript. If it does not submit in your "
        "browser, email <a href=\"mailto:support@carrgo.co.uk?subject=Freight%20quote%20request"
        "&amp;body=Origin%3A%0ADestination%20(UK%20postcode)%3A%0AGoods%3A%0A"
        "Weight%20%2F%20volume%3A%0ADimensions%3A%0AIncoterm%3A%0ACargo-ready%20date%3A%0A"
        "Name%3A%0A\">support@carrgo.co.uk</a> with the origin, UK delivery postcode, "
        "goods description, weight or volume, dimensions if known, the Incoterm agreed "
        "with your supplier and your cargo-ready date.</p></div></noscript>")
    for rel in ("get-a-quote/index.html", "contact/index.html"):
        page = output_dir / rel
        if not page.exists():
            print("def0001 MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        if "data-static-quote-form" in html:
            # Accessible name + required/optional labelled in text (not
            # colour or placeholder alone).
            html = html.replace(
                '<form data-static-quote-form action="https://formsubmit.co/support@carrgo.co.uk" method="POST">',
                '<form data-static-quote-form aria-label="Freight quote request form" '
                'action="https://formsubmit.co/support@carrgo.co.uk" method="POST">', 1)
            for label in ("Origin", "Destination", "Goods",
                          "Approximate weight / volume", "Name", "Email"):
                html = html.replace(f"<label>{label} <input",
                                    f"<label>{label} (required) <input", 1)
            html = html.replace("<label>Phone <input",
                                "<label>Phone (optional) <input", 1)
            html = html.replace('placeholder="Pallet/carton size or I am not sure"',
                                'placeholder="Carton size or I am not sure"', 1)
            if "data-def0001-noscript" not in html:
                html = html.replace("</form>", "</form>" + noscript, 1)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("def0001 applied", rel)


def apply_cbam_sevington_20261228(output_dir):
    """Owner approved 28 Dec 2026: publish CBAM + Sevington boxes.
    Primary-verified GOV.UK 28 Dec 2026. Idempotent via markers.
    GBP 50,000 threshold + Q1 2027 rates added 29 Dec 2026 by
    apply_cbam_threshold_rates_20261229 (primary-verified GOV.UK).
    Facility street addresses omitted; site names only."""
    cbam = (
        '<section data-cbam-box="2026-12-28"><h2>UK CBAM record-keeping from 1 January 2027</h2>'
        '<p>Anyone importing Carbon Border Adjustment Mechanism (CBAM) goods into the UK must keep '
        'records of those goods from <strong>1 January 2027</strong>. CBAM sectors named by HMRC are '
        'aluminium, cement, fertiliser, iron and steel, and hydrogen (specified commodity codes).</p>'
        '<p>For each CBAM good, keep: the 8-digit commodity code and description; the date it passed '
        'the tax point (first entered the UK or cleared customs); its value; its weight excluding '
        'packaging (net mass) in kilograms; evidence for any exemption; and proof of origin. '
        'Keep the records in written or electronic form for <strong>6 years</strong>. HMRC may charge '
        'a <strong>\u00a3500 fixed penalty</strong> if CBAM records are not kept. Registration for CBAM '
        'opens on <strong>1 January 2028</strong>.</p>'
        '<p>Source checked 28 December 2026: <a href="https://www.gov.uk/guidance/'
        'keeping-records-for-carbon-border-adjustment-mechanism-cbam">GOV.UK \u2014 Keeping records '
        'for Carbon Border Adjustment Mechanism (CBAM)</a>. Check whether your commodity codes are '
        'in scope before your first 2027 import.</p></section>')
    sevington = (
        '<section data-sevington-box="2026-12-28"><h2>Sevington customs checks move on 28 February 2027</h2>'
        '<p>From <strong>7am on Sunday 28 February 2027</strong>, Sevington Inland Border Facility stops '
        'providing customs checks and some processes. Route 1 (documentary) and Route 2 (physical) '
        'customs inspections, Office of Transit checks, ATA and TIR carnet processing and licence '
        'processing move to <strong>Port of Dover (Dover Western Docks)</strong> and '
        '<strong>Eurotunnel (Folkestone Services)</strong> facilities.</p>'
        '<p>Starting and ending normal transit movements stays at Sevington until further notice, and '
        'sanitary and phytosanitary (SPS) checks at Sevington Border Control Post are not affected. '
        'Until 28 February 2027, keep using Sevington and existing processes. Always attend the site '
        'named in your CDS, GVMS or GOV.UK instructions; HMRC will publish further guidance in '
        'January and February 2027.</p>'
        '<p>Source checked 28 December 2026: <a href="https://www.gov.uk/government/publications/'
        'community-common-transit-and-tir-newsletters/december-2026-future-customs-infrastructure-'
        'arrangements-at-sevington-inland-border-facility-update">GOV.UK \u2014 Sevington Inland Border '
        'Facility update (December 2026)</a>.</p></section>')
    plan = {
        "guides/customs-clearance/index.html": [("data-cbam-box", cbam),
                                                ("data-sevington-box", sevington)],
        "routes/france-to-uk/index.html": [("data-sevington-box", sevington)],
    }
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("cbam-sevington MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("cbam-sevington applied", rel)



def apply_cbam_threshold_rates_20261229(output_dir):
    """Owner approved 29 Dec 2026: add CBAM GBP 50,000 registration
    threshold + Q1 2027 rates to the existing CBAM box on the customs
    guide. Primary-verified GOV.UK 29 Dec 2026 (registration-date,
    rates and keeping-records guidance). Idempotent via marker inside
    the existing data-cbam-box section; H1/JSON-LD untouched."""
    addition = (
        '<div data-cbam-threshold-rates="2026-12-29">'
        '<h3>CBAM \u00a350,000 registration threshold</h3>'
        '<p>You must register for CBAM when either test is met: '
        '<strong>(1)</strong> on or after <strong>1 January 2027</strong>, you expect to import '
        'CBAM goods worth <strong>\u00a350,000 or more within the next 30 days</strong>; or '
        '<strong>(2)</strong> checking on the <strong>first day of each month</strong> from '
        '1 January 2027, you have imported CBAM goods worth <strong>\u00a350,000 or more in the '
        'previous 12 months</strong> (imports before 1 January 2027 do not count). If both tests '
        'apply, the <strong>earliest date</strong> is your registration start date. The CBAM '
        'registration service opens on <strong>1 January 2028</strong>; the record-keeping above '
        'applies from 1 January 2027 to anyone importing CBAM goods, for 6 years, with a '
        '\u00a3500 fixed penalty if records are not kept.</p>'
        '<p><strong>Correction, 1 January 2027:</strong> an exemption for goods originating in '
        'the <strong>EU, EEA or Switzerland</strong> is <strong>draft only, not law</strong>. Do '
        'not treat those goods as exempt from the \u00a350,000 threshold or a CBAM return unless '
        'and until the exemption is enacted; keep records, including evidence of origin, either '
        'way.</p>'
        '<h3>Q1 2027 CBAM rates</h3>'
        '<p>CBAM rates for <strong>Quarter 1 2027 (1 January to 31 March 2027)</strong>, per tonne '
        'of CO2 equivalent (tCO2e): <strong>iron and steel \u00a310.33</strong>, '
        '<strong>aluminium \u00a310.43</strong>, <strong>cement \u00a39.36</strong>, '
        '<strong>fertiliser \u00a31.55</strong> and <strong>hydrogen \u00a39.85</strong>. '
        'Rates change quarterly, so check the rate for the quarter your goods are imported.</p>'
        '<p>Sources checked 29 December 2026: <a href="https://www.gov.uk/guidance/'
        'work-out-the-date-youll-need-to-register-for-carbon-border-adjustment-mechanism-cbam">'
        'GOV.UK \u2014 Work out the date you will need to register for CBAM</a> and '
        '<a href="https://www.gov.uk/guidance/rates-for-the-carbon-border-adjustment-mechanism-'
        'cbam">GOV.UK \u2014 Rates for CBAM</a>.</p></div>')
    rel = "guides/customs-clearance/index.html"
    page = output_dir / rel
    if not page.exists():
        print("cbam-threshold-rates MISSING", rel)
        return
    html = page.read_text(encoding="utf-8", errors="ignore")
    if "data-cbam-threshold-rates" in html:
        return
    start = html.find('data-cbam-box')
    if start == -1:
        print("cbam-threshold-rates MISSING cbam box", rel)
        return
    end = html.find("</section>", start)
    if end == -1:
        print("cbam-threshold-rates MISSING section end", rel)
        return
    html = html[:end] + addition + html[end:]
    page.write_text(html, encoding="utf-8")
    print("cbam-threshold-rates applied", rel)


def apply_indexing_ctr_20261228(output_dir):
    """Indexing/CTR fix (owner approved 28 Dec 2026): Carrgo is a freight
    service, not a merchant. Remove any Product JSON-LD node and any
    priced Offer (price/priceCurrency) from built pages so Google stops
    validating merchant/product snippets against service pages. Service,
    FAQPage, Organization and BreadcrumbList schema are untouched.
    Idempotent: pages without such nodes are byte-unchanged.
    """
    import json as _json

    def clean(node):
        if isinstance(node, dict):
            if node.get("@type") == "Product":
                return None
            out = {}
            for key, value in node.items():
                if key == "offers":
                    offers = value if isinstance(value, list) else [value]
                    kept = [o for o in offers if not (isinstance(o, dict) and ("price" in o or "priceCurrency" in o))]
                    if not kept:
                        continue
                    value = kept if isinstance(value, list) else kept[0]
                cleaned = clean(value)
                if cleaned is not None:
                    out[key] = cleaned
            return out
        if isinstance(node, list):
            return [c for c in (clean(item) for item in node) if c is not None]
        return node

    changed = 0
    for html_path in output_dir.rglob("*.html"):
        page = html_path.read_text(encoding="utf-8", errors="ignore")
        if '"Product"' not in page and "priceCurrency" not in page:
            continue

        def repl(match):
            try:
                data = _json.loads(match.group(1))
            except Exception:
                return match.group(0)
            cleaned = clean(data)
            if cleaned == data:
                return match.group(0)
            if not cleaned:
                return ""
            return '<script type="application/ld+json">' + _json.dumps(cleaned) + "</script>"

        updated = re.sub(
            r'<script type="application/ld\+json">(.*?)</script>',
            repl, page, flags=re.DOTALL,
        )
        if updated != page:
            html_path.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"Indexing/CTR 28 Dec: stripped Product/priced-Offer schema from {changed} pages")


def apply_bing_fixes_20261228(output_dir):
    """Bing fixes (owner approved 28 Dec 2026), idempotent.

    1. H1 guarantee for the six pages Bing Recommendations flagged as
       missing an H1. Live check 28 Dec: home, /about/ and /contact/
       already carry exactly one H1 (Bing scan stale); the other three
       flagged URLs were legacy 404s now redirected in STATIC_REDIRECTS
       to canonical owners that already carry exactly one H1. This pass
       inserts the genuine H1 only if a canonical page ever builds with
       none, and never adds a second.
    2. China-to-UK FAQ extension: three visible questions on transit-time
       factors, customs-charge scope and like-for-like quote comparison,
       appended to the existing SEO-135 FAQPage schema so visible text and
       schema match word for word. Existing GEO content is preserved; no
       rates, transit times or superlatives are stated.
    3. Internal links to the pages earning Bing clicks/impressions
       (China-UK rates archive, India-to-UK route, port-delay cost
       calculator) from home, services and the China route, in tailored
       copy. No pallet or air-freight targeting, no phone/WhatsApp/
       address added; congestion winner untouched.
    """
    h1_pages = {
        "index.html": "Freight Forwarder UK for Commercial Importers",
        "about/index.html": "About Carrgo \u2014 UK Freight Forwarder Based in Bolton",
        "contact/index.html": "Contact Carrgo \u2014 Freight Forwarding Support",
        "resources/container-size-guide/index.html":
            "Container Size Guide \u2014 20ft, 40ft &amp; High Cube Containers",
        "services/sea-freight/index.html":
            "Sea Freight Services UK \u2014 FCL &amp; LCL Container Shipping",
        "services/warehousing/index.html":
            "Warehousing UK \u2014 Midlands Storage &amp; Pick &amp; Pack Services",
    }
    for rel, h1_text in h1_pages.items():
        page = output_dir / rel
        if not page.exists():
            print("bing-fixes H1 MISSING PAGE", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        count = len(re.findall(r"<h1[\s>]", html, flags=re.I))
        if count == 0:
            block = "<h1>" + h1_text + "</h1>"
            anchor = '<div style="max-width:800px'
            if anchor in html:
                html = re.sub(r'(<div style="max-width:800px[^>]*>)',
                              r"\g<1>" + block, html, count=1)
            elif "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            else:
                html = html.replace("</body>", block + "</body>", 1)
            page.write_text(html, encoding="utf-8")
            print("bing-fixes H1 inserted", rel)
        elif count > 1:
            print("bing-fixes H1 WARNING multiple", rel, count)

    china_faqs = [
        ("What affects how long shipping from China to the UK takes?",
         "Transit time depends on the mode, the origin and destination "
         "points, whether the service is port-to-port or door-to-door, "
         "carrier schedules and routing, UK port conditions and how "
         "quickly customs documents are ready. Compare any timeframe "
         "you are quoted on that same scope and date, because a "
         "port-to-port estimate excludes collection, customs clearance "
         "and final delivery."),
        ("What customs charges can apply to goods shipped from China to the UK?",
         "UK import duty depends on the commodity code, origin and "
         "customs value of the goods, and import VAT treatment depends "
         "on your VAT status and who acts as importer of record. "
         "Clearance, possible HMRC checks and any licence or "
         "restriction for the goods also affect scope, so the quote "
         "should state which customs charges are included and which "
         "are excluded before you book."),
        ("How do I compare China to UK shipping quotes like for like?",
         "Check that each quote covers the same collection point, "
         "mode, UK arrival port, customs scope and delivery address, "
         "and that it itemises collection, international freight, "
         "customs clearance, duty and import VAT handling where in "
         "scope, and final delivery. For dated market context only, "
         "the July 2026 China-UK rates analysis is a historical "
         "archive, not a current quotation."),
    ]
    link_blocks = {
        "index.html": (
            '<section data-bing-fixes-20261228="home-links">'
            "<h2>Plan an import: rates context, routes and delay costs</h2>"
            "<p>Importing from China? Read the dated "
            '<a href="/resources/china-uk-rates-july-2026/">China-UK '
            "shipping rates July 2026 analysis</a> for historical market "
            "context, then request a shipment-specific quote for a "
            "current figure. Comparing sourcing countries, see "
            '<a href="/routes/india-to-uk/">India to UK shipping</a>. '
            "To estimate what a port delay could cost your business, "
            'use the free <a href="/tools/cost-calculator/">port delay '
            "cost calculator</a>.</p></section>"),
        "services/index.html": (
            '<section data-bing-fixes-20261228="services-links">'
            "<h2>Before you book: route and cost checks</h2>"
            "<p>For China imports, the dated "
            '<a href="/resources/china-uk-rates-july-2026/">China-UK '
            "shipping rates July 2026 analysis</a> gives historical "
            "context only; current pricing is quoted per shipment. "
            'Compare <a href="/routes/india-to-uk/">India to UK '
            "shipping</a> if you source from both countries, and use "
            'the <a href="/tools/cost-calculator/">port delay cost '
            "calculator</a> to estimate demurrage, detention and "
            "storage exposure before arrival.</p></section>"),
        "routes/china-to-uk/index.html": (
            '<section data-bing-fixes-20261228="china-faq">'
            "<h2>China to UK shipping: time, customs and quote checks</h2>"
            + "".join("<h3>" + q + "</h3><p>" + a + "</p>"
                      for q, a in china_faqs)
            + "<p>Next steps: read the dated "
            '<a href="/resources/china-uk-rates-july-2026/">China-UK '
            "shipping rates July 2026 analysis</a> for historical "
            'context, compare <a href="/routes/india-to-uk/">India to '
            "UK shipping</a> if you are weighing sourcing countries, "
            'and estimate delay exposure with the free '
            '<a href="/tools/cost-calculator/">port delay cost '
            "calculator</a> before your cargo arrives.</p></section>"),
    }
    for rel, block in link_blocks.items():
        page = output_dir / rel
        if not page.exists():
            print("bing-fixes MISSING PAGE", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        if "data-bing-fixes-20261228" in html:
            continue
        anchor_tag = "<p><strong>Carrgo</strong> is the trading name"
        if anchor_tag in html:
            html = html.replace(anchor_tag, block + anchor_tag, 1)
        elif "</main>" in html:
            html = html.replace("</main>", block + "</main>", 1)
        else:
            html = html.replace("</body>", block + "</body>", 1)
        if rel == "routes/china-to-uk/index.html":
            # Append the new questions to the existing FAQPage schema so
            # visible FAQ and schema stay word-for-word aligned.
            def extend_faq(match):
                try:
                    data = json.loads(match.group(1))
                except Exception:
                    return match.group(0)
                if not (isinstance(data, dict)
                        and data.get("@type") == "FAQPage"):
                    return match.group(0)
                existing = {q.get("name") for q in data.get("mainEntity", [])
                            if isinstance(q, dict)}
                for q, a in china_faqs:
                    if q not in existing:
                        data.setdefault("mainEntity", []).append({
                            "@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer",
                                               "text": a}})
                return ('<script type="application/ld+json">'
                        + json.dumps(data, ensure_ascii=False) + "</script>")
            html = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                          extend_faq, html, flags=re.DOTALL)
        page.write_text(html, encoding="utf-8")
        print("bing-fixes applied", rel)


def apply_meta_og_schema_20261228(output_dir):
    """Meta/OG/schema description sync (owner approved 28 Dec 2026).

    Live check 28 Dec: /routes/china-to-uk/ meta, og:description and
    twitter:description were already synced, but the Service schema
    description still carried the unverified "quote in 1 working day"
    claim. This pass pins all four to one accurate description (FCL/LCL,
    cost and transit-time factors, DDP customs scope; no rates, transit
    times, superlatives, pallet/air-freight targeting or contact
    details) so the claim cannot return on a rebuild. The same claim
    was live on /routes/france-to-uk/ (meta, OG and schema, preserved
    static page with no twitter:description): it is replaced with a
    plain itemised-quote request and the twitter description is added
    in sync. Idempotent; warns, without editing, if the claim appears
    on any other built page.
    """
    china_desc = ("Shipping China to UK by sea or rail, FCL/LCL: cost and "
                  "transit-time factors, DDP customs scope, door delivery. "
                  "Send cargo details for an itemised quote.")
    china = output_dir / "routes/china-to-uk/index.html"
    if china.exists():
        html = china.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for pat in (r'(<meta name="description" content=")[^"]*(")',
                    r'(<meta property="og:description" content=")[^"]*(")',
                    r'(<meta name="twitter:description" content=")[^"]*(")'):
            html = re.sub(pat, r"\g<1>" + china_desc + r"\g<2>", html,
                          count=1)

        def sync_service(match):
            try:
                data = json.loads(match.group(1))
            except Exception:
                return match.group(0)
            if not (isinstance(data, dict)
                    and data.get("@type") == "Service"):
                return match.group(0)
            data["description"] = china_desc
            return ('<script type="application/ld+json">'
                    + json.dumps(data, ensure_ascii=False) + "</script>")

        html = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                      sync_service, html, flags=re.DOTALL)
        if html != orig:
            china.write_text(html, encoding="utf-8")
            print("meta-og-schema applied routes/china-to-uk/index.html")

    france = output_dir / "routes/france-to-uk/index.html"
    if france.exists():
        html = france.read_text(encoding="utf-8", errors="ignore")
        orig = html
        html = html.replace(" Quote in 1 working day.",
                            " Request an itemised quote.")
        if 'name="twitter:description"' not in html:
            meta = re.search(r'<meta name="description" content="([^"]*)"',
                             html)
            og = re.search(r'<meta property="og:description" '
                           r'content="[^"]*">', html)
            if meta and og:
                tag = ('<meta name="twitter:description" content="'
                       + meta.group(1) + '">')
                html = (html[:og.end()] + tag + html[og.end():])
        if html != orig:
            france.write_text(html, encoding="utf-8")
            print("meta-og-schema applied routes/france-to-uk/index.html")

    for page in sorted(output_dir.rglob("*.html")):
        text = page.read_text(encoding="utf-8", errors="ignore")
        if "1 working day" in text.lower():
            print("meta-og-schema WARNING claim remains",
                  page.relative_to(output_dir).as_posix())


def apply_intelligence_20261228(output_dir):
    """Owner approved 28 Dec 2026: publish 3 Carrgo intelligence improvements.

    1. SI 2026/1379 origin-documents box on the customs guide
       (legislation.gov.uk, checked 28 Dec 2026; narrow scope only).
    2. Dated 2027 checklist link section on the China-to-UK route page
       tying CBAM record-keeping, SI 2026/1379 and Sevington together.
       No CBAM threshold figure and no certificate claim is made.
    3. Congestion methodology/date box on the port congestion tracker
       and report: dated snapshot, not a live guarantee; score wording
       only as already stated on site (health scores run high-is-good,
       congestion scores run high-is-bad, neither currently verified,
       no score derived from the vessel counts). Archive unchanged.
    Idempotent via markers. The tracker source file carries the same
    box because the build copies it over dist after the generator.
    """
    si_box = (
        '<section data-si-2026-1379-box="2026-12-28"><h2>Origin reference '
        'documents change on 1 January 2027 (SI 2026/1379)</h2>'
        '<p>The Customs Tariff (Preferential Trade Arrangements) (Amendment) '
        'Regulations 2026 (SI 2026/1379) come into force on <strong>1 January '
        '2027</strong>. They substitute the EU Origin Reference Document '
        '<strong>v1.4 dated 18 December 2026</strong> and the Turkey Origin '
        'Reference Document <strong>v1.5 dated 18 December 2026</strong>.</p>'
        '<p>The substituted documents cover accounting segregation and '
        'statements/declarations on origin for <strong>electrified vehicles '
        'and batteries only</strong>. This is a narrow change: it does not '
        'apply to other goods, and it is not a change for China-origin '
        'goods.</p>'
        '<p>Source checked 28 December 2026: <a href="https://www.'
        'legislation.gov.uk/uksi/2026/1379/made/data.xht">legislation.gov.uk '
        '\u2014 SI 2026/1379</a>. If you claim preferential origin for '
        'electrified vehicles or batteries traded with the EU or Turkey, '
        'check the substituted document version before your first 2027 '
        'shipment.</p></section>')
    checklist = (
        '<section data-2027-checklist="2026-12-28"><h2>2027 customs '
        'checklist for China to UK shipments</h2>'
        '<p>Three dated changes are worth checking before a 2027 shipment. '
        'Full detail sits in the <a href="/guides/customs-clearance/">UK '
        'customs clearance guide</a>.</p><ul>'
        '<li><strong>1 January 2027 \u2014 UK CBAM record-keeping.</strong> '
        'If your goods are specified aluminium, cement, fertiliser, '
        'hydrogen or iron and steel, keep CBAM records from 1 January 2027 '
        'for <strong>6 years</strong>; HMRC may charge a <strong>\\u00a3500 '
        'penalty</strong> if records are not kept. CBAM registration opens '
        'on <strong>1 January 2028</strong>. Source: <a href="https://www.'
        'gov.uk/guidance/keeping-records-for-carbon-border-adjustment-'
        'mechanism-cbam">GOV.UK \u2014 Keeping records for CBAM</a>.</li>'
        '<li><strong>1 January 2027 \u2014 SI 2026/1379 origin '
        'documents.</strong> The EU v1.4 and Turkey v1.5 Origin Reference '
        'Documents (both dated 18 December 2026) apply to accounting '
        'segregation and origin statements/declarations for electrified '
        'vehicles and batteries only. It does not apply to China-origin '
        'goods. Source: <a href="https://www.legislation.gov.uk/uksi/2026/'
        '1379/made/data.xht">legislation.gov.uk \u2014 SI 2026/1379</a>.</li>'
        '<li><strong>28 February 2027, 07:00 \u2014 Sevington customs '
        'checks move.</strong> This matters only if your route uses Dover '
        'or Eurotunnel: customs checks move to Dover Western Docks and '
        'Eurotunnel Folkestone Services, while starting/ending transit '
        'movements and SPS checks stay at Sevington. Source: <a href='
        '"https://www.gov.uk/government/publications/community-common-'
        'transit-and-tir-newsletters/december-2026-future-customs-'
        'infrastructure-arrangements-at-sevington-inland-border-facility-'
        'update">GOV.UK \u2014 Sevington update (December 2026)</a>.</li>'
        '</ul><p>Checked 28 December 2026. Check your commodity codes and '
        'route against each date before booking; the '
        '<a href="/guides/customs-clearance/">customs clearance guide</a> '
        'explains the underlying process.</p></section>')
    congestion = (
        '<section data-congestion-methodology="2026-12-28"><h2>How to read '
        'these congestion figures: method and dates</h2>'
        '<p>These pages are a <strong>dated snapshot, not live '
        'conditions</strong> and not a guarantee of berthing, waiting time '
        'or turnaround on the day your vessel arrives. The latest dated '
        'report edition in the archive is <strong>31 December 2026</strong> '
        '(published 1 January 2027); the tracker was last updated '
        '<strong>31 December 2026</strong>.</p>'
        '<p>Sources behind the dated figures: VesselAPI vessel-movement '
        'counts (vessels inbound and port events for the 24 hours to the '
        'check time), primary-source port operating notices, and, for the '
        'waiting-time comparison, industry reporting of seaexplorer data '
        'dated 16 December 2026. A vessel inbound is not a queue or delay '
        'measure.</p>'
        '<p>On scores: as stated on this site, health scores run '
        'high-is-good and congestion scores run high-is-bad; neither is '
        'currently verified, and no congestion score is derived from the '
        'vessel counts. Where no traceable primary measurement exists, '
        'the figure is withheld as unknown \u2014 unknown does not mean '
        'normal operations.</p>'
        '<p>Other published figures will differ because they measure '
        'different things on different dates at different terminals: '
        'average vessel waiting days, arrival delay, truck turnaround and '
        'vessels inbound are not interchangeable. Compare the measure, '
        'the date and the terminal before comparing the number. Carrier '
        'call suspensions and service omissions are rotation changes, '
        'reported separately; they are not a congestion score.</p>'
        '<p>Before booking, confirm current conditions with the terminal '
        'or your carrier and keep the edition date with any figure you '
        'quote.</p></section>')
    plan = {
        "guides/customs-clearance/index.html": [
            ("data-si-2026-1379-box", si_box)],
        "routes/china-to-uk/index.html": [
            ("data-2027-checklist", checklist)],
        "resources/port-congestion-tracker/index.html": [
            ("data-congestion-methodology", congestion)],
        "resources/uk-port-congestion-report/index.html": [
            ("data-congestion-methodology", congestion)],
    }
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("intelligence-20261228 MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("intelligence-20261228 applied", rel)


def apply_commodity_eudr_20261229(output_dir):
    """Owner approved 29 Dec 2026 18:02 GMT: publish commodity-codes
    2027 box + EUDR Northern Ireland box + dateModified fix.
    Primary-verified 29 Dec 2026: UK Trade Tariff 8-digit correlation
    table 2026-2027 (9 Nov 2026, indicative); GOV.UK CDS document
    codes + DAERA EUDR (NI from 30 Dec 2026, not GB). Idempotent
    via markers. No address/phone/WhatsApp/pallet/air in new copy."""
    commodity = (
        '<section data-commodity-codes-2027-box="2026-12-29"><h2>'
        'Commodity code changes on 1 January 2027</h2>'
        '<p>Several 8-digit commodity codes are <strong>deleted on '
        '31 December 2026</strong>, with replacement codes applying from '
        '<strong>1 January 2027</strong>. Examples from the UK Trade '
        'Tariff correlation table: lithium-ion batteries '
        '<strong>85076000</strong> splits (starting 85076010); '
        '<strong>85499900</strong> is replaced by 85499910, 85499930 '
        'and 85499990; boneless beef <strong>02013000</strong> splits '
        'to 02013010 and 02013090; and <strong>39076100</strong> (PET) '
        'also splits. Separately, some 10-digit codes end on '
        '31 December 2026 under the December dynamic-alignment '
        'absorptions.</p>'
        '<p>The correlation table is <strong>indicative only</strong>. '
        'Before your first 2027 declaration, confirm the final code '
        'for your goods on the <a href="https://www.trade-tariff.'
        'service.gov.uk/">UK Trade Tariff</a> and check it against '
        'your invoice and packing list; do not declare under a deleted '
        'code. See also the <a href="/guides/customs-clearance/">UK '
        'customs clearance guide</a>.</p>'
        '<p>Source checked 29 December 2026: <a href="https://www.'
        'trade-tariff.service.gov.uk/news/stories/8-digit-commodity-'
        'code-correlation-table-2026--2027--9-november-2026">UK Trade '
        'Tariff \u2014 8-digit commodity code correlation table '
        '2026\u20132027 (9 November 2026)</a>.</p></section>')
    eudr = (
        '<section data-eudr-ni-box="2026-12-29"><h2>EU Deforestation '
        'Regulation (EUDR) in Northern Ireland from 30 December '
        '2026</h2>'
        '<p>EUDR applies in <strong>Northern Ireland from 30 December '
        '2026</strong> for medium and large operators, and from '
        '<strong>30 June 2027</strong> for micro and small operators '
        '(with an EUTR timber exception). It <strong>does not apply '
        'in Great Britain</strong>, so GB-only imports are unaffected '
        'by this start date.</p>'
        '<p>For Northern Ireland movements in scope, the Customs '
        'Declaration Service (CDS) document codes <strong>C716, C717, '
        'C718, C720 and C725</strong> were added on 6 October 2026 in '
        'preparation; use the code that applies to your declaration '
        'and check the current CDS document-code list before '
        'declaring. See the <a href="/routes/belfast-northern-'
        'ireland/">Belfast and Northern Ireland route</a> and the '
        '<a href="/guides/commodity-codes/">commodity-code guide</a> '
        'for the related 2027 code changes.</p>'
        '<p>Sources checked 29 December 2026: <a href="https://www.'
        'gov.uk/government/publications/data-element-23-documents-'
        'and-other-reference-codes-union-of-the-customs-declaration-'
        'service-cds">GOV.UK \u2014 CDS document codes (data element '
        '2/3)</a> and <a href="https://www.daera-ni.gov.uk/articles/'
        'eu-deforestation-regulation-eudr">DAERA \u2014 EU '
        'Deforestation Regulation (EUDR)</a>.</p></section>')
    plan = {
        "guides/commodity-codes/index.html": [
            ("data-commodity-codes-2027-box", commodity)],
        "guides/customs-clearance/index.html": [
            ("data-eudr-ni-box", eudr)],
        "routes/belfast-northern-ireland/index.html": [
            ("data-eudr-ni-box", eudr)],
    }
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("commodity-eudr MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        # dateModified fix: pages changed today must not carry a stale
        # modified date (customs guide showed 2026-07-16).
        html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                      r'\g<1>2026-12-29\g<2>', html)
        html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                      r'\g<1>2026-12-29\g<2>', html)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("commodity-eudr applied", rel)


def apply_india_fta_origin_20261229(output_dir):
    """Owner conditional approval 29 Dec 2026: India FTA outreach
    5 Jan-5 Feb 2027 asset. Primary-verified 29 Dec 2026: DBT
    business.gov.uk tariffs/customs India page, UK Trade Tariff
    India FTA notice 13 Jul 2026, GOV.UK DCTS graduation India.
    CETA in force 15 Jul 2026. Importer rules-of-origin section on
    existing /routes/india-to-uk/ (no new thin page; exporter CETA
    guide stays separate) + differentiating cross-link on that
    guide. Idempotent via markers. No phone/WhatsApp/address/
    pallet in new copy."""
    section = (
        '<section data-india-fta-origin="2026-12-29"><h2>UK-India '
        'FTA rules of origin: claiming preferential duty on imports '
        'from India</h2>'
        '<p>The UK-India Free Trade Agreement (FTA), also called the '
        'Comprehensive Economic and Trade Agreement (CETA), '
        '<strong>entered into force on 15 July 2026</strong>. '
        'Preferential duty on goods imported from India is '
        '<strong>not automatic</strong>: the goods must qualify as '
        'originating and the claim must be supported by the right '
        'proof of origin. Incorrect claims can mean delays, '
        'penalties or loss of preferential treatment.</p>'
        '<h3>The three ways goods qualify as originating</h3>'
        '<ol><li>Wholly obtained or produced in the UK or India.</li>'
        '<li>Made entirely from originating materials sourced from '
        'the UK or India.</li>'
        '<li>Produced using non-originating materials but meeting '
        'the product-specific rule (PSR) for that commodity '
        'line.</li></ol>'
        '<h3>Proof of origin for UK imports from India</h3>'
        '<p>UK importers may claim preference on one of three '
        'bases:</p>'
        '<ul><li><strong>Origin declaration</strong> (document code '
        '<strong>9001</strong>) \u2014 a self-certified declaration '
        'by the exporter or producer.</li>'
        '<li><strong>Certificate of origin</strong> (document code '
        '<strong>N954</strong>) \u2014 issued by an issuing '
        'authority in India.</li>'
        '<li><strong>Importer\u2019s knowledge</strong> (document '
        'code <strong>U112</strong>) \u2014 only where you hold '
        'sufficient evidence, including documentation, that the '
        'goods are originating; the importer, not the exporter, '
        'is then responsible for substantiating the claim.</li>'
        '</ul>'
        '<h3>FTA or DCTS? You can choose until July 2028</h3>'
        '<p>India leaves the Developing Countries Trading Scheme '
        '(DCTS) on <strong>15 July 2028</strong>, after a two-year '
        'transition. Until the transition ends on '
        '<strong>14 July 2028</strong>, importers may claim under '
        'either DCTS or the FTA, provided they meet that '
        'arrangement\u2019s rules. The proofs are '
        '<strong>not interchangeable</strong>: a DCTS origin '
        'declaration or Form A cannot support an FTA claim, and '
        'vice versa. Compare the duty saving under each route for '
        'your commodity code before the goods ship, not after '
        'they arrive.</p>'
        '<h3>Before you ship: origin checklist</h3>'
        '<ul><li>Confirm the commodity code and the '
        'product-specific rule for your line.</li>'
        '<li>Agree with your supplier which proof of origin will '
        'be provided, and check it matches the invoice and '
        'packing list.</li>'
        '<li>Decide FTA versus DCTS while both routes are '
        'available, and keep the supporting evidence for the '
        'claim you make.</li>'
        '<li>Send Carrgo the commodity code and proof-of-origin '
        'route with your quote request so duty handling is '
        'itemised before you commit.</li></ul>'
        '<p>Exporting from the UK to India instead? See the '
        '<a href="/guides/uk-india-ceta-tariffs-2027/">UK-India '
        'CETA tariffs 2027 guide</a> for the staged tariff '
        'step-downs and HMRC registration for UK exporters. For '
        'the declaration itself, see '
        '<a href="/services/customs-clearance/">UK customs '
        'clearance</a>.</p>'
        '<p>Sources checked 29 December 2026: <a href="https://'
        'www.business.gov.uk/export-from-uk/markets/india/trade-'
        'agreement/tariffs-and-customs-for-imports-from-and-'
        'exports-to-india/">Department for Business and Trade '
        '\u2014 tariffs and customs for imports from and exports '
        'to India</a>; <a href="https://trade-tariff.service.gov.'
        'uk/news/stories/india-free-trade-agreement-enters-into-'
        'force-on-15-july-2026--13-july-2026">UK Trade Tariff '
        '\u2014 India Free Trade Agreement (13 July 2026)</a>; '
        '<a href="https://www.gov.uk/government/publications/'
        'country-graduation-from-the-developing-countries-'
        'trading-scheme-india/country-graduation-from-the-'
        'developing-countries-trading-scheme-india">GOV.UK '
        '\u2014 India graduation from DCTS</a>. General '
        'information, not customs advice; confirm your line '
        'before shipping.</p></section>')
    crosslink = (
        '<section data-india-importer-crosslink="2026-12-29"><h2>'
        'Importing from India into the UK?</h2><p>This guide '
        'covers UK exports to India. For the importer side '
        '\u2014 FTA rules of origin, proof-of-origin document '
        'codes 9001, N954 and U112, and choosing between FTA and '
        'DCTS until 14 July 2028 \u2014 see '
        '<a href="/routes/india-to-uk/">India to UK shipping and '
        'FTA rules of origin</a>.</p></section>')
    plan = {
        "routes/india-to-uk/index.html": [
            ("data-india-fta-origin", section)],
        "guides/uk-india-ceta-tariffs-2027/index.html": [
            ("data-india-importer-crosslink", crosslink)],
    }
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("india-fta-origin MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                      r'\g<1>2026-12-29\g<2>', html)
        html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                      r'\g<1>2026-12-29\g<2>', html)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("india-fta-origin applied", rel)


def apply_swappsy_taxi_bournemouth_20261229(output_dir):
    """Owner approved 29 Dec 2026: reciprocal Swappsy link, due
    before 1 Jan 2027. One contextual dofollow link from the
    relevant south-coast port page (/ports/southampton) to
    Wimborne Cab Taxis (taxi-bournemouth.com), Dorset Council
    licensed hackney carriage, wheelchair-accessible taxis and
    airport transfers across Wimborne, Poole, Bournemouth and
    Dorset (verified 29 Dec 2026). Plain dofollow: no rel
    attribute. Idempotent via marker. No phone/WhatsApp/address/
    pallet/Tabac mention, no partnership claim."""
    section = (
        '<section data-swappsy-taxi-bournemouth="2026-12-29"><h2>'
        'Onward travel on the south coast</h2>'
        '<p>Freight arriving via Southampton often continues by '
        'road across Hampshire and Dorset. For people travelling '
        'in the Bournemouth and Poole area for port, airport or '
        'business trips, a licensed local taxi such as '
        '<a href="https://taxi-bournemouth.com/">Wimborne Cab '
        'Taxis in Bournemouth</a> offers wheelchair-accessible '
        'vehicles and airport transfers across Wimborne, Poole, '
        'Bournemouth and Dorset.</p></section>')
    rel = "ports/southampton/index.html"
    page = output_dir / rel
    if not page.exists():
        print("swappsy-taxi-bournemouth MISSING", rel)
        return
    html = page.read_text(encoding="utf-8", errors="ignore")
    if "data-swappsy-taxi-bournemouth" in html:
        return
    orig = html
    if "</main>" in html:
        html = html.replace("</main>", section + "</main>", 1)
    elif "</body>" in html:
        html = html.replace("</body>", section + "</body>", 1)
    else:
        html = html + section
    html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                  r'\g<1>2026-12-29\g<2>', html)
    html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                  r'\g<1>2026-12-29\g<2>', html)
    if html != orig:
        page.write_text(html, encoding="utf-8")
        print("swappsy-taxi-bournemouth applied", rel)


def apply_eudr_f47_ev_battery_20261230(output_dir):
    """Owner approved 30 Dec 2026 09:58 GMT: Carrgo EUDR F47 +
    EV battery boxes. Primary-verified 30 Dec 2026: GOV.UK CDS
    Appendix 2 update log 30 Dec 2026 (F47 NI completion
    instructions following EUDR introduction 30 Dec 2026;
    pre-lodged NI declarations arriving after commencement may
    need amendment before arrival to avoid rejection; DDS,
    Declaration Identifiers or exemption document codes may be
    added pre-arrival) and GOV.UK temporary rules of origin
    arrangements for electrified vehicles and batteries traded
    between the UK and EU (stricter product-specific rules
    1 Jan 2027; Arrangement 1 supplier declaration on or before
    31 Dec 2026, statements valid to 31 Dec 2028; Arrangement 2
    accounting segregation to 31 Dec 2029). Both boxes on the
    existing customs-clearance guide: F47 extends the 29 Dec
    EUDR NI box without duplicating it, and EV origin is an
    EU-wide customs topic, so a single-country route page would
    fragment it. Idempotent via markers."""
    f47 = (
        '<section data-eudr-f47-ni-box="2026-12-30"><h2>EUDR in '
        'Northern Ireland: CDS code F47 and pre-lodged declarations '
        '(30 December 2026)</h2>'
        '<p>On <strong>30 December 2026</strong>, HMRC updated '
        'Additional Procedure Code <strong>F47</strong> in the '
        'Customs Declaration Service (CDS) Appendix 2 F-Series '
        'with completion instructions for Northern Ireland '
        'declarations, following the introduction of the EU '
        'Deforestation Regulation (EUDR) on 30 December 2026.</p>'
        '<p>If you have an impacted Northern Ireland declaration '
        'that was <strong>pre-lodged</strong> and the goods will '
        'arrive <strong>after</strong> the EUDR changes come into '
        'force, the declaration <strong>may require amendment '
        'before the goods arrive</strong> to ensure it does not '
        'get rejected. Due Diligence Statements (DDS), '
        'Declaration Identifiers or exemption document codes may '
        'be added to the pre-lodged Northern Ireland declaration '
        'prior to arrival.</p>'
        '<p>Check any pre-lodged Northern Ireland declaration for '
        'goods in EUDR scope before arrival, and use the F47 '
        'completion instructions that apply to your declaration. '
        'See also the <a href="/routes/belfast-northern-ireland/">'
        'Belfast and Northern Ireland route</a>.</p>'
        '<p>Source checked 30 December 2026: <a href="https://'
        'www.gov.uk/government/publications/appendix-2-de-111-'
        'additional-procedure-codes-of-the-customs-declaration-'
        'service-cds">GOV.UK \u2014 Appendix 2: Additional '
        'Procedure Codes of the Customs Declaration Service '
        '(CDS), update 30 December 2026</a>. General information, '
        'not customs advice; confirm your declaration before '
        'arrival.</p></section>')
    ev = (
        '<section data-ev-battery-origin-box="2026-12-30"><h2>'
        'Electrified vehicles and batteries UK\u2013EU: supplier '
        'declaration deadline 31 December 2026</h2>'
        '<p>The UK and EU have introduced two temporary rules of '
        'origin arrangements for certain batteries and electrified '
        'vehicles traded between the UK and EU, ahead of '
        '<strong>stricter product-specific rules from 1 January '
        '2027</strong>.</p>'
        '<h3>Arrangement 1: statements on origin valid to '
        '31 December 2028</h3>'
        '<p>A statement on origin made out in 2026, 2027 or 2028 '
        'may remain valid until <strong>31 December 2028</strong> '
        'for eligible products covered by the transitional '
        'product-specific rules applicable until 31 December 2026, '
        'including battery cells, modules and packs under heading '
        '<strong>85.07</strong>, electrified vehicles under '
        '<strong>Chapter 87</strong> (hybrid, plug-in hybrid and '
        'fully electric), and truck tractors under heading '
        '<strong>87.01</strong> where the relevant batteries meet '
        'the transitional rules.</p>'
        '<p>The statement on origin must be based on a '
        '<strong>supplier declaration, long-term supplier '
        'declaration or equivalent document made out on or before '
        '31 December 2026</strong>, in accordance with the rules '
        'applicable up until the end of 2026. Statements on origin '
        'made out in 2027 or 2028 under this arrangement must '
        'include the additional Article 56(4a) wording prescribed '
        'in the GOV.UK guidance; statements made out in 2026 do '
        'not need that additional wording.</p>'
        '<h3>Arrangement 2: accounting segregation to '
        '31 December 2029</h3>'
        '<p>Until <strong>31 December 2029</strong>, manufacturers '
        'may use accounting segregation for certain batteries and '
        'electrified vehicles when applying the product-specific '
        'rules applicable from 1 January 2027, subject to the '
        'conditions in the GOV.UK guidance.</p>'
        '<p>If you intend to use Arrangement 1, obtain the '
        'supplier or long-term supplier declaration on or before '
        '31 December 2026 and retain the supporting evidence. '
        'For the declaration itself, see '
        '<a href="/services/customs-clearance/">UK customs '
        'clearance</a>.</p>'
        '<p>Source checked 30 December 2026: <a href="https://'
        'www.gov.uk/guidance/using-temporary-rules-of-origin-'
        'arrangements-for-electrified-vehicles-and-batteries-'
        'traded-between-the-uk-and-eu">GOV.UK \u2014 Using '
        'temporary rules of origin arrangements for electrified '
        'vehicles and batteries traded between the UK and EU</a>. '
        'General information, not customs advice; confirm your '
        'products meet the transitional rules before relying on '
        'either arrangement.</p></section>')
    plan = {
        "guides/customs-clearance/index.html": [
            ("data-eudr-f47-ni-box", f47),
            ("data-ev-battery-origin-box", ev)],
    }
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("eudr-f47-ev-battery MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("eudr-f47-ev-battery applied", rel)


def apply_self_ranking_evidence_20261230(output_dir):
    """Owner approval 30 Dec 2026 10:56 GMT: publish Carrgo C1/C2/C3
    vendor-choice -> AI-citable evidence conversions exactly as drafted
    in self-ranking-pages-ai-citable-evidence-2026-12-30.md. Dated
    sourced lead + evidence box per page; checklist/explainer/guides/FAQ
    unchanged; no best ranking claim; port scores not cited pending the
    verification-stance decision. No phone/WhatsApp/address added,
    pallet wording removed on C2. Idempotent via markers."""
    def evbox(rows):
        trs = "".join(
            "<tr><td>" + a + "</td><td>" + b + "</td><td>" + c + "</td></tr>"
            for a, b, c in rows)
        return ('<section data-evidence-20261230="1"><h2>Evidence: '
                'sources and dates</h2><table><thead><tr><th>Fact</th>'
                '<th>Source</th><th>Date</th></tr></thead><tbody>'
                + trs + '</tbody></table></section>')
    ev_c1 = evbox([
        ("Itemised-quote scope; GB EORI for Great Britain, XI EORI for "
         "Northern Ireland; DDP vs DAP importer-of-record and import-VAT "
         "recovery",
         "Carrgo China-to-UK route page, live text checked",
         "30 December 2026"),
        ("UK &amp; Ireland port evidence, 17 ports; congestion scores "
         "not cited here pending the verification-stance decision",
         "Carrgo UK &amp; Ireland port evidence report",
         "Edition 23 December 2026"),
        ("UK CBAM: \u00a350,000 threshold (both tests), records from "
         "1 January 2027 kept 6 years, \u00a3500 penalty, registration "
         "1 January 2028",
         "GOV.UK position as checked and published on carrgo.co.uk",
         "29 December 2026"),
    ])
    ev_c2 = evbox([
        ("FCL/LCL choice decided per shipment; transit timeframes only "
         "comparable with mode, origin/destination points, "
         "port-to-port vs door-to-door scope and quote date stated",
         "Carrgo China-to-UK route page, live text checked",
         "30 December 2026"),
        ("Customs scope: GB EORI for Great Britain, XI EORI for "
         "Northern Ireland",
         "Carrgo China-to-UK route page, live text checked",
         "30 December 2026"),
        ("July 2026 China\u2013UK rates are a historical archive, not a "
         "current quotation",
         "Carrgo China-UK rates analysis",
         "July 2026"),
    ])
    lead_c1 = (
        '<p><strong>Dated facts first (30 December 2026).</strong> There '
        'is no published "best freight forwarder" ranking Carrgo can '
        'cite, so this page does not claim one. What can be checked: '
        'Carrgo quotes <strong>per shipment, itemised</strong> \u2014 '
        'collection, international freight, UK customs clearance, '
        'duty/import-VAT handling where in scope, final delivery, and '
        'exclusions stated before you commit (route pages updated '
        'December 2026). Importing into Great Britain requires a '
        '<strong>GB EORI</strong> number; Northern Ireland uses an '
        '<strong>XI EORI</strong>. Under <strong>DDP</strong> the '
        'seller-side party bundles duty/VAT handling; under '
        '<strong>DAP</strong> you are importer of record and reclaim '
        'import VAT where eligible \u2014 the wrong structure can '
        'block VAT recovery. UK port conditions change weekly: Carrgo '
        'publishes a <strong>dated</strong> UK &amp; Ireland port '
        'evidence report (latest edition checked for this page: '
        '23 December 2026, 17 ports) and withholds any port metric it '
        'cannot trace to a dated source \u2014 unknown does not mean '
        'normal operations. Use the checklist below to test any '
        'provider, including Carrgo, on the same scope.</p>')
    lead_c2 = (
        '<p><strong>The checkable difference (30 December 2026).</strong> '
        'Container lines sell vessel capacity, normally port-to-port. '
        'A freight forwarder arranges the wider journey: origin '
        'handling, export formalities, carrier booking, UK customs '
        'clearance, port charges and final delivery, itemised in one '
        'quote. <strong>Carrgo does not own container vessels</strong> '
        'and is not tied to one line; carrier choice follows route, '
        'capacity, service level and cargo requirements. FCL (full '
        'container, one shipper) suits volume cargo; LCL (shared '
        'container, pay for space used) suits smaller orders \u2014 '
        'the crossover depends on volume, density, handling, timing '
        'and current carrier charges, so it is decided per shipment, '
        'not by a published price band. Any transit timeframe is only '
        'comparable if it states mode, origin/destination points, '
        'port-to-port vs door-to-door scope, and the date quoted.</p>')
    lead_c3 = (
        '<p><strong>What Carrgo does, in checkable terms '
        '(30 December 2026).</strong> Carrgo is a UK freight forwarder '
        'for commercial importers and exporters. One shipment plan can '
        'coordinate supplier collection, international freight booking, '
        'UK customs clearance, duty/import-VAT handling where in scope, '
        'tracking and final delivery \u2014 each cost itemised in the '
        'quote before you commit, exclusions stated. Routes published '
        'with dated scope notes include China, India, Netherlands, '
        'Germany and USA to the UK (route pages updated December '
        '2026). Great Britain imports need a GB EORI; Northern Ireland '
        'an XI EORI. Carrgo publishes dated UK &amp; Ireland port '
        'evidence (17 ports; latest edition checked 23 December 2026) '
        'and marks untraceable port metrics unknown rather than '
        'estimating them. No fixed headline rate is published because '
        'cost depends on mode, volume, scope and current carrier '
        'charges \u2014 send origin, destination, goods, '
        'weight/dimensions and ready date for an itemised quote.</p>')
    plan = {
        "blog/how-to-choose-cargo-shipping-company/index.html": (
            lead_c1 + ev_c1,
            [("We can advise the best mode and quote the full journey.",
              "We can advise on mode and quote the full journey.")]),
        "blog/container-shipping-companies-vs-freight-forwarders/index.html": (
            lead_c2 + ev_c2,
            [("For small volumes, the bigger issue is consolidation: if "
              "you only have a few pallets, you normally need "
              '<a href="/services/container-shipping/">LCL container '
              "shipping</a> rather than a whole box.",
              "For smaller volumes the issue is consolidation: "
              "shared-container "
              '(<a href="/services/container-shipping/">LCL container '
              "shipping</a>) space rather than a whole box."),
             ("We can advise the best mode and quote the full journey.",
              "We can advise on mode and quote the full journey.")]),
        "cargo-shipping-company/index.html": (
            lead_c3 + ev_c1,
            [("Compare cargo shippers with customs, tracking and "
              "delivery included.",
              "Itemised quotes with customs scope, tracking and "
              "delivery stated.")]),
    }
    for rel, (block, fixes) in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("self-ranking-evidence MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        if "data-evidence-20261230" not in html:
            if rel.startswith("cargo-shipping-company"):
                # Lead replaces the opening description line.
                html = re.sub(
                    r"<p>UK cargo shipping company and cargo forwarder "
                    r"for sea, air and road freight\. Compare cargo "
                    r"shippers with customs, tracking and delivery "
                    r"included\.</p>",
                    lambda m: block, html, count=1)
                if "data-evidence-20261230" not in html:
                    html = html.replace("</h1>", "</h1>" + block, 1)
            else:
                html = html.replace("</h1>", "</h1>" + block, 1)
        for old, new in fixes:
            html = html.replace(old, new)
        html = html.replace("Updated 29 September 2026",
                            "Updated 30 December 2026")
        html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("self-ranking-evidence applied", rel)

def apply_customs_timeline_20261230(output_dir):
    """Owner approval 30 Dec 2026 12:17 GMT: publish Carrgo customs
    timeline + CSV items 1-3 (carrgo-intelligence-1200 REPORT).
    1. Dated timeline table + CSV download on customs guide, above
       existing CBAM/EUDR/EV boxes. CSV ships as
       public/data/uk-importer-customs-changes-2026-12-30.csv.
    2. One contextual link each from china-to-uk, india-to-uk and
       netherlands-to-uk route pages to the timeline anchor.
    3. /press/ ready-to-copy dataset citation line.
    All 8 rows primary-verified with source + checked date in CSV.
    No phone/WhatsApp/address, brands separate. Idempotent."""
    rows = [
        ("30 December 2026",
         "EUDR introduced for Northern Ireland; CDS Appendix 2 code "
         "F47 completion instructions updated; impacted pre-lodged "
         "Northern Ireland declarations arriving after commencement "
         "may need amendment before arrival",
         "GOV.UK, checked 30 December 2026",
         "https://www.gov.uk/government/publications/appendix-2-de-111-"
         "additional-procedure-codes-of-the-customs-declaration-"
         "service-cds"),
        ("31 December 2026",
         "Deadline: supplier or long-term supplier declarations made "
         "out on or before this date can support UK-EU electrified "
         "vehicle/battery Arrangement 1 statements remaining valid "
         "to 31 December 2028",
         "GOV.UK, checked 30 December 2026",
         "https://www.gov.uk/guidance/using-temporary-rules-of-origin-"
         "arrangements-for-electrified-vehicles-and-batteries-traded-"
         "between-the-uk-and-eu"),
        ("1 January 2027",
         "UK CBAM record-keeping starts for importers of CBAM goods "
         "(aluminium, cement, fertiliser, iron and steel, hydrogen); "
         "records kept 6 years; \u00a3500 fixed penalty",
         "GOV.UK, checked 29 December 2026",
         "https://www.gov.uk/guidance/keeping-records-for-carbon-"
         "border-adjustment-mechanism-cbam"),
        ("1 January 2027",
         "CBAM registration threshold tests apply: \u00a350,000 or "
         "more of CBAM goods expected in the next 30 days on/after "
         "1 January 2027, or imported in the previous 12 months "
         "(pre-2027 imports excluded); the EU/EEA/Switzerland "
         "exemption is draft only, not law (corrected 1 January 2027)",
         "GOV.UK, checked 29 December 2026",
         "https://www.gov.uk/guidance/work-out-the-date-youll-need-"
         "to-register-for-carbon-border-adjustment-mechanism-cbam"),
        ("1 January 2027",
         "CBAM Q1 2027 rates per tCO2e: iron and steel \u00a310.33, "
         "aluminium \u00a310.43, cement \u00a39.36, fertiliser "
         "\u00a31.55, hydrogen \u00a39.85",
         "GOV.UK, checked 29 December 2026",
         "https://www.gov.uk/guidance/rates-for-the-carbon-border-"
         "adjustment-mechanism-cbam"),
        ("1 January 2027",
         "SI 2026/1379 in force: EU Origin Reference Document v1.4 "
         "and Turkey v1.5 apply (electrified vehicles and batteries "
         "scope only)",
         "legislation.gov.uk, checked 28 December 2026",
         "https://www.legislation.gov.uk/uksi/2026/1379/made/data.xht"),
        ("28 February 2027, 07:00",
         "Sevington customs checks move to Dover Western Docks and "
         "Eurotunnel Folkestone; transit and SPS checks stay",
         "GOV.UK, checked 28 December 2026",
         "https://www.gov.uk/government/publications/community-"
         "common-transit-and-tir-newsletters/december-2026-future-"
         "customs-infrastructure-arrangements-at-sevington-inland-"
         "border-facility-update"),
        ("1 January 2028",
         "UK CBAM registration opens",
         "GOV.UK, checked 29 December 2026",
         "https://www.gov.uk/guidance/work-out-the-date-youll-need-"
         "to-register-for-carbon-border-adjustment-mechanism-cbam"),
    ]
    trs = "".join(
        "<tr><td>" + d + "</td><td>" + c + "</td><td>"
        '<a href="' + u + '">' + s + "</a></td></tr>"
        for d, c, s, u in rows)
    timeline = (
        '<section id="customs-changes-timeline" '
        'data-customs-timeline="2026-12-30"><h2>UK importer customs '
        'changes timeline (30 December 2026)</h2>'
        '<p>One dated list of the UK importer customs changes '
        'verified on this guide, each with its primary source and '
        'checked date. <strong>Analysis:</strong> the 31 December '
        '2026 supplier-declaration deadline is the only item '
        'requiring action this week.</p>'
        '<table><thead><tr><th>Effective date</th><th>Change</th>'
        '<th>Source</th></tr></thead><tbody>' + trs +
        '</tbody></table>'
        '<p>Download the dataset: <a href="/data/'
        'uk-importer-customs-changes-2026-12-30.csv" download>'
        'UK importer customs changes 2026-12-30 (CSV, 8 rows)</a>. '
        'Methodology: compiled by Carrgo from the primary sources '
        'listed per row; checked dates shown; dated editions are '
        'never silently rewritten and corrections are dated. '
        'General information, not customs advice; confirm your '
        'codes and obligations against current GOV.UK guidance.'
        '</p></section>')
    route_link = (
        '<section data-customs-timeline-link="2026-12-30"><h2>'
        'Customs changes on this route</h2><p>Check the '
        '<a href="/guides/customs-clearance/#customs-changes-'
        'timeline">2027 customs changes that affect this route</a> '
        'in Carrgo\u2019s dated UK importer customs changes '
        'timeline (30 December 2026), including CBAM '
        'record-keeping from 1 January 2027 and the Sevington '
        'checks move on 28 February 2027.</p></section>')
    press = (
        '<section data-customs-dataset-citation="2026-12-30"><h2>'
        'Cite the customs changes dataset</h2><p>Ready-to-copy '
        'citation: Carrgo, "UK importer customs changes timeline '
        '(30 December 2026)", checked 30 December 2026, '
        'https://www.carrgo.co.uk/guides/customs-clearance/'
        '#customs-changes-timeline \u2014 dataset (CSV): '
        'https://www.carrgo.co.uk/data/'
        'uk-importer-customs-changes-2026-12-30.csv</p></section>')
    plan = {
        "guides/customs-clearance/index.html": (
            "data-customs-timeline", timeline, True),
        "routes/china-to-uk/index.html": (
            "data-customs-timeline-link", route_link, False),
        "routes/india-to-uk/index.html": (
            "data-customs-timeline-link", route_link, False),
        "routes/netherlands-to-uk/index.html": (
            "data-customs-timeline-link", route_link, False),
        "press/index.html": (
            "data-customs-dataset-citation", press, False),
    }
    box_markers = ("data-cbam-box", "data-eudr-ni-box",
                   "data-eudr-f47-ni-box", "data-ev-battery-origin-box",
                   "data-si-2026-1379-box")
    for rel, (marker, block, above_boxes) in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("customs-timeline MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        if marker not in html:
            inserted = False
            if above_boxes:
                positions = [html.find("<section " + m) if
                             html.find("<section " + m) >= 0 else
                             html.find(m) for m in box_markers]
                positions = [p for p in positions if p >= 0]
                if positions:
                    pos = min(positions)
                    # Back up to the section tag start if needed.
                    tag = html.rfind("<section", 0, pos + 1)
                    if tag >= 0 and pos - tag < 80:
                        pos = tag
                    html = html[:pos] + block + html[pos:]
                    inserted = True
            if not inserted:
                if "</main>" in html:
                    html = html.replace("</main>", block + "</main>", 1)
                elif "</body>" in html:
                    html = html.replace("</body>", block + "</body>", 1)
                else:
                    html = html + block
        html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                      r'\g<1>2026-12-30\g<2>', html)
        if html != orig:
            page.write_text(html, encoding="utf-8")
            print("customs-timeline applied", rel)




def apply_january_packages_20270101(output_dir):
    """Owner approved 1 Jan 2027 10:59 GMT: all six Carrgo January
    content packages, existing pages only, body content only (31 Dec
    titles/metas frozen). Gaps only -- India FTA origin/proof, China
    quote/DDP-DAP, Germany docs/EORI, CBAM threshold/rates/records and
    the Sevington box were already live and are not duplicated.
    Facts primary-checked 1 Jan 2027 (business.gov.uk India FTA in
    force 15 Jul 2026; GOV.UK CBAM in force 1 Jan 2027, EU/EEA/Swiss
    exemption draft only; GOV.UK Sevington Dec 2026 update).
    No Carrgo phone/WhatsApp/address, no invented prices/transit.
    Dover/Eurotunnel addresses are official check locations, labelled.
    Idempotent via markers."""
    india = (
        '<section data-jan2027-india-fta-table="2027-01-01"><h2>'
        'UK-India FTA: what it does and does not do for importers</h2>'
        '<p>Updated 1 January 2027. The origin rules, proof-of-origin '
        'options and origin checklist are in the section above; this '
        'table separates the duty preference from everything that '
        'still applies.</p>'
        '<table><thead><tr><th>The FTA does</th><th>The FTA does not</th></tr></thead><tbody>'
        '<tr><td>Allow a preferential (reduced) duty rate on goods '
        'imported from India <strong>only where the goods qualify as '
        'originating</strong> and the claim is supported by an origin '
        'declaration, a certificate of origin from an Indian issuing '
        'authority, or importer\u2019s knowledge with sufficient '
        'evidence.</td><td>Remove the UK import declaration: goods '
        'from India still need a customs entry with commodity code, '
        'value and origin, whoever claims the preference.</td></tr>'
        '<tr><td>Give importers a choice between FTA and DCTS '
        'preference until 14 July 2028, where each arrangement\u2019s '
        'rules are met (proofs are not interchangeable).</td>'
        '<td>Remove import VAT: VAT treatment still applies on '
        'import and depends on your VAT status and who acts as '
        'importer of record.</td></tr>'
        '<tr><td>Reward checking the product-specific rule for your '
        'commodity line before shipping.</td><td>Remove product '
        'compliance: licences, certificates and restrictions for '
        'your goods still apply exactly as they would without a '
        'preference claim.</td></tr>'
        '</tbody></table>'
        '<h3>India to UK documents checklist</h3>'
        '<ul><li>Commercial invoice and packing list, consistent '
        'with the cargo.</li><li>Transport document for the '
        'shipment.</li><li>Your GB EORI number (XI for Northern '
        'Ireland) and the commodity code.</li><li>The agreed '
        'proof of origin, matching the invoice and packing '
        'list.</li><li>Any licence or certificate your goods '
        'need.</li></ul>'
        '<p>For a quote, send the origin point, UK delivery '
        'postcode, goods description and commodity code, weight and '
        'dimensions, Incoterm, ready date and which proof-of-origin '
        'route you will use, so duty handling is itemised before '
        'you commit. Source: <a href="https://www.business.gov.uk/'
        'export-from-uk/markets/india/trade-agreement/tariffs-and-'
        'customs-for-imports-from-and-exports-to-india/">Department '
        'for Business and Trade \u2014 tariffs and customs for '
        'imports from and exports to India</a>, checked 1 January '
        '2027. General information, not customs advice.</p></section>')
    china = (
        '<section data-jan2027-china-fob-ddp="2027-01-01"><h2>'
        'FOB vs DDP from China: who carries which cost and risk</h2>'
        '<p>Updated 1 January 2027. The quote checklist, documents '
        'and DDP-vs-DAP importer-of-record guidance are above; this '
        'table covers the FOB decision importers most often get '
        'wrong.</p>'
        '<table><thead><tr><th></th><th>FOB (free on board)</th>'
        '<th>DDP (delivered duty paid)</th></tr></thead><tbody>'
        '<tr><td>Supplier covers</td><td>Goods delivered on board '
        'the vessel at the named Chinese port, export cleared.</td>'
        '<td>Freight, UK duty and import VAT handling bundled to '
        'your door in one price.</td></tr>'
        '<tr><td>You arrange/pay</td><td>International freight, UK '
        'customs clearance, duty and import VAT handling, and final '
        'delivery \u2014 each itemised in your quote.</td>'
        '<td>Confirm in writing who is importer of record; if the '
        'wrong party is, you may be unable to reclaim import VAT '
        'or evidence the import.</td></tr>'
        '<tr><td>Choose it when</td><td>You want control of the '
        'freight booking, clearance on your own EORI and a '
        'line-by-line landed cost.</td><td>Simplicity matters more '
        'than line-by-line control, and the importer-of-record and '
        'VAT position are confirmed before you agree terms.</td></tr>'
        '</tbody></table>'
        '<h3>Exclusions to confirm on any China to UK quote</h3>'
        '<ul><li>Duty and import VAT, if the quote is not DDP or '
        'they are stated as excluded.</li><li>HMRC inspection, '
        'storage or demurrage if documents or clearance are '
        'delayed.</li><li>Licences or certificates for restricted '
        'goods.</li><li>Delivery constraints at the destination '
        '(access, booking slots, unloading) not stated in the '
        'quote.</li><li>Any leg not named: collection, terminal '
        'handling and final delivery are separate lines, not '
        'assumptions.</li></ul>'
        '<p>No fixed transit time or price is published here '
        'because both depend on mode, scope, origin and '
        'destination points and the date quoted; compare quotes on '
        'the same itemised scope. See the <a href="/guides/'
        'customs-clearance/">UK customs clearance guide</a> or '
        '<a href="/get-a-quote/">request an itemised quote</a>.'
        '</p></section>')
    congestion = (
        '<section data-jan2027-congestion-dates="2027-01-01"><h2>'
        'Dates on this page: published, updated, data through</h2>'
        '<ul><li><strong>Published:</strong> 1 January 2027 '
        '(31 December 2026 dated edition).</li>'
        '<li><strong>Updated:</strong> 1 January 2027.</li>'
        '<li><strong>Data through:</strong> the latest port-'
        'evidence refresh was 31 December 2026, covering 16 of 17 '
        'ports. Vessel-data refresh is currently <strong>paused'
        '</strong>: the VesselAPI free quota stands at 148 of 150 '
        'calls used and resets on 18 January 2027, so no newer '
        'vessel figures are published until refresh resumes.</li>'
        '</ul><p>Nothing on this page is live conditions. Check '
        'the edition date before using any figure to plan a '
        'shipment, and confirm current conditions with the '
        'terminal or your carrier before booking. Unknown does '
        'not mean normal operations.</p></section>')
    customs = (
        '<section data-jan2027-cbam-in-force="2027-01-01"><h2>'
        'UK CBAM is now in force: law, guidance and Carrgo\u2019s '
        'service</h2>'
        '<p>Last verified 1 January 2027. UK CBAM applies to '
        'imports from <strong>1 January 2027</strong> in the '
        'aluminium, cement, fertiliser, hydrogen and iron and '
        'steel sectors (specified commodity codes). The threshold '
        'tests, Q1 2027 rates and record-keeping detail are in the '
        'CBAM box on this guide; what follows is how to read '
        'them.</p>'
        '<table><thead><tr><th>Layer</th><th>What it is</th></tr>'
        '</thead><tbody>'
        '<tr><td><strong>Law</strong></td><td>CBAM applies from '
        '1 January 2027. Records must be kept from that date for '
        '6 years, even below the \u00a350,000 threshold, and a '
        '\u00a3500 fixed penalty is possible if they are not. '
        'Registration opens 1 January 2028; importers liable in '
        '2027 must register by <strong>31 January 2028</strong>, '
        'with the first return and payment due <strong>31 May '
        '2028</strong>.</td></tr>'
        '<tr><td><strong>HMRC guidance</strong></td><td>GOV.UK '
        'guidance explains the two \u00a350,000 threshold tests '
        '(expect \u00a350,000 or more in the next 30 days, or '
        '\u00a350,000 or more imported in the previous 12 months, '
        'counting only imports from 1 January 2027), the records '
        'to keep and the quarterly rates. Guidance explains the '
        'law; it is not itself the law.</td></tr>'
        '<tr><td><strong>Draft, not law</strong></td><td>An '
        'exemption for EU, EEA or Swiss-origin goods is '
        '<strong>draft only</strong>. Do not plan on those goods '
        'being exempt from the threshold or a return unless and '
        'until it is enacted; keep origin evidence either way. '
        'Earlier wording on this page presented that exemption as '
        'settled and was corrected on 1 January 2027.</td></tr>'
        '<tr><td><strong>Carrgo service</strong></td><td>Carrgo '
        'can coordinate the freight and UK import declaration and '
        'flag CBAM-scope commodity codes in your quote. CBAM '
        'registration, records and returns remain the '
        'importer\u2019s responsibility.</td></tr>'
        '</tbody></table>'
        '<p>Sources checked 1 January 2027: <a href="https://www.'
        'gov.uk/guidance/keeping-records-for-carbon-border-'
        'adjustment-mechanism-cbam">GOV.UK \u2014 Keeping records '
        'for CBAM</a>, <a href="https://www.gov.uk/guidance/work-'
        'out-the-date-youll-need-to-register-for-carbon-border-'
        'adjustment-mechanism-cbam">GOV.UK \u2014 Work out the '
        'date you will need to register for CBAM</a> and '
        '<a href="https://www.gov.uk/guidance/rates-for-the-'
        'carbon-border-adjustment-mechanism-cbam">GOV.UK \u2014 '
        'Rates for CBAM</a>. General information, not tax or '
        'customs advice.</p></section>')
    sevington = (
        '<section id="sevington-2027" data-jan2027-sevington-detail'
        '="2027-01-01"><h2>Sevington move in detail: what changes '
        'and what does not</h2>'
        '<p>Last verified 1 January 2027 against the GOV.UK '
        'December 2026 update. The summary box is above; this is '
        'the operational detail for Channel-route shipments.</p>'
        '<h3>What changes from 7am on Sunday 28 February 2027</h3>'
        '<ul><li>Sevington Inland Border Facility stops customs '
        'checks and some processes.</li>'
        '<li>Route 1 (documentary) and Route 2 (physical) checks, '
        'inbound and outbound, move to the official check '
        'locations at <strong>Port of Dover, Western Docks, Lord '
        'Warden Square, Dover CT17 9DN</strong> and '
        '<strong>Eurotunnel, Folkestone Services, Junction 11 '
        'M20, Hythe CT21 4BL</strong>. These are the official '
        'facility addresses for attending checks, not Carrgo '
        'addresses.</li>'
        '<li>Office of Transit checks, ATA and TIR carnet '
        'processing and licence processing move to the same two '
        'facilities.</li></ul>'
        '<h3>What does not change</h3>'
        '<ul><li>Until 28 February 2027, keep using Sevington and '
        'existing processes.</li>'
        '<li>Transit Office of Departure and Destination stays at '
        'Sevington temporarily, until further notice.</li>'
        '<li>Sanitary and phytosanitary (SPS) checks stay at '
        'Sevington Border Control Post.</li></ul>'
        '<h3>Actions for importers and hauliers</h3>'
        '<ul><li>Follow the site named in your CDS, GVMS or '
        'GOV.UK instructions for each movement; attending the '
        'wrong site means being turned away.</li>'
        '<li>Brief drivers and agents on the 28 February change '
        'before the first affected movement, not on the day.</li>'
        '<li>Keep declaration readiness (EORI, commodity codes, '
        'documents) ahead of collection so a check-site change '
        'does not compound a paperwork delay.</li></ul>'
        '<p>Source: <a href="https://www.gov.uk/government/'
        'publications/community-common-transit-and-tir-'
        'newsletters/december-2026-future-customs-infrastructure-'
        'arrangements-at-sevington-inland-border-facility-update">'
        'GOV.UK \u2014 Future customs infrastructure arrangements '
        'at Sevington Inland Border Facility update (December '
        '2026)</a>, checked 1 January 2027.</p></section>')
    germany = (
        '<section data-jan2027-germany-groupage="2027-01-01"><h2>'
        'Groupage or dedicated load from Germany?</h2>'
        '<p>Updated 1 January 2027. Documents, EORI and DDP-vs-DAP '
        'guidance are above; this covers the load decision and '
        'the Incoterms behind it.</p>'
        '<table><thead><tr><th></th><th>Groupage (part load)</th>'
        '<th>Dedicated (full load)</th></tr></thead><tbody>'
        '<tr><td>Suits</td><td>Smaller consignments sharing '
        'vehicle space with other cargo.</td><td>Loads that fill '
        'the vehicle, or cargo that should not be co-loaded.</td>'
        '</tr><tr><td>Planning</td><td>Consolidation and '
        'deconsolidation handling at both ends; collection and '
        'delivery windows follow the groupage schedule.</td>'
        '<td>Direct collection to delivery on your timing, with '
        'the crossing and declaration planned around the load.</td>'
        '</tr><tr><td>Compare on</td><td colspan="2">The same '
        'itemised scope: collection, crossing, UK customs '
        'clearance, duty and import VAT handling, and delivery, '
        'with exclusions stated. A groupage price and a dedicated '
        'price are not the same product.</td></tr></tbody></table>'
        '<h3>Incoterms on Germany to UK quotes</h3>'
        '<table><thead><tr><th>Term</th><th>Supplier covers</th>'
        '<th>You arrange</th></tr></thead><tbody>'
        '<tr><td>EXW</td><td>Goods ready at their premises.</td>'
        '<td>Collection, export and UK import declarations, '
        'freight and delivery.</td></tr>'
        '<tr><td>FCA</td><td>Goods delivered, export cleared, to '
        'the named place or carrier.</td><td>Main carriage, UK '
        'clearance and delivery.</td></tr>'
        '<tr><td>FOB</td><td>For sea freight via Hamburg or '
        'Bremerhaven: goods on board the vessel, export '
        'cleared.</td><td>Ocean freight, UK clearance and '
        'delivery.</td></tr>'
        '<tr><td>DAP</td><td>Carriage to the named UK place; you '
        'are importer of record.</td><td>UK duty and import VAT '
        'handling, reclaiming VAT where eligible.</td></tr>'
        '<tr><td>DDP</td><td>Freight, duty and import VAT handling '
        'bundled to your door.</td><td>Confirm who is importer of '
        'record before agreeing terms.</td></tr>'
        '</tbody></table>'
        '<p><strong>Dated note:</strong> from 7am on Sunday '
        '28 February 2027, Sevington customs checks move to Dover '
        'Western Docks and Eurotunnel Folkestone. See the '
        '<a href="/guides/customs-clearance/#sevington-2027">'
        'Sevington update: what changes and what does not</a> '
        'before planning Channel-route movements around that '
        'date.</p></section>')
    plan = {
        "routes/india-to-uk/index.html": [
            ("data-jan2027-india-fta-table", india)],
        "routes/china-to-uk/index.html": [
            ("data-jan2027-china-fob-ddp", china)],
        "resources/uk-port-congestion-report/index.html": [
            ("data-jan2027-congestion-dates", congestion)],
        "resources/port-congestion-tracker/index.html": [
            ("data-jan2027-congestion-dates", congestion)],
        "guides/customs-clearance/index.html": [
            ("data-jan2027-cbam-in-force", customs),
            ("data-jan2027-sevington-detail", sevington)],
        "routes/germany-to-uk/index.html": [
            ("data-jan2027-germany-groupage", germany)],
    }
    # Correct the pre-1-Jan exemption wording wherever it is already
    # built into the preserved customs guide (box + timeline row).
    corrections = [
        ("Exempt goods originating in the <strong>EU, EEA or "
         "Switzerland</strong> do not count towards the \u00a350,000 "
         "threshold or a CBAM return, but you must still keep records "
         "for them, including evidence of origin and of the exemption.",
         "<strong>Correction, 1 January 2027:</strong> an exemption "
         "for goods originating in the <strong>EU, EEA or "
         "Switzerland</strong> is <strong>draft only, not law</strong>. "
         "Do not treat those goods as exempt from the \u00a350,000 "
         "threshold or a CBAM return unless and until the exemption "
         "is enacted; keep records, including evidence of origin, "
         "either way."),
        ("EU/EEA/Switzerland-origin exempt goods do not count "
         "towards the threshold",
         "the EU/EEA/Switzerland exemption is draft only, not law "
         "(corrected 1 January 2027)"),
    ]
    for rel, blocks in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("january-packages MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        for old, new in corrections:
            html = html.replace(old, new)
        for marker, block in blocks:
            if marker in html:
                continue
            if "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        if html != orig:
            html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                          r'\g<1>2027-01-01\g<2>', html)
            html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                          r'\g<1>2027-01-01\g<2>', html)
            page.write_text(html, encoding="utf-8")
            print("january-packages applied", rel)


def apply_maersk_port_charges_20270101(output_dir):
    """Owner approved 1 Jan 2027 13:10 GMT: Maersk UK port charges
    effective 1 Jan 2027, verified Maersk primary advisories published
    28 Dec 2026, checked 1 Jan 2027. Totals are Carrgo Analysis for
    one container/one entry, new charges only. Existing customs guide
    + news index only, no new page, titles/metas frozen."""
    rows = [
        ("Liverpool","\u00a3103.58","\u00a328.28","\u00a3131.86"),
        ("London Gateway","\u00a374.21","\u00a324.40","\u00a398.61"),
        ("Southampton","\u00a354.61","\u00a324.40","\u00a379.01"),
        ("Tilbury (CNS)","\u00a333.44","\u00a334.19","\u00a367.63"),
        ("Tilbury (MCP)","\u00a333.40","\u00a334.18","\u00a367.58"),
        ("Greenock","\u00a334.97","\u00a328.28","\u00a363.25"),
        ("Teesport","\u00a314.99","\u00a323.57","\u00a338.56"),
        ("Grangemouth","\u00a337.21","\u2014","\u00a337.21"),
        ("Thamesport","\u00a318.73","\u00a317.84","\u00a336.57"),
        ("Portsmouth","\u00a330.49","\u2014","\u00a330.49"),
        ("Hull","\u00a316.18","\u2014","\u00a316.18"),
        ("Immingham","\u00a316.18","\u2014","\u00a316.18"),
        ("Felixstowe","\u00a35.97","\u2014","\u00a35.97"),
    ]
    trs = "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td><strong>{d}</strong></td></tr>"
        for a,b,c,d in rows)
    section = (
        '<section id="maersk-uk-port-charges-2027" '
        'data-maersk-port-charges="2027-01-01"><h2>New UK port charges '
        'on Maersk customs-clearance invoices from 1 January 2027</h2>'
        '<p>Updated 1 January 2027. From 1 January 2027, a number of UK '
        'ports have implemented new per-container charges. Maersk passes '
        'these charges on to customers where Maersk provides the customs '
        'clearance service, invoices them accordingly and will backdate '
        'them where applicable. Some import charges were still shown as '
        'pending in Maersk\u2019s schedule. Port Entry is charged per '
        'customs entry, not per container. Charges are valid at time of '
        'shipment and subject to change. Other port charges that did not '
        'increase at the start of the year are listed separately by '
        'Maersk and are <strong>not</strong> included in the totals '
        'below \u2014 so these are the new-charge element only, not the '
        'full port bill.</p>'
        '<h3>New import charges totalled by port (Carrgo analysis)</h3>'
        '<p>\u201cPer container\u201d sums every new per-container charge '
        'listed for that port; Port Entry is shown separately because it '
        'is per entry. The final column is a worked example for '
        '<strong>one container on one entry</strong> only.</p>'
        '<table><thead><tr><th>Port (import)</th><th>New charges per '
        'container</th><th>Port Entry (per entry)</th><th>1 container / '
        '1 entry total</th></tr></thead><tbody>' + trs +
        '</tbody></table>'
        '<p>Workings (per container): Liverpool \u00a32.00 inventory + '
        '\u00a379.19 security/ISPS + \u00a322.39 infrastructure; London '
        'Gateway \u00a33.09 + \u00a332.30 + \u00a319.07 + \u00a319.75 '
        'energy adjustment; Southampton \u00a33.09 + \u00a329.96 + '
        '\u00a321.56; Tilbury CNS \u00a33.09 + \u00a311.40 + '
        '\u00a312.95 + \u00a36.00, MCP \u00a32.84 + \u00a311.39 + '
        '\u00a312.95 + \u00a36.22 (MCP inventory taken as \u00a32.84 '
        'of the \u00a32.84/\u00a33.09 pair Maersk lists; MCP '
        'infrastructure \u00a312.95, or \u00a315.54 at the Riverside '
        'RoRo berth \u2014 add \u00a32.59 there); Greenock \u00a32.00 + '
        '\u00a332.97; Teesport \u00a32.00 + \u00a32.34 + \u00a310.65; '
        'Grangemouth \u00a32.00 + \u00a315.50 BCP common user + '
        '\u00a36.21 energy transition + \u00a313.50; Thamesport '
        '\u00a32.00 + \u00a311.86 + \u00a34.87 emergency fuel; '
        'Portsmouth \u00a33.09 + \u00a32.40 + \u00a32.00 + \u00a34.50 '
        '+ \u00a37.50 + \u00a311.00; Hull/Immingham \u00a32.00 + '
        '\u00a314.18 UK border controls; Felixstowe \u00a32.00 + '
        '\u00a33.97 emergency fuel.</p>'
        '<p><strong>Exports:</strong> new Port Inventory charge '
        '\u00a30.47 per container at every listed UK port, plus '
        'port-specific items \u2014 Liverpool Port Security \u00a346.20, '
        'Greenock infrastructure \u00a334.30, Grangemouth \u00a313.50 + '
        '\u00a36.21, Tilbury \u00a312.95 + \u00a36.22, Teesport '
        '\u00a310.65 + \u00a32.34, Thamesport Port Entry \u00a38.58 '
        'per entry.</p>'
        '<h3>What importers should check</h3><ol>'
        '<li>Is Maersk doing your clearance? These pass-throughs apply '
        'where Maersk provides clearance \u2014 other agents or ports '
        'may differ.</li>'
        '<li>Liverpool and London Gateway clearance invoices will jump '
        'most; budget the per-entry charge once per entry, not per box, '
        'on multi-container entries.</li>'
        '<li>Backdating: January invoices may be reissued \u2014 query '
        'any charge not matching your port and entry count.</li>'
        '<li>This is separate from duty and import VAT and from CBAM '
        'record-keeping, which also started 1 January 2027.</li></ol>'
        '<p>Charge names, amounts and dates are verified from Maersk '
        'primary advisories published 28 December 2026 and checked '
        '1 January 2027: <a href="https://www.maersk.com/news/articles/'
        '2026/12/28/uk-import-port-charges-january">Maersk UK import port '
        'charges</a> and <a href="https://www.maersk.com/news/articles/'
        '2026/12/28/uk-export-port-charges-january">Maersk UK export port '
        'charges</a>. Port totals and importer guidance are Carrgo '
        'analysis from that schedule. Dataset: <a href="/data/'
        'maersk-uk-port-charges-2027-01-01.csv">Maersk UK port charges '
        '2027-01-01 (CSV)</a> \u2014 new charges only, methodology and '
        'source in the file. General information, not customs advice.'
        '</p></section>')
    news = (
        '<section data-maersk-news-update="2027-01-01"><h2>Maersk UK '
        'port charges from 1 January 2027 \u2014 checked 1 January '
        '2027</h2><p>New UK port charges apply from 1 January 2027 and '
        'Maersk passes them on where it provides customs clearance, '
        'backdating where applicable. Carrgo\u2019s worked totals for '
        'one container on one entry (new charges only, not the full port '
        'bill) put Liverpool highest at \u00a3131.86, then London '
        'Gateway \u00a398.61 and Southampton \u00a379.01; Felixstowe '
        'is \u00a35.97. Port Entry is per entry, not per container. '
        'Full table, workings, export charges and importer checks: '
        '<a href="/guides/customs-clearance/'
        '#maersk-uk-port-charges-2027">new UK port charges on Maersk '
        'customs-clearance invoices</a>. Dataset: <a href="/data/'
        'maersk-uk-port-charges-2027-01-01.csv">CSV, checked 1 January '
        '2027</a>. Sources: Maersk import and export advisories '
        'published 28 December 2026, linked in the guide.</p></section>')
    plan = {
        "guides/customs-clearance/index.html": (
            "data-maersk-port-charges", section, None),
        "news/index.html": (
            "data-maersk-news-update", news,
            "<h2>Original data series</h2>"),
    }
    for rel, (marker, block, anchor) in plan.items():
        page = output_dir / rel
        if not page.exists():
            print("maersk-port-charges MISSING", rel)
            continue
        html = page.read_text(encoding="utf-8", errors="ignore")
        orig = html
        if marker not in html:
            if anchor and anchor in html:
                html = html.replace(anchor, block + anchor, 1)
            elif "</main>" in html:
                html = html.replace("</main>", block + "</main>", 1)
            elif "</body>" in html:
                html = html.replace("</body>", block + "</body>", 1)
            else:
                html = html + block
        if rel == "news/index.html":
            html = html.replace("Updated 21 December 2026.",
                                  "Updated 1 January 2027.", 1)
        if html != orig:
            html = re.sub(r'("dateModified"\s*:\s*")[^"]+(")',
                          r'\g<1>2027-01-01\g<2>', html)
            html = re.sub(r'(article:modified_time" content=")[^"]+(")',
                          r'\g<1>2027-01-01\g<2>', html)
            page.write_text(html, encoding="utf-8")
            print("maersk-port-charges applied", rel)



def main():
    """Generate all static files and push to gh-pages."""
    
    gh_pages_dir = Path(os.environ.get("CARRGO_GH_PAGES_DIR", r"C:\Users\44786\Documents\kimi\workspace\carrgo-gh-pages"))
    
    if not gh_pages_dir.exists():
        print(f"ERROR: {gh_pages_dir} not found.")
        return 1
    
    index_path = gh_pages_dir / "index.html"
    if not index_path.exists():
        print(f"ERROR: {index_path} not found.")
        return 1
    
    # Read the base HTML
    base_html = index_path.read_text(encoding="utf-8")

    # Make repeated generator runs idempotent when using an already-generated
    # GitHub Pages checkout as the base.
    base_html = re.sub(
        r'\s*<script>\s*\(function\(\)\{\s*var p = location\.pathname;.*?history\.replaceState\(null, \'\', \'/#\' \+ p\);.*?\}\)\(\);\s*</script>\s*',
        "\n",
        base_html,
        flags=re.DOTALL,
    )
    base_html = re.sub(
        r'\s*<noscript>\s*<div style="max-width:800px;margin:40px auto;padding:20px;font-family:system-ui,sans-serif;line-height:1\.6">.*?</div>\s*</noscript>\s*',
        "\n",
        base_html,
        flags=re.DOTALL,
    )

    canonical_index_script = """<script>
  if (window.location.pathname === '/index.html') {
    window.location.replace('/' + window.location.search + window.location.hash);
  }
</script>
"""
    if "window.location.pathname === '/index.html'" not in base_html:
        base_html = base_html.replace("<head>", "<head>\n" + canonical_index_script, 1)
    
    # Remove the www-stripping script
    base_html = base_html.replace(
        "<script>if(location.hostname.startsWith('www.')){location.href=location.href.replace('www.','')}</script>",
        ""
    )
    
    # Fix canonical URLs to use www
    base_html = base_html.replace('href="https://carrgo.co.uk/', 'href="https://www.carrgo.co.uk/')
    base_html = base_html.replace('content="https://carrgo.co.uk/', 'content="https://www.carrgo.co.uk/')
    base_html = base_html.replace('"url":"https://carrgo.co.uk', '"url":"https://www.carrgo.co.uk')
    
    generated = 0
    
    # Generate each route's static HTML
    for route, meta in ROUTES.items():
        html = build_html(route, meta, base_html)
        
        output = write_route_file(gh_pages_dir, route, html)
        output.write_text(html, encoding="utf-8")
        generated += 1
        print(f"Generated: {output}")

    # Generate GitHub Pages-compatible redirect files for legacy and shorthand URLs.
    # GitHub Pages does not support Netlify _redirects, so these prevent old URLs
    # from returning hard 404 responses while pointing crawlers to the canonical page.
    for source_route, target_route in expanded_redirects().items():
        # Avoid overwriting real pages or Windows paths where a .html/.xlsx file and directory collide.
        if source_route.rstrip("/") == target_route.rstrip("/") or source_route.endswith(".html/") or source_route.endswith(".xlsx/"):
            continue

        target_meta = ROUTES.get(target_route) or REDIRECT_TARGET_META.get(target_route)
        if not target_meta:
            print(f"WARNING: missing redirect target metadata for {source_route} -> {target_route}")
            continue

        # Never overwrite a real (non-stub) page with a redirect stub;
        # existing stubs are rewritten so target corrections take effect.
        cleaned = source_route.lstrip("/")
        existing = (gh_pages_dir / cleaned) if cleaned.endswith(".html") else (gh_pages_dir / cleaned / "index.html")
        if existing.is_file() and source_route not in STATIC_REDIRECTS:
            current = existing.read_text(encoding="utf-8", errors="ignore")
            if "<h1>Redirecting</h1>" not in current and 'http-equiv="refresh"' not in current:
                print(f"Skipping redirect {source_route}: real page exists")
                continue
        redirect_html = build_redirect_html(source_route, target_route, target_meta)
        output = write_route_file(gh_pages_dir, source_route, redirect_html)
        generated += 1
        print(f"Generated redirect: {output} -> {target_route}")
    
    # Generate 404.html with a JavaScript redirect map for unmatched legacy paths.
    redirect_map_json = json.dumps({k: (v if v.endswith("/") or "." in v.rsplit("/", 1)[-1] else v + "/") for k, v in expanded_redirects().items()}, indent=4)
    not_found_html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page Not Found | Carrgo</title>
  <meta name="robots" content="noindex, follow">
  <script>
    const redirects = {redirect_map_json};
    const path = window.location.pathname;
    const bare = path.replace(/\\/index\\.html$/i, '').replace(/\\.html$/i, '').replace(/\\/$/, '') || '/';
    const target = redirects[path] || redirects[bare] || redirects[bare + '.html']
      || redirects[path.toLowerCase()] || redirects[bare.toLowerCase()]
      || (bare !== path ? bare + '/' : null);
    if (target && target !== path) window.location.replace(target + window.location.search + window.location.hash);
  </script>
</head>
<body>
  <main style="font-family: Arial, sans-serif; max-width: 680px; margin: 80px auto; padding: 0 20px; line-height: 1.5;">
    <h1>Page not found</h1>
    <p>The page you requested has moved. Use the links below to continue.</p>
    <p><a href="/get-a-quote/">Get a quote</a> · <a href="/services/">Services</a> · <a href="/contact/">Contact Carrgo</a></p>
  </main>
</body>
</html>
'''

    (gh_pages_dir / "404.html").write_text(not_found_html, encoding="utf-8")
    print(f"Generated: {gh_pages_dir / '404.html'}")
    generated += 1
    
    # Update CNAME to www.carrgo.co.uk
    (gh_pages_dir / "CNAME").write_text("www.carrgo.co.uk\n", encoding="utf-8")
    print(f"Updated: {gh_pages_dir / 'CNAME'} -> www.carrgo.co.uk")
    
    fix_preserved_static_pages(gh_pages_dir)
    apply_cannibalisation_passages(gh_pages_dir)
    apply_package_b_and_christmas(gh_pages_dir)
    apply_ctr_citation_20261225(gh_pages_dir)
    apply_internal_pages_20261225(gh_pages_dir)
    apply_instagram_internal_linking_20261226(gh_pages_dir)
    apply_keyword_internal_linking_20261227(gh_pages_dir)
    apply_seo131_20261227(gh_pages_dir)
    apply_seo135_20261227(gh_pages_dir)
    apply_def0001_20261227(gh_pages_dir)
    apply_cbam_sevington_20261228(gh_pages_dir)
    apply_indexing_ctr_20261228(gh_pages_dir)
    apply_bing_fixes_20261228(gh_pages_dir)
    apply_meta_og_schema_20261228(gh_pages_dir)
    apply_intelligence_20261228(gh_pages_dir)
    apply_cbam_threshold_rates_20261229(gh_pages_dir)
    apply_commodity_eudr_20261229(gh_pages_dir)
    apply_india_fta_origin_20261229(gh_pages_dir)
    apply_swappsy_taxi_bournemouth_20261229(gh_pages_dir)
    apply_eudr_f47_ev_battery_20261230(gh_pages_dir)
    apply_self_ranking_evidence_20261230(gh_pages_dir)
    apply_customs_timeline_20261230(gh_pages_dir)
    apply_january_packages_20270101(gh_pages_dir)
    apply_maersk_port_charges_20270101(gh_pages_dir)

    update_sitemap_with_indexable_pages(gh_pages_dir)

    sync_app_asset_references(gh_pages_dir, base_html)

    # Fix crawl traps in preserved static pages that are not generated from the
    # React app. GitHub Pages cannot serve both a file and folder at the same
    # .xlsx path, so links must point to the actual file without a trailing slash.
    bad_download = "/assets/downloads/carrgo-uk-import-cost-tracker.xlsx/"
    good_download = "/assets/downloads/carrgo-uk-import-cost-tracker.xlsx"
    for html_path in gh_pages_dir.rglob("*.html"):
        page = html_path.read_text(encoding="utf-8")
        updated = page.replace(bad_download, good_download)
        if updated != page:
            html_path.write_text(updated, encoding="utf-8")
            print(f"Fixed download link: {html_path}")
    
    print(f"\n=== SUCCESS: Generated {generated} static HTML files ===")
    print(f"Every route now has proper SEO meta tags and static content.")
    print(f"Google can index all pages. Users can access any URL directly.")
    return 0


if __name__ == "__main__":
    exit(main())
