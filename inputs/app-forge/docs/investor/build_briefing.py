"""Build the App Forge briefing with python-docx from the managed artifact runtime."""
from pathlib import Path
import json
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT = Path(__file__).resolve().parent
doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.top_margin = Inches(.65)
s.bottom_margin = Inches(.65)
s.left_margin = s.right_margin = Inches(.75)
s.header_distance = s.footer_distance = Inches(.28)

for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Heading 3', 'Caption']:
    st = doc.styles[name]
    st.font.name = 'Arial'
    st.font.color.rgb = RGBColor(0, 0, 0)
    st.paragraph_format.space_after = Pt(7)
for st in doc.styles:
    for border in st.element.xpath('./w:pPr/w:pBdr'):
        border.getparent().remove(border)
normal = doc.styles['Normal']
normal.font.size = Pt(10.5)
normal.paragraph_format.line_spacing = 1.12
normal.paragraph_format.widow_control = True
for name, size in [('Title', 34), ('Subtitle', 15), ('Heading 1', 23), ('Heading 2', 13), ('Heading 3', 11)]:
    doc.styles[name].font.size = Pt(size)
    doc.styles[name].font.bold = name != 'Subtitle'
    doc.styles[name].paragraph_format.space_before = Pt(11 if name != 'Title' else 0)
    doc.styles[name].paragraph_format.keep_with_next = True
doc.styles['Caption'].font.size = Pt(8.4)
doc.styles['Caption'].font.italic = False
doc.styles['Caption'].font.bold = False
doc.styles['Caption'].paragraph_format.space_after = Pt(9)

footer = s.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = footer.add_run('App Forge  |  13 November 2026  |  ')
r.font.name = 'Arial'; r.font.size = Pt(8)
field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE')
footer._p.append(field)

doc.core_properties.title = 'App Forge Product and Investment Briefing'
doc.core_properties.subject = 'Prototype and preseed opportunity for an investor and prospective CEO'
doc.core_properties.author = 'App Forge'
doc.core_properties.keywords = 'App Forge, prototype, preseed, product, CEO, investor'

def p(txt='', style=None):
    out = doc.add_paragraph(style=style)
    for i, bit in enumerate(re.split(r'\*\*(.*?)\*\*', txt)):
        r = out.add_run(bit)
        if i % 2: r.bold = True
    return out

def h(txt): return p(txt, 'Heading 2')

def page(n, title):
    if n > 1: doc.add_page_break()
    kicker = p(f'{n:02d}  APP FORGE')
    kicker.paragraph_format.space_after = Pt(5)
    kicker.runs[0].font.size = Pt(9)
    kicker.runs[0].bold = True
    p(title, 'Heading 1')

def fig(name, caption, width=7):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_before = Pt(4)
    par.paragraph_format.space_after = Pt(4)
    par.paragraph_format.keep_with_next = True
    shape = par.add_run().add_picture(str(ROOT/'assets'/name), width=Inches(width))
    shape._inline.docPr.set('descr', caption)
    p(caption, 'Caption')

def table(headers, rows, widths):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i,w in enumerate(widths):
        t.columns[i].width = Inches(w)
    pr = t._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        x = OxmlElement('w:'+edge)
        for k,v in [('val','single'),('sz','5'),('color','D9D9D9')]: x.set(qn('w:'+k),v)
        borders.append(x)
    pr.append(borders)
    repeat = OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(repeat)
    for idx, rowdata in enumerate([headers]+rows):
        cells = t.rows[0].cells if idx == 0 else t.add_row().cells
        for j,txt in enumerate(rowdata):
            cell = cells[j]; cell.width = Inches(widths[j])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cp = cell._tc.get_or_add_tcPr()
            margins = OxmlElement('w:tcMar')
            for k,v in [('top','95'),('bottom','95'),('left','115'),('right','115')]:
                e=OxmlElement('w:'+k); e.set(qn('w:w'),v); e.set(qn('w:type'),'dxa'); margins.append(e)
            cp.append(margins)
            shade = OxmlElement('w:shd'); shade.set(qn('w:fill'),'303641' if idx==0 else ('F2F4F7' if idx%2==0 else 'FFFFFF')); cp.append(shade)
            par=cell.paragraphs[0]; par.paragraph_format.space_after=Pt(0); par.paragraph_format.line_spacing=1.08
            if idx > 0 and re.fullmatch(r'\$?[\d,.]+%?', str(txt)):
                par.alignment=WD_ALIGN_PARAGRAPH.RIGHT
            elif idx > 0 and re.fullmatch(r'\d+ months', str(txt)):
                par.alignment=WD_ALIGN_PARAGRAPH.CENTER
            rr=par.add_run(str(txt)); rr.font.name='Arial'; rr.font.size=Pt(9.3)
            if idx==0: rr.bold=True; rr.font.color.rgb=RGBColor(255,255,255)
        no_split=OxmlElement('w:cantSplit'); t.rows[idx]._tr.get_or_add_trPr().append(no_split)
    p('').paragraph_format.space_after=Pt(0)
    return t

