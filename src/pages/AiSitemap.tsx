import { Link } from 'react-router-dom';
import Seo from '../components/Seo';
import { Ship, Globe, FileText, Building2, ExternalLink } from 'lucide-react';

/* ── Page Data with Categories ── */
const servicePages = [
  { path: '/cargo-shipping-company', title: 'Cargo Shipping Company', desc: 'UK cargo shipping company for importers and exporters needing sea freight, air cargo, road freight, customs and delivery.', modified: '2026-09-08' },
  { path: '/services/sea-freight', title: 'Sea Freight', desc: 'FCL & LCL container shipping worldwide to UK ports including Felixstowe, Southampton, and London Gateway.', modified: '2025-01-15' },
  { path: '/services/air-freight', title: 'Air Freight', desc: 'Express and economy air cargo from China, USA, UAE, and Europe to UK airports.', modified: '2025-01-15' },
  { path: '/services/road-freight', title: 'Road Freight', desc: 'FTL & LTL European haulage to and from the UK with daily departures and GPS tracking.', modified: '2025-01-15' },
  { path: '/services/rail-freight-china-uk', title: 'Rail Freight China to UK', desc: 'New Silk Road rail shipping — faster than sea (14-20 days), 40% cheaper than air.', modified: '2025-01-15' },
  { path: '/services/customs-clearance', title: 'Customs Clearance', desc: 'Authorised customs brokers handling all UK import and export declarations.', modified: '2025-01-15' },
  { path: '/services/door-to-door', title: 'Door-to-Door Freight', desc: 'Complete factory-to-warehouse forwarding with one quote and one invoice.', modified: '2025-01-15' },
  { path: '/services/amazon-fba-freight', title: 'Amazon FBA Freight', desc: 'FBA prep, labelling, and delivery to UK Amazon fulfilment centres including BHX4, EMA1, LBA1.', modified: '2025-01-15' },
  { path: '/services/warehousing', title: 'Warehousing', desc: 'Midlands storage with pick and pack, container devanning, bonded warehouse, and UK-wide distribution.', modified: '2025-01-15' },
  { path: '/services/container-shipping', title: 'Container Shipping', desc: '20ft, 40ft and 40ft HC container shipping with FCL and LCL options and customs clearance.', modified: '2026-12-13' },
  { path: '/services/logistics', title: 'Logistics', desc: 'End-to-end logistics, freight consolidation and multi-modal transport for UK businesses.', modified: '2026-12-13' },
  { path: '/services/break-bulk-project-cargo/', title: 'Break-Bulk & Project Cargo', desc: 'Oversized and project cargo shipping to the UK that does not fit a standard container.', modified: '2026-12-13' },
  { path: '/services/ddp-shipping-uk/', title: 'DDP Shipping UK', desc: 'Delivered Duty Paid shipping to the UK, importer of record and VAT responsibilities explained.', modified: '2026-12-13' },
  { path: '/freight-forwarder-manchester', title: 'Freight Forwarder Manchester', desc: 'Sea, air and road freight with customs clearance for Manchester and North West businesses.', modified: '2026-12-13' },
  { path: '/customs-clearance-manchester/', title: 'Customs Clearance Manchester', desc: 'UK customs declaration support for Manchester and North West importers and exporters.', modified: '2026-12-13' },
];

