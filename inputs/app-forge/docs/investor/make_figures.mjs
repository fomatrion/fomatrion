import { createRequire } from 'node:module';
import { writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(process.env.ARTIFACT_NODE_MODULES, 'package.json'));
const sharp = require('sharp');
const ink = '#17191e', gray = '#545b67', line = '#d9dde4', pale = '#f2f4f7', purple = '#6A3BE4';
const esc = x => String(x).replaceAll('&','&amp;').replaceAll('<','&lt;');
const text = (x,y,s,size=24,color=ink,weight=400) => `<text x="${x}" y="${y}" font-family="Arial, sans-serif" font-size="${size}" font-weight="${weight}" fill="${color}">${esc(s)}</text>`;
const rect = (x,y,w,h,fill=pale,stroke=line) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="${fill}" stroke="${stroke}" stroke-width="2"/>`;
const arrow = (x1,y1,x2,y2) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${gray}" stroke-width="3" marker-end="url(#arrow)"/>`;
async function save(name,h,body) {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="${h}" viewBox="0 0 1500 ${h}"><rect width="1500" height="${h}" fill="white"/><defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="${gray}"/></marker></defs>${body}</svg>`;
  await writeFile(path.join(root,'assets',name+'.svg'),svg);
  await sharp(Buffer.from(svg)).png().toFile(path.join(root,'assets',name+'.png'));
}

let b = text(30,42,'App Forge platform and app packages',34,ink,700);
const apps=[['Graphics','Implemented prototype'],['Context','Planned integration'],['UIUX','Planned integration'],['Designs','Planned integration']];
apps.forEach(([a,s],i)=>{const x=30+i*370;b+=rect(x,85,340,115,i===0?'#eee8fb':pale)+text(x+22,130,a,30,ink,700)+text(x+22,167,s,21,gray);b+=arrow(x+170,200,x+170,246);});
b+=rect(30,255,1450,130,'#eee8fb','#b9a4e8')+text(60,302,'App Forge shell',30,ink,700)+text(60,345,'Installed apps  |  Shared providers  |  Skills  |  Context  |  Agent events',27);
b+=arrow(750,385,750,430)+rect(30,440,1450,105)+text(60,482,'Existing agent CLIs on the user computer',28,ink,700)+text(60,520,'Claude Code     Codex     OpenCode     Pi',25,gray);
b+=text(30,595,'The desktop stores app state. AI calls may send selected content to external providers.',23,gray);
await save('platform-architecture',625,b);

b=text(30,42,'An explicit US market sizing scenario',34,ink,700);
const m=[['TAM','2,191,000 potential seats','$525.84M per year','Selected US creative and software occupations'],['SAM','131,460 eligible seats','$31.55M per year','TAM × 15% platform fit × 40% workflow fit'],['SOM','1,500 paying seats','$0.36M exit ARR','Illustrative 36 month target, 1.14% of SAM']];
m.forEach(([a,n,v,s],i)=>{const y=85+i*140;b+=rect(30,y,1450,115,i===2?'#eee8fb':pale)+text(55,y+46,a,30,i===2?purple:ink,700)+text(195,y+44,n,31,ink,700)+text(1005,y+44,v,29,ink,700)+text(195,y+86,s,23,gray);});
b+=text(30,548,'All values use $240 per paid seat per year. Boxes are not drawn to scale.',23,gray);
await save('market-sizing',580,b);

b=text(30,42,'Subscription economics depend on repeat use',34,ink,700)+text(30,85,'Illustrative gross profit LTV at $20 per month and 82.5% gross margin',25,gray);
const vals=[[.03,550],[.04,412.5],[.06,275],[.08,206.25]];
vals.forEach(([c,v],i)=>{const y=135+i*90;b+=text(30,y+35,`${Math.round(c*100)}% monthly churn`,25)+`<rect x="340" y="${y}" width="${v*1.6}" height="50" fill="${i===1?purple:'#8d96a6'}" rx="4"/>`+text(365+v*1.6,y+35,'$'+v.toFixed(v%1?2:0),25,ink,700);});
b+=text(30,535,'LTV = monthly gross profit ÷ monthly churn. This simple model excludes discounting.',22,gray);
await save('economics-sensitivity',565,b);

b=text(30,42,'Acquisition required for 1,500 active paid seats',34,ink,700);
const fs=[['60,000','Qualified visits'],['6,000','Activated trials'],['2,400','New paid seats'],['1,500','Active paid seats']];
fs.forEach(([n,l],i)=>{const x=30+i*375;b+=rect(x,95,315,140,i===3?'#eee8fb':pale)+text(x+25,151,n,43,ink,700)+text(x+25,196,l,23,gray);if(i<3)b+=arrow(x+320,165,x+365,165);});
b+=text(35,290,'10% activate',24,gray)+text(410,290,'40% become paid',24,gray)+text(785,290,'62.5% remain active',24,gray);
b+=text(30,350,'Cumulative 36 month planning funnel. Retention is a blended cohort assumption.',23,gray);
await save('acquisition-funnel',385,b);

b=text(30,42,'CEO operating agenda for the first 90 days',34,ink,700);
const ts=[['Days 1 to 30','Choose the customer','20 interviews','10 observed task sessions'],['Days 31 to 60','Run a paid pilot','10 design partners','5 paid commitments'],['Days 61 to 90','Decide what to scale','30 to 50 activated pilots','Retention and launch decision']];
ts.forEach(([d,t,a,c],i)=>{const x=30+i*500;b+=rect(x,90,460,225,i===2?'#eee8fb':pale)+text(x+24,133,d,25,gray,700)+text(x+24,181,t,30,ink,700)+text(x+24,232,a,24)+text(x+24,274,c,23,gray);});
await save('ceo-agenda',350,b);
console.log('Created five SVG and PNG figures');