def link(par, label, url):
    hl=OxmlElement('w:hyperlink'); hl.set(qn('r:id'),par.part.relate_to(url,RT.HYPERLINK,is_external=True))
    rr=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
    color=OxmlElement('w:color');color.set(qn('w:val'),'314A70');rp.append(color)
    size=OxmlElement('w:sz');size.set(qn('w:val'),'18');rp.append(size)
    rr.append(rp);tt=OxmlElement('w:t');tt.text=label;rr.append(tt);hl.append(rr);par._p.append(hl)

# 1
page(1, 'Product and Investment Briefing')
p('App Forge', 'Title')
p('Prototype and preseed opportunity', 'Subtitle')
p('Prepared for an investor and a prospective CEO\n13 November 2026')
p('App Forge is a desktop platform for installing productivity apps and using them with shared AI providers, skills, and context. Its first implemented app is Graphics. The opportunity is to turn this technical foundation into a focused, paid workflow for people who already use AI in their work. [P1–P5]')
fig('app-store-prototype.png', 'Figure 1  Archived App Store browser preview. The catalogue illustrates the intended app range. Context, Wireframes, and Designs are planned App Forge integrations; their cards do not establish availability. [P6]',6.7)
p('**The decision:** whether to fund and lead the customer validation and launch work required to make this prototype an operating business. Product strategy, pricing, market sizing, budgets, and targets below are proposals for that discussion.')

# 2
page(2, 'The investment case')
p('**The central hypothesis is that people will pay for useful apps that share their AI setup.** App Forge can reduce repeated configuration and let users move between specialized tools while retaining their preferred provider and working context. The prototype establishes parts of the mechanism; customer demand remains the next proof. [P1–P3]')
h('The customer problem to validate')
p('An independent software builder or small agency may use one tool to collect requirements, another to explore a product, and another to produce graphics. AI instructions and context often need to be supplied again. App Forge proposes a common home for those settings, with direct editing inside each app. These are customer hypotheses to test in interviews and observed work sessions.')
h('A focused first customer')
p('The recommended first segment is **Mac based independent builders and small digital agencies already comfortable with agent command line tools or CLIs**. Their familiarity may reduce onboarding friction, and their work spans several potential app workflows. The economic buyer is initially the individual or agency owner. This segment and the US sizing lens are proposed starting choices, not declared company commitments.')
table(['Why this could work','What would establish it'],[
['Shared setup solves recurring friction','Users complete a real job and return without founder assistance.'],
['Specialized apps add value beyond a generic chat','A task takes less time or needs fewer corrections than the user’s current workflow.'],
['The shell creates a reason to stay','The same user adopts a second useful app and reuses settings across both.'],
['An external CEO can build the business','The founder and CEO agree authority, ownership, resources, and measurable launch outcomes.']
],[2.65,4.35])
h('What the investment would buy')
p('Preseed capital would fund the conversion from a developer operated prototype to a reliable paid pilot: a supported installation path, provider onboarding, a narrow app workflow, customer discovery, and retention evidence. Marketplace expansion should follow demonstrated demand.')
p('**Commercial baseline:** prototype stage. Revenue, paying customers, retention, funding terms, and a staffed operating plan are items for management to establish. No forecast in this briefing represents existing traction.')