const routePages = [
  { path: '/routes/china-to-uk', title: 'China to UK', desc: 'Sea 25-35 days, Air 3-5 days, Rail 14-20 days. Major Chinese ports to all UK ports.', modified: '2025-01-15' },
  { path: '/routes/germany-to-uk', title: 'Germany to UK', desc: 'Road 2-4 days, Sea 5-8 days, Air 1-2 days. Daily departures from major German cities.', modified: '2025-01-15' },
  { path: '/routes/netherlands-to-uk', title: 'Netherlands to UK', desc: 'Road 1-3 days, Sea 3-5 days, Air 1 day. Short-sea and road freight via Rotterdam.', modified: '2025-01-15' },
  { path: '/routes/india-to-uk', title: 'India to UK', desc: 'Sea 20-28 days, Air 3-5 days. Regular sailings from Mumbai, Chennai, and Mundra.', modified: '2025-01-15' },
  { path: '/routes/usa-to-uk', title: 'USA to UK', desc: 'USA to UK freight forwarding for commercial cargo, with sea and air options, customs clearance and UK delivery.', modified: '2026-09-08' },
  { path: '/routes/turkey-to-uk', title: 'Turkey to UK', desc: 'Road freight, sea freight and air cargo from Istanbul, Bursa, Izmir and Mersin to UK delivery with customs handled.', modified: '2026-09-08' },
  { path: '/routes/uae-to-uk', title: 'UAE to UK', desc: 'Sea 18-24 days, Air 2-4 days. Middle East shipping via Jebel Ali and Abu Dhabi.', modified: '2025-01-15' },
  { path: '/routes/spain-to-uk', title: 'Spain to UK', desc: 'Road 4-9 days, Sea 7-12 days. Road freight and short sea from Barcelona, Madrid, Valencia.', modified: '2025-01-15' },
  { path: '/routes/belfast-northern-ireland', title: 'Belfast & Northern Ireland', desc: 'Sea 8-14 hrs, Road 1-2 days. Full GB-NI freight with Windsor Framework customs support.', modified: '2025-01-15' },
  { path: '/routes/dublin-ireland', title: 'Dublin & Ireland', desc: 'Sea 8-14 hrs, Road 1-2 days. GB-IE freight with Irish customs clearance via RoRo ferry.', modified: '2025-01-15' },
  { path: '/routes/france-to-uk/', title: 'France to UK', desc: 'Road freight and customs clearance from France to the UK via Calais-Dover and the Channel Tunnel.', modified: '2026-12-13' },
  { path: '/routes/belgium-to-uk/', title: 'Belgium to UK', desc: 'Freight from Belgium to the UK via Zeebrugge and Antwerp, with customs clearance.', modified: '2026-12-13' },
  { path: '/routes/italy-to-uk/', title: 'Italy to UK', desc: 'Groupage and full-load road freight from Italy to the UK, with customs clearance.', modified: '2026-12-13' },
  { path: '/routes/poland-to-uk/', title: 'Poland to UK', desc: 'Groupage road freight from Poland to the UK, including Amazon FBA deliveries.', modified: '2026-12-13' },
  { path: '/routes/vietnam-to-uk/', title: 'Vietnam to UK', desc: 'Sea and air freight from Vietnam to the UK as a China alternative, with customs clearance.', modified: '2026-12-13' },
  { path: '/routes/pakistan-to-uk/', title: 'Pakistan to UK', desc: 'Sea and air freight from Pakistan to the UK for textiles, garments and general cargo.', modified: '2026-12-13' },
];

