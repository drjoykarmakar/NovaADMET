const predictions=[
 {id:"CMP-1042",endpoint:"hERG",value:"0.18",confidence:"High",domain:"In domain",note:"Low predicted risk"},
 {id:"CMP-1043",endpoint:"hERG",value:"0.67",confidence:"Medium",domain:"In domain",note:"Review cationic center"},
 {id:"CMP-1044",endpoint:"hERG",value:"0.81",confidence:"Low",domain:"Edge",note:"Acquire close analog data"},
];
export default function Home(){return <main>
<header><div><span className="eyebrow">ADMET PLATFORM</span><h1>Make liabilities visible before synthesis.</h1><p>Endpoint-specific predictions with uncertainty, applicability-domain evidence, model lineage, and human review.</p></div><button>New prediction batch</button></header>
<section className="stats"><article><b>4</b><span>Configured endpoints</span></article><article><b>92%</b><span>Predictions in domain</span></article><article><b>0.08</b><span>Calibration error</span></article><article><b>v0.1</b><span>Model release</span></article></section>
<section className="panel"><div className="panelHead"><div><h2>Lead optimization batch</h2><p>hERG risk · 3 compounds · model baseline-0.1.0</p></div><span className="status">Needs review</span></div>
<table><thead><tr><th>Compound</th><th>Endpoint</th><th>Risk probability</th><th>Confidence</th><th>Domain</th><th>Decision note</th></tr></thead><tbody>{predictions.map(p=><tr key={p.id}><td><b>{p.id}</b></td><td>{p.endpoint}</td><td><div className="risk"><span style={{width:`${Number(p.value)*100}%`}}></span></div>{p.value}</td><td>{p.confidence}</td><td>{p.domain}</td><td>{p.note}</td></tr>)}</tbody></table></section>
<section className="grid"><article><h3>Scientific guardrails</h3><p>No prediction is shown without a model version, interval, domain assessment, and warnings.</p></article><article><h3>Evidence, not magic</h3><p>Models support decisions; assay context and experimental confirmation remain authoritative.</p></article><article><h3>Private by design</h3><p>Tenant isolation, immutable audit events, and explicit controls for training-data use.</p></article></section>
</main>}