# 3
page(3, 'How the product works')
fig('platform-architecture.png','Figure 2  Current platform architecture and planned app integrations. Labels distinguish the Graphics prototype from apps awaiting integration. Based on repository architecture and decisions. [P1–P4]')
h('The intended user experience')
p('A user installs App Forge, connects an available AI provider, and adds relevant skills and context. They install an app from the catalogue and open it from the left panel. Inside an app, they can work directly and ask an agent to help. Each app asks the shell for the shared configuration. [P1–P3]')
p('In Graphics, a user opens or creates an editable document, asks for a change, reviews the result on the canvas, and saves the work. The current package combines a backend process and a web based editor inside the desktop shell. The same shell can host later app packages without rebuilding itself. [P1, P4]')
h('Where App Forge can capture value')
p('The shell is the common entry point for app discovery, installation, configuration, and agent execution. A successful business could monetize the app experience, ongoing updates, and later team administration. Owning this entry point creates an opportunity, but it does not establish pricing power or a distribution advantage.')
p('**Data boundary:** local installation and local state do not mean all work stays on the device. Selected content can reach external AI services. Provider terms, permissions, storage, and the user’s authorization must be made understandable before launch. [P1, P3]')

# 4
page(4, 'What exists today')
fig('graphics-prototype.png','Figure 3  Archived Graphics editor review image showing a sample layered logo. This is prototype evidence, not a customer endorsement or a production release. [P7]',6.6)
table(['Area','Prototype evidence','Work before a dependable launch'],[
['Shell and packages','Desktop shell, app installation, SDK and agent bridge are implemented.','Public release packaging, supported onboarding, update and recovery paths.'],
['AI settings','Provider, skills and context libraries are shared. Four CLI drivers have recorded proofs.','Approval interactions, provider compatibility, normalized usage and support.'],
['Graphics','Rust port and file compatibility proofs are recorded.','Desktop acceptance, performance, clipboard and platform specific gaps.'],
['Other apps','Context, Wireframes and Designs are in the planned app range.','Separate integrations and end to end customer validation.']
],[1.05,2.8,3.15])
p('**Readiness:** a substantial technical prototype with recorded local proofs. macOS is the evidenced desktop path. Commercial billing, enterprise administration, a third party publisher business, and cross platform acceptance should be treated as future work. [P1–P5]')
p('Graphics saves projects as .opng archives containing a layered PNG and related state. Its PNG representation can carry editable information; metadata may be stripped by other software. File portability requires explicit compatibility tests. [P1, P4]')

# 5
page(5, 'The proposed value proposition')
p('**Proposed positioning:** App Forge is a desktop home for specialized productivity apps that share the AI tools and working context a user already chooses. This describes the platform opportunity without claiming that the whole planned catalogue is ready.')
table(['Candidate advantage','User value','Evidence and validation'],[
['Configure once across apps','Less repeated provider, skills and context setup.','Implemented shared libraries; the time saved and cross app use need measurement. [P1–P3]'],
['Human and agent work in the same tool','Users can inspect and refine editable work.','Graphics has direct editing and an agent tool bridge; task quality needs user tests. [P4]'],
['Choice of installed agent provider','Users can keep a familiar AI workflow.','Four CLI drivers are implemented; compatibility is ongoing work. [P1, P3]'],
['Adopt tools incrementally','Users install the apps relevant to their job.','Package architecture supports this; a paid catalogue and broader app supply remain to be built. [P1–P2]']
],[1.65,2.0,3.35])
h('The strongest initial promise')
p('Start by proving one paid outcome: for example, an AI assisted graphics revision workflow for a small agency, with editable files and consistent instructions. Graphics is the available vehicle for that pilot. Choose the outcome from observed customer demand before investing heavily in a broader creative suite.')
h('Differentiation that must be earned')
p('Provider choice, editable canvases, and local tools already exist elsewhere. Raycast supports multiple models and bring your own API key or BYOK. pen.dev supports manual and agent editing, existing subscriptions, the Model Context Protocol or MCP, and an open JSON format. App Forge must prove a better combination of workflow quality and shared setup. [W6, W13]')
p('Potential defensibility would come from trusted app distribution, reliable app contracts, maintained workflow skills, and customer habits across several apps. These advantages depend on adoption. The present prototype has no evidenced marketplace network effect.')