const resourcePages = [
  { path: '/resources/port-congestion-tracker', title: 'Port Congestion Tracker', desc: 'Dated operating evidence for 17 UK and Ireland ports, with unverified numerical measurements shown as unknown.', modified: '2026-09-28' },
  { path: '/resources/shipping-guides', title: 'Shipping Guides', desc: 'Comprehensive sea, air, road, rail, and customs shipping guides for UK importers.', modified: '2025-01-15' },
  { path: '/resources/container-size-guide', title: 'Container Size Guide', desc: '20ft, 40ft, 40ft HC container dimensions, capacity, weight limits, and loading guidance.', modified: '2025-01-15' },
  { path: '/resources/incoterms-guide', title: 'Incoterms Guide', desc: 'Full guide to all 11 Incoterms 2020 rules: EXW, FCA, CPT, CIP, DAP, DPU, DDP, FAS, FOB, CFR, CIF.', modified: '2025-01-15' },
  { path: '/resources/freight-faqs', title: 'Freight FAQs', desc: 'Answers to common freight forwarding questions about costs, transit times, documentation, and customs.', modified: '2025-01-15' },
  { path: '/resources/industries', title: 'Industries', desc: 'Freight solutions tailored for furniture, e-commerce, automotive, construction, electronics, and fashion.', modified: '2025-01-15' },
  { path: '/resources/our-process', title: 'Our Process', desc: '5-step freight forwarding process from quote request to final delivery.', modified: '2025-01-15' },
  { path: '/resources/post-brexit-customs-guide', title: 'Post-Brexit Customs Guide', desc: 'Navigating UK customs after Brexit: EORI numbers, rules of origin, NI Protocol, Windsor Framework.', modified: '2025-01-15' },
  { path: '/guides/commodity-codes', title: 'Commodity Code Guide', desc: 'How to find a commodity code or HS code for UK imports and avoid customs delays.', modified: '2026-09-08' },
  { path: '/squarespace-import-duties-ddp-tariff-uk-sellers', title: 'Squarespace Import Duties & DDP Guide', desc: 'Import duties, DDP/DDU choices and HS codes for UK Squarespace sellers, with practical tariff workarounds.', modified: '2026-07-16' },
  { path: '/shipstation-uk-customs-delay-check', title: 'ShipStation UK Customs-Delay Check', desc: 'Send your ShipStation export for a UK customs-delay risk check covering HS codes, origin, values and documents.', modified: '2026-07-16' },
  { path: '/business-central-import-duty-landed-cost-readiness', title: 'Business Central Landed Cost Readiness', desc: 'Import duty and landed-cost readiness review for Dynamics 365 Business Central users.', modified: '2026-07-16' },
  { path: '/salesforce-freight-quote-readiness', title: 'Salesforce Freight Quote Readiness', desc: 'Readiness review scoring freight enquiries on nine fields for Salesforce teams.', modified: '2026-07-16' },
  { path: '/sap-business-one-import-duty-landed-cost-readiness', title: 'SAP Business One Landed Cost Readiness', desc: 'Import duty and landed-cost readiness review for SAP Business One users.', modified: '2026-07-16' },
  { path: '/guides/', title: 'UK Import Guides', desc: 'EORI numbers, commodity codes, import VAT, customs clearance and WooCommerce importing guides.', modified: '2026-12-13' },
  { path: '/blog/sea-freight-costs-2026.html', title: 'Sea Freight Costs 2026', desc: 'Ocean freight, surcharges, terminal handling, customs and inland delivery costs explained.', modified: '2026-12-13' },
  { path: '/blog/uk-customs-clearance-process-2026.html', title: 'UK Customs Clearance Process 2026', desc: 'CDS declarations, documents, costs, timescales and common customs delays.', modified: '2026-12-13' },
  { path: '/resources/china-uk-rates-july-2026/', title: 'China-UK Shipping Rates July 2026', desc: 'Dated July 2026 analysis of China-UK sea, rail and air freight costs and transit times.', modified: '2026-12-13' },
  { path: '/resources/uk-port-congestion-report/', title: 'UK Port Congestion Report', desc: 'UK port congestion at 17 ports, checked 31 Dec 2026 — Dublin 15 vessels inbound, Belfast 11, Immingham 10, with primary-source evidence.', modified: '2027-01-01' },
  { path: '/resources/uk-port-congestion-report/archive/', title: 'Port Congestion Report Archive', desc: 'Archive of dated UK and Ireland port congestion reports.', modified: '2026-12-13' },
];

const companyPages = [
  { path: '/', title: 'Homepage', desc: 'UK and Ireland freight forwarder. Sea, air, road, and rail shipping with all-inclusive shipment-specific quotes.', modified: '2025-01-15' },
  { path: '/about', title: 'About Carrgo', desc: 'Company story, mission, values, and team.', modified: '2025-01-15' },
  { path: '/contact', title: 'Contact Us', desc: 'Get in touch with Carrgo via email, phone, or contact form for quotes and enquiries.', modified: '2025-01-15' },
  { path: '/get-a-quote', title: 'Get a Quote', desc: 'Free all-inclusive shipment-specific freight quote after reviewing the supplied details. No obligation.', modified: '2025-01-15' },
  { path: '/sitemap', title: 'Sitemap', desc: 'Browse Carrgo services, trade routes, ports, guides, resources and company pages.', modified: '2026-12-13' },
];