# 6
page(6, 'The competitive landscape')
p('Customers will compare App Forge with tools they already use, including free products. The table identifies substitutes and strategic analogues; it does not imply identical product scope.')
table(['Comparable','Existing strength','Implication for App Forge'],[
['Setapp','Desktop app discovery and a subscription bundle. Mac membership lists $14.99 monthly before tax. [W5]','App distribution and bundling are established models. Shared agent configuration needs to create extra value.'],
['Raycast','Desktop launcher, extensions, AI and multiple models. Pro starts at $8 monthly; BYOK is supported. [W6]','A close platform analogue. Compete on complete app workflows and shared configuration, measured in use.'],
['Canva and Affinity','A connected creative suite; professional Affinity vector, photo and layout tools are free. [W1–W2]','A low priced graphics editor alone faces a difficult comparison. Show value from agent assisted work.'],
['Figma','Collaborative design, prototyping and an expanding AI product range. [W3–W4]','App Forge should target a specific workflow rather than promise broad design platform replacement.'],
['pen.dev','Editable agent canvas, provider connections, MCP and an open file format. [W13]','Several proposed differentiators already overlap. Demonstrate a reason to use a multi app shell.'],
['Notion','Workspace and knowledge platform expanding through AI. [W8]','An adjacent destination for context oriented work. Avoid assuming users want another knowledge store.'],
['Lovable','Creates software through a hosted software creation platform. [W9]','An adjacent route to the same job outcome, even though App Forge installs existing tools.']
],[1.15,2.9,2.95])
h('What current market evidence says')
p('Canva reported 260 million monthly users and $3.5 billion in revenue in its 2025 review. Figma reported Q3 2026 revenue of $391.4 million and 43% year over year growth. These demonstrate substantial demand in adjacent categories; they do not measure demand for App Forge. [W1, W3]')
p('**Commercial consequence:** the launch needs a specific recurring job, a visible improvement, and a reason to return. A feature checklist or an AI label will provide limited protection against these alternatives.')

# 7
page(7, 'Market size and assumptions')
fig('market-sizing.png','Figure 4  Bottom up US planning model. BLS supplies the occupation counts; price, eligibility filters, and capture are assumptions. TAM means total addressable market, SAM serviceable available market, and SOM serviceable obtainable market. ARR is annual recurring revenue. [W10]')
table(['US occupation in 2025','Employment'],[
['Software developers','1,717,800'],['Web developers','87,400'],['Web and digital interface designers','132,700'],['Graphic designers','253,100'],['Total selected occupational positions','2,191,000']
],[5.1,1.9])
p('The model multiplies these separate BLS line items by an assumed $20 monthly subscription. It is an **occupation based opportunity ceiling**, not a measured buyer count. Employment positions are a proxy for seats; purchasing authority, multiple jobs, existing software, and willingness to pay can reduce the addressable population. [W10]')
p('SAM applies an assumed 15% fit for a supported Mac based launch and 40% fit for the selected AI workflow. Neither percentage is observed App Forge demand or measured Mac market share. A low case of 10% × 30% gives 65,730 seats and $15.78M annually. A high case of 20% × 50% gives 219,100 seats and $52.58M annually.')
p('**Sizing limits:** this lens excludes non US demand and wider back office categories. It includes several occupations beyond the first customer segment. Validate the filters before using the figures in fundraising. The $31.55M base SAM supports an initial niche; a larger outcome needs proven expansion into other platforms, workflows, or countries.')

# 8
page(8, 'Potential business models')
p('**Recommended experiment:** a paid app membership with the user supplying an existing AI provider account. Keep provider charges separate and make that total cost clear. This reduces exposure to unbounded inference spend while testing whether the apps themselves create value. Provider permissions and commercial terms still need review before a launch. [P1, P3]')
table(['Model','Illustrative test','Tradeoff and timing'],[
['App membership','Test $12, $20 and $30 per active seat per month.','Best initial recurring revenue experiment. Offer only features and apps actually available.'],
['Per app purchase or subscription','Test $79 to $149 for a major version, or $8 to $15 monthly.','May suit desktop buyers. Update obligations, renewal and recurring cash flow need careful design.'],
['Team plan','Later test $30 to $50 per seat monthly.','Requires shared libraries, account administration and governance before charging a team premium.'],
['Marketplace commission','Later test a 15% to 25% fee on third party app sales.','Needs publishers, payments, entitlements, reviews and support rules. Revenue depends on gross merchandise value, or GMV, sold through the marketplace.'],
['Managed AI add on','Sell capped credits or metered usage only after cost measurement.','Simplifies onboarding, but adds inference exposure and billing complexity.'],
['Paid onboarding or workflow services','Fixed pilot or agency onboarding fees.','Useful for learning and early cash. Report services separately from subscription revenue.']
],[1.45,2.1,3.45])
h('Pricing tests before a public commitment')
p('Run the same real task with qualified users, show the full cost including their AI account, and request a paid pilot or deposit at an explicit price. Separate interest from an actual payment. Compare willingness to pay with task frequency and the cost of the current alternative.')
p('At $20 monthly, the application costs $240 per year before AI usage and taxes. Against Setapp at $14.99 monthly and Raycast Pro starting at $8, App Forge must justify an incremental purchase through outcomes. Free Affinity makes a generic editing value proposition particularly difficult. [W2, W5–W6]')
p('The pricing tests are analyst proposals. No App Forge list price, free tier, publisher commission, or licensing policy is established by this briefing.')