const legalPages = [
  { path: '/privacy', title: 'Privacy Policy', desc: 'GDPR-compliant privacy policy covering data collection, use, and protection.', modified: '2025-01-15' },
  { path: '/terms', title: 'Terms of Service', desc: 'Terms and conditions covering freight agreements, liability, insurance, and payment terms.', modified: '2025-01-15' },
];

/* ── Schema.org structured data for the sitemap page ── */
const sitemapSchema = {
  '@context': 'https://schema.org',
  '@type': 'CollectionPage',
  name: 'Sitemap - Carrgo Freight Solutions',
  description: 'Complete sitemap of Carrgo Freight Solutions website. Browse all services, trade routes, resources, and company pages.',
  url: 'https://www.carrgo.co.uk/sitemap',
  isPartOf: {
    '@type': 'WebSite',
    name: 'Carrgo Freight Solutions',
    url: 'https://www.carrgo.co.uk',
  },
  hasPart: [
    ...servicePages.map(p => ({
      '@type': 'WebPage',
      name: p.title,
      description: p.desc,
      url: `https://www.carrgo.co.uk${p.path}`,
    })),
    ...routePages.map(p => ({
      '@type': 'WebPage',
      name: p.title,
      description: p.desc,
      url: `https://www.carrgo.co.uk${p.path}`,
    })),
    ...resourcePages.map(p => ({
      '@type': 'WebPage',
      name: p.title,
      description: p.desc,
      url: `https://www.carrgo.co.uk${p.path}`,
    })),
  ],
};

const staticPaths = new Set([
  '/services/break-bulk-project-cargo/', '/services/ddp-shipping-uk/', '/customs-clearance-manchester/',
  '/routes/france-to-uk/', '/routes/belgium-to-uk/', '/routes/italy-to-uk/', '/routes/poland-to-uk/',
  '/routes/vietnam-to-uk/', '/routes/pakistan-to-uk/', '/guides/', '/blog/sea-freight-costs-2026.html',
  '/blog/uk-customs-clearance-process-2026.html', '/resources/china-uk-rates-july-2026/',
  '/resources/uk-port-congestion-report/', '/resources/uk-port-congestion-report/archive/',
]);