# 9
page(9, 'Revenue and unit economics')
table(['36 month exit scenario','Paid seats','Exit ARR','Share of base SAM'],[
['Lower capture','500','$120,000','0.38%'],['Base planning case','1,500','$360,000','1.14%'],['Higher capture','4,000','$960,000','3.04%']
],[2.3,1.1,1.6,2.0])
p('All three use $240 annual revenue per paid seat. ARR is annual recurring revenue at the exit run rate, not cumulative recognized revenue or a forecast. These cases exclude marketplace, services, and AI credit sales.')
fig('economics-sensitivity.png','Figure 5  Churn sensitivity using illustrative subscription inputs. LTV means lifetime gross profit per customer. The simple calculation assumes constant churn and no expansion revenue; it is not measured App Forge performance.',6.8)
p('**Base unit model:** $20 monthly revenue less $3.50 variable costs produces $16.50 monthly gross profit and 82.5% gross margin. Variable costs provision for payments, distribution, and support; provider inference is paid by the user. At an assumed $120 fully loaded customer acquisition cost or CAC, payback is 7.3 months and LTV to CAC is 3.44× at 4% monthly churn.')
p('At $35,000 monthly fixed operating costs, break even requires about 2,122 paid seats at that contribution. The 1,500 seat case produces $24,750 monthly gross profit and a $10,250 monthly operating shortfall before tax and other items. Small recurring revenue does not automatically fund a team.')

# 10
page(10, 'A route to the first paying users')
p('Begin with founder and CEO led recruitment among independent builders and small agencies. Use narrow task demonstrations, agency communities, workflow specialists, and targeted referrals. Paid advertising should follow evidence that activated users return and pay.')
fig('acquisition-funnel.png','Figure 6  Illustrative cumulative acquisition requirement over 36 months. All conversions are hypotheses. The 62.5% retained share is a blended cohort assumption, not a 36 month retention rate for one cohort.')
p('The base case needs 2,400 gross paid signups to leave 1,500 active paid seats after assumed attrition. A real forecast must model monthly acquisition cohorts and churn; the blended retention figure cannot be substituted for measured monthly retention. At $120 CAC, 2,400 paid signups imply $288,000 of acquisition resources over the period, including attributable labor.')
h('What to measure in the pilot')
table(['Measure','Proposed decision threshold'],[
['Activation','At least 70% of qualified pilot users complete the chosen task within 30 minutes, with assistance recorded.'],
['Time or quality advantage','A paired comparison shows a median 25% time reduction without worse output quality.'],
['Repeat use','At least 40% of activated users repeat the target workflow in week four.'],
['Payment','At least 5 of 10 design partners pay or make a clearly defined paid commitment.'],
['Platform value','When a second app is ready, at least 25% of active pilot users reuse settings across both.']
],[1.5,5.5])
p('These are proposed pilot thresholds, not industry benchmarks. Small samples are directional. Record cohort sizes, user roles, assisted setup, refunds, and reasons for abandonment. If task success is high but return use is low, reassess the recurring job before expanding the catalogue.')

# 11
page(11, 'Comparable financing and valuation context')
p('Selected disclosed events show the scale of adjacent businesses and investor interest. They are historical reference points, not current valuations for every company or a pricing formula for App Forge.')
table(['Company and event','Disclosed amount or operating evidence','Relevance and limit'],[
['Raycast\n25 September 2024','Raised $30M in Series B financing. Its announcement did not disclose a valuation. [W7]','Desktop productivity platform analogue. Capital raised is not company value.'],
['Notion\n26 January 2026','Announced a $270M employee tender at an $11B valuation. [W8]','Secondary liquidity in an established workspace business; proceeds were for selling employees.'],
['Lovable\n12 August 2026','Raised $400M in Series C financing at a stated $13.3B valuation. [W9]','AI software creation demand and financing context. Its growth, scope and stage differ substantially.'],
['Figma\n4 November 2026','Q3 revenue $391.4M, 80% GAAP gross margin and $119.2M GAAP operating loss. [W3]','A scale and economics reference. These results are not an equity valuation.'],
['Canva\n2025 review','Reported 260M monthly users and $3.5B revenue. [W1]','An adoption and creative suite reference. No valuation is inferred from these figures.']
],[1.4,2.9,2.7])
h('How App Forge should be discussed at preseed')
p('The relevant negotiation is the capital required to reach credible customer evidence, the team that will execute, and the ownership offered for that risk. With a prototype, there is no defensible revenue multiple to apply to current App Forge operations. A benchmark should be matched to jurisdiction, stage, round size and instrument.')
p('Carta reported that 93% of preseed rounds in its Q2 2026 sample used simple agreements for future equity or SAFEs. Its companion report counted $3.19B across more than 11,500 preseed instruments, with a $276,000 average instrument size. An instrument is not necessarily an entire company round, and the US Carta sample is not a universal market benchmark. [W11–W12]')
p('A SAFE valuation cap is a conversion term, distinct from a priced equity valuation. Proposed caps on the next page are dilution examples only. Final terms depend on the entity, capitalization, jurisdiction and instrument.')

# 12
page(12, 'Capital needs and milestone funding')
p('**The raise should buy an evidence milestone:** a launchable product with retained paying users and a credible operating owner. The following cash plans assume no revenue offsets, include paid operating labor, and require a location specific hiring budget. They are planning choices, not a fundraising ask.')
table(['Planning option','Monthly fixed burn','Operating period','Setup plus reserve','Cash envelope'],[
['Lean validation','$20,000','15 months','$100,000','$400,000'],
['Base operating plan','$35,000','18 months','$170,000','$800,000'],
['Broader launch','$60,000','18 months','$270,000','$1,350,000']
],[1.6,1.3,1.3,1.45,1.35])
p('The base envelope comprises $630,000 operating spend, $50,000 one time launch and setup work, and $120,000 reserve. A possible monthly split is $23,000 product and engineering, $7,000 CEO and commercial operations, and $5,000 tooling, support, administration and customer experiments. Validate compensation, taxes, benefits, and actual delivery capacity before adopting it.')
h('Illustrative ownership tradeoffs')
table(['Post money SAFE cap','Illustrative investment','Cap basis ownership'],[
['$4,000,000','$800,000','20.0%'],['$6,000,000','$800,000','13.3%'],['$8,000,000','$800,000','10.0%'],['$10,000,000','$800,000','8.0%']
],[2.7,2.1,2.2])
p('The simplified calculation is investment divided by post money cap, assuming cap based conversion. It excludes subsequent priced round dilution, option pool changes, other instruments and contractual differences. These caps are arithmetic examples and do not represent an App Forge valuation recommendation.')
h('Milestones for deploying capital')
p('First establish the CEO mandate, ownership of the prototype, and one target customer. Then complete a paid pilot and supported release. Further catalogue investment should depend on repeat use and evidence that shared settings matter. Review runway monthly and reset scope if the pilot fails the agreed thresholds.')

# 13
page(13, 'The incoming CEO mandate')
p('The CEO’s job is to establish a repeatable business around the prototype. The role needs authority over customer selection, commercial priorities, launch operations and hiring within an agreed budget. The founder and CEO should define technical ownership and product decision rights before committing to a launch.')
fig('ceo-agenda.png','Figure 7  Proposed first 90 days. Counts are operating targets for discussion and depend on recruitment capacity and product readiness.')
h('Days 1 to 30')
p('Observe how the target users work, choose one recurring task, and measure the current baseline. Review the prototype with engineering, inventory critical launch gaps, and establish an installation and support owner. Agree the entity, IP arrangements, CEO compensation and equity principles, and a weekly decision rhythm.')
h('Days 31 to 60')
p('Recruit ten design partners and secure at least five paid commitments. Run paired task tests, capture setup time and failure modes, and decide what users actually value. Complete the minimum launch work needed for that pilot, including understandable provider consent and reliable save and recovery behavior.')
h('Days 61 to 90')
p('Review 30 to 50 activated pilot users where recruitment permits, cohort retention, refunds, support load and pricing results. Decide whether to proceed, narrow the offer or stop the current approach. Present an operating budget, app sequencing, financing plan and accountable owners for the next six months.')
h('Decisions reserved for founder and investor agreement')
p('Confirm whether the CEO is a cofounder or executive hire; equity and vesting; board and spending authority; rights to the app shell and included app packages; the relationship with OfficePress; and what constitutes an acceptable launch. This briefing covers App Forge and does not assume ownership of the wider OfficePress business.')