function PageTable({ pages }: { pages: typeof servicePages }) {
  return (
    <table className="w-full text-sm">
      <thead>
        <tr className="border-b border-gray-200">
          <th scope="col" className="text-left py-2 px-3 font-semibold text-gray-700 w-[35%]">Page</th>
          <th scope="col" className="text-left py-2 px-3 font-semibold text-gray-700 w-[50%]">Description</th>
          <th scope="col" className="text-left py-2 px-3 font-semibold text-gray-700 w-[15%]">Last Updated</th>
        </tr>
      </thead>
      <tbody>
        {pages.map((page) => (
          <tr key={page.path} className="border-b border-gray-100 hover:bg-gray-50 transition-colors">
            <td className="py-2 px-3">
              {staticPaths.has(page.path) ? (
                <a
                  href={page.path}
                  className="text-brand-700 font-medium hover:underline inline-flex items-center gap-1"
                >
                  {page.title}
                  <ExternalLink className="w-3 h-3 text-gray-400" aria-hidden="true" />
                </a>
              ) : (
                <Link
                  to={page.path}
                  className="text-brand-700 font-medium hover:underline inline-flex items-center gap-1"
                >
                  {page.title}
                  <ExternalLink className="w-3 h-3 text-gray-400" aria-hidden="true" />
                </Link>
              )}
            </td>
            <td className="py-2 px-3 text-gray-600">{page.desc}</td>
            <td className="py-2 px-3 text-gray-500">
              <time dateTime={page.modified}>{page.modified}</time>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default function AiSitemap() {
  const totalPages = servicePages.length + routePages.length + resourcePages.length + companyPages.length + legalPages.length;

  return (
    <>
      <Seo
        title="Sitemap | Carrgo Freight Solutions"
        description="Sitemap of Carrgo Freight Solutions: browse services, trade routes, ports, guides, resources and company pages."
        ogUrl="https://www.carrgo.co.uk/sitemap"
        canonical="https://www.carrgo.co.uk/sitemap"
        structuredData={sitemapSchema}
      />

      <main role="main" itemScope itemType="https://schema.org/CollectionPage">
        <meta itemProp="name" content="Sitemap - Carrgo Freight Solutions" />
        <meta itemProp="description" content="Complete sitemap of all pages on the Carrgo Freight Solutions website." />

        {/* ─── Header ─── */}
        <section aria-label="Sitemap header" className="bg-gradient-to-br from-brand-900 to-brand-800 text-white py-12 lg:py-16">
          <div className="container-carrgo">
            <div className="max-w-3xl">
              <h1 className="text-3xl lg:text-4xl font-extrabold mb-4">
                Website Sitemap
              </h1>
              <p className="text-lg text-brand-100 leading-relaxed">
                A complete directory of all <strong className="text-white">{totalPages} pages</strong> on the Carrgo Freight Solutions website. Browse our freight services, trade routes, resources, and company information.
              </p>
            </div>
          </div>
        </section>

        {/* ─── Quick Stats ─── */}
        <section aria-label="Sitemap statistics" className="py-8 bg-gray-50 border-b">
          <div className="container-carrgo">
            <dl className="grid grid-cols-2 md:grid-cols-5 gap-4 text-center">
              <div className="bg-white rounded-lg p-4 border">
                <dt className="text-sm text-gray-500">Services</dt>
                <dd className="text-2xl font-extrabold text-brand-800">{servicePages.length}</dd>
              </div>
              <div className="bg-white rounded-lg p-4 border">
                <dt className="text-sm text-gray-500">Trade Routes</dt>
                <dd className="text-2xl font-extrabold text-brand-800">{routePages.length}</dd>
              </div>
              <div className="bg-white rounded-lg p-4 border">
                <dt className="text-sm text-gray-500">Resources</dt>
                <dd className="text-2xl font-extrabold text-brand-800">{resourcePages.length}</dd>
              </div>
              <div className="bg-white rounded-lg p-4 border">
                <dt className="text-sm text-gray-500">Company</dt>
                <dd className="text-2xl font-extrabold text-brand-800">{companyPages.length}</dd>
              </div>
              <div className="bg-white rounded-lg p-4 border">
                <dt className="text-sm text-gray-500">Legal</dt>
                <dd className="text-2xl font-extrabold text-brand-800">{legalPages.length}</dd>
              </div>
            </dl>
          </div>
        </section>

        {/* ─── Services ─── */}
        <section aria-labelledby="sitemap-services-heading" className="py-10" data-section="services">
          <div className="container-carrgo">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-brand-100 rounded-lg flex items-center justify-center">
                <Ship className="w-5 h-5 text-brand-800" aria-hidden="true" />
              </div>
              <h2 id="sitemap-services-heading" className="text-2xl font-bold text-gray-900">Services</h2>
            </div>
            <p className="text-gray-600 mb-4">Complete freight forwarding services for UK, Northern Ireland, and Republic of Ireland importers.</p>
            <div className="bg-white rounded-xl border overflow-hidden">
              <PageTable pages={servicePages} />
            </div>
          </div>
        </section>

        {/* ─── Trade Routes ─── */}
        <section aria-labelledby="sitemap-routes-heading" className="py-10 bg-gray-50" data-section="routes">
          <div className="container-carrgo">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-brand-100 rounded-lg flex items-center justify-center">
                <Globe className="w-5 h-5 text-brand-800" aria-hidden="true" />
              </div>
              <h2 id="sitemap-routes-heading" className="text-2xl font-bold text-gray-900">Trade Routes</h2>
            </div>
            <p className="text-gray-600 mb-4">Shipping routes to the UK from major global markets with transit times and port information.</p>
            <div className="bg-white rounded-xl border overflow-hidden">
              <PageTable pages={routePages} />
            </div>
          </div>
        </section>

        {/* ─── Resources ─── */}
        <section aria-labelledby="sitemap-resources-heading" className="py-10" data-section="resources">
          <div className="container-carrgo">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-brand-100 rounded-lg flex items-center justify-center">
                <FileText className="w-5 h-5 text-brand-800" aria-hidden="true" />
              </div>
              <h2 id="sitemap-resources-heading" className="text-2xl font-bold text-gray-900">Resources</h2>
            </div>
            <p className="text-gray-600 mb-4">Guides, tools, and reference materials for UK importers and exporters.</p>
            <div className="bg-white rounded-xl border overflow-hidden">
              <PageTable pages={resourcePages} />
            </div>
          </div>
        </section>

        {/* ─── Company ─── */}
        <section aria-labelledby="sitemap-company-heading" className="py-10 bg-gray-50" data-section="company">
          <div className="container-carrgo">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-brand-100 rounded-lg flex items-center justify-center">
                <Building2 className="w-5 h-5 text-brand-800" aria-hidden="true" />
              </div>
              <h2 id="sitemap-company-heading" className="text-2xl font-bold text-gray-900">Company</h2>
            </div>
            <p className="text-gray-600 mb-4">Learn about Carrgo, our team, results, and how to get in touch.</p>
            <div className="bg-white rounded-xl border overflow-hidden">
              <PageTable pages={companyPages} />
            </div>
          </div>
        </section>

        {/* ─── Legal ─── */}
        <section aria-labelledby="sitemap-legal-heading" className="py-10" data-section="legal">
          <div className="container-carrgo">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 bg-brand-100 rounded-lg flex items-center justify-center">
                <FileText className="w-5 h-5 text-brand-800" aria-hidden="true" />
              </div>
              <h2 id="sitemap-legal-heading" className="text-2xl font-bold text-gray-900">Legal</h2>
            </div>
            <p className="text-gray-600 mb-4">Privacy policy, terms of service, and legal information.</p>
            <div className="bg-white rounded-xl border overflow-hidden">
              <PageTable pages={legalPages} />
            </div>
          </div>
        </section>

        {/* ─── XML Sitemap Link ─── */}
        <aside aria-label="XML sitemap information" className="py-10 bg-gray-50 border-t">
          <div className="container-carrgo">
            <div className="max-w-2xl mx-auto text-center">
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Looking for the XML Sitemap?</h3>
              <p className="text-gray-600 mb-4">
                This page is designed for human visitors. For search engines and AI crawlers, we also provide an XML sitemap and an <code className="bg-gray-200 px-1 py-0.5 rounded text-sm">llms.txt</code> file.
              </p>
              <div className="flex flex-wrap justify-center gap-3">
                <a
                  href="/sitemap.xml"
                  className="inline-flex items-center gap-2 bg-brand-800 text-white px-5 py-2.5 rounded-lg font-medium hover:bg-brand-700 transition-colors"
                >
                  <ExternalLink className="w-4 h-4" aria-hidden="true" />
                  XML Sitemap
                </a>
                <a
                  href="/llms.txt"
                  className="inline-flex items-center gap-2 bg-white text-brand-800 px-5 py-2.5 rounded-lg font-medium border border-brand-800 hover:bg-gray-50 transition-colors"
                >
                  <FileText className="w-4 h-4" aria-hidden="true" />
                  llms.txt
                </a>
              </div>
            </div>
          </div>
        </aside>
      </main>
    </>
  );
}