# 14
page(14, 'Risks and investment diligence')
table(['Risk','Why it matters','Evidence or action needed'],[
['Weak recurring demand','Users may admire the prototype without paying or returning.','Observe real tasks, run paid pilots and measure retention before scaling acquisition.'],
['Powerful substitutes','Free editors and established AI platforms already overlap.','Use direct task comparisons and win or loss interviews. [W2, W6, W13]'],
['Provider dependence','CLI versions, accounts, permissions and cost reporting vary.','Publish supported combinations, test updates, clarify commercial terms and account boundaries. [P3]'],
['Package trust and data exposure','Installed backends run locally; signatures alone do not provide isolation.','Review permission enforcement, app origins, signing operations and external data flows. [P1–P3]'],
['Launch reliability','Local proofs do not establish smooth installation, upgrades or recovery.','Validate signed distribution, app updates, file recovery and support on the chosen platform. [P1–P5]'],
['Scope and operating capacity','A broad catalogue could exhaust time and cash before demand is proven.','Appoint accountable owners and make app expansion conditional on pilot evidence.'],
['Ownership and dependency rights','The platform integrates app code and third party components.','Confirm assignment or licensing, dependency obligations, brand rights and publisher agreements.']
],[1.35,2.45,3.2])
h('What an investor should inspect')
p('Review a live demonstration from a fresh supported installation, a complete file save and reopen, and an agent task that the user can inspect. Request the product gap list, paid pilot records, source ownership and licensing inventory, operating budget, cap table, and founder and CEO agreement. Distinguish recorded engineering proofs from customer acceptance.')
h('The next investment decision')
p('The strongest next step is a bounded validation and launch program led by an accountable CEO. Advance when customers complete a recurring task, pay for it, and return without disproportionate support. If App Forge cannot show this, revise the target workflow or business model before funding more apps.')
p('A platform thesis becomes stronger when customers adopt a second app because the shared environment helps them. That is a future evidence milestone; the current case rests on a prototype and a testable commercial hypothesis.')

# 15 and 16
sources=json.loads((ROOT/'research'/'sources.json').read_text())
for pn, subset in [(15,sources['web_sources'][:7]),(16,sources['web_sources'][7:])]:
    page(pn, 'Sources and evidence' if pn==15 else 'Sources and model notes')
    p('Web research checked 13 November 2026. Published dates and metric periods are retained. Company claims are attributed to the company. Prices may vary by billing period, region and tax treatment.')
    for source in subset:
        par=p(f"**[{source['id']}] {source['publisher']}  {source['title']}**")
        par.paragraph_format.space_after=Pt(2)
        par=p(source['date']+'. '+source['supports']+'.')
        par.paragraph_format.space_after=Pt(2)
        par=p();link(par,source['url'],source['url']);par.paragraph_format.space_after=Pt(10)
    if pn==15:
        h('Project evidence')
        p('Repository snapshot reviewed 13 November 2026. [P1] README.md. [P2] .agents/context/app-forge.md. [P3] .agents/specs/00003-agent-runtime/decisions.md. [P4] .agents/specs/00004-graphics-port/decisions.md. [P5] .agents/specs/00004-graphics-port/status.md. [P6] .agents/specs/00001-app-shell/evidence/store-light.png. [P7] .agents/specs/00004-graphics-port/evidence/p05-editor-shoppable.png.')
        p('The review uses recorded prototype evidence; it is not an independent release acceptance or security audit. App Forge integration status takes precedence over the existence of separate source apps.')
    else:
        h('Model conventions')
        p('All currency is USD. Markets use annual potential subscription spend; SOM and revenue cases use exit ARR. No market research source supplies the $20 price, platform filters, conversion assumptions, churn, CAC, budgets, or valuation cap examples. These are explicit analyst planning inputs, not established company results.')
        p('BLS employment is reported in thousands and converted to whole positions. Separate occupational line items are summed once. No broad occupational summary is added. Filters and acquisition cohorts need replacement with observed customer data before a financing forecast is adopted.')

output=ROOT/'app-forge-product-investment-briefing.docx'
doc.save(output)
print(output)
print('Paragraphs:',len(doc.paragraphs),'Tables:',len(doc.tables),'Images:',len(doc.inline_shapes))
