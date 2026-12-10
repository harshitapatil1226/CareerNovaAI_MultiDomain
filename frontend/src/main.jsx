import React, {useState, useEffect} from "react";
import {createRoot} from "react-dom/client";
import "./styles.css";

const API = "https://career-nova-ai-backend-e1d7.onrender.com/api";
function App(){
  const [domains,setDomains] = useState([]);
  const [domainKey,setDomainKey] = useState(null);

  const [profile,setProfile] = useState({
    name:"", cgpa:"8.0", skills:[], interests:[]
  });
  const [result,setResult] = useState(null);
  const [roadmap,setRoadmap] = useState(null);
  const [recs,setRecs] = useState(null);
  const [resume,setResume] = useState(null);
  const [chat,setChat] = useState("");
  const [chatAnswer,setChatAnswer] = useState("");

  useEffect(()=>{
    fetch(`${API}/domains`).then(r=>r.json()).then(setDomains).catch(()=>setDomains([]));
  },[]);

  const domain = domains.find(d=>d.key===domainKey);

  function selectDomain(key){
    const d = domains.find(x=>x.key===key);
    setDomainKey(key);
    setProfile({name:"", cgpa:"8.0", skills:[], interests: d ? [d.interests[0]] : []});
    setResult(null); setRoadmap(null); setRecs(null); setChatAnswer("");
  }

  const toggleSkill = s => setProfile(p => ({
    ...p, skills:p.skills.includes(s) ? p.skills.filter(x=>x!==s) : [...p.skills,s]
  }));

  async function predict(){
    const res = await fetch(`${API}/predict`,{
      method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({...profile, domain:domainKey})
    });
    setResult(await res.json());
    setRoadmap(null); setRecs(null);
  }

  async function loadCareerData(career){
    const r1 = await fetch(`${API}/roadmap/${domainKey}/${encodeURIComponent(career)}`);
    const r2 = await fetch(`${API}/recommendations/${domainKey}/${encodeURIComponent(career)}`);
    setRoadmap(await r1.json());
    setRecs(await r2.json());
  }

  async function analyzeResume(){
    if(!resume) return;
    const fd = new FormData();
    fd.append("resume",resume);
    const res = await fetch(`${API}/resume/analyze`,{method:"POST",body:fd});
    const data = await res.json();
    setProfile(p => ({...p, skills:[...new Set([...p.skills,...(data.skills||[])])]}));
    const domainMsg = data.suggested_domain && data.suggested_domain !== domainKey
      ? ` Suggested domain: ${domains.find(d=>d.key===data.suggested_domain)?.label || data.suggested_domain}.`
      : "";
    alert(`Resume analyzed. Skills found: ${(data.skills||[]).join(", ") || "None"}.${domainMsg}`);
  }

  async function askAI(){
    const res = await fetch(`${API}/chat`,{
      method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({message:chat,profile:{...profile, domain:domainKey}})
    });
    const data = await res.json();
    setChatAnswer(data.answer);
  }

  return <div className="app">
    <header>
      <div>
        <div className="brand">🚀 Multi-Domain Career Nova AI</div>
        <p>Intelligent Career Guidance across 12 professional domains</p>
      </div>
      <div className="badge">AI • ML • NLP</div>
    </header>

    <main>
      <section className="hero">
        <h1>Find your career path with data-driven guidance.</h1>
        <p>Pick a domain, build your profile, and get a personalized career direction, roadmap, courses and job roles.</p>
      </section>

      {/* Step 0: Domain selection */}
      <section className="card">
        <h2>🌐 Step 1 — Choose your Domain</h2>
        <div className="chips">
          {domains.map(d=>
            <button key={d.key} className={domainKey===d.key ? "chip active" : "chip"}
              onClick={()=>selectDomain(d.key)}>{d.label}</button>
          )}
        </div>
        {!domains.length && <p className="info">Loading domains…</p>}
      </section>

      {domain && <>
      <section className="grid">
        <div className="card">
          <h2>👤 Step 2 — Your Profile ({domain.label})</h2>
          <label>Name</label>
          <input value={profile.name} onChange={e=>setProfile({...profile,name:e.target.value})} placeholder="Your name"/>
          <label>CGPA / Percentage (out of 10)</label>
          <input type="number" min="0" max="10" step="0.1" value={profile.cgpa}
            onChange={e=>setProfile({...profile,cgpa:e.target.value})}/>

          <label>Interest Area within {domain.label}</label>
          <select value={profile.interests[0] || ""} onChange={e=>setProfile({...profile,interests:[e.target.value]})}>
            {domain.interests.map(i=><option key={i}>{i}</option>)}
          </select>

          <label>Relevant Skills</label>
          <div className="chips">
            {domain.skills.map(s=><button key={s} className={profile.skills.includes(s)?"chip active":"chip"}
              onClick={()=>toggleSkill(s)}>{s}</button>)}
          </div>

          <button className="primary" onClick={predict}>🔍 Predict Career</button>
        </div>

        <div className="card">
          <h2>📄 Resume Analyzer</h2>
          <p>Upload a PDF resume — skills are matched across all 12 domains.</p>
          <input type="file" accept=".pdf" onChange={e=>setResume(e.target.files[0])}/>
          <button className="secondary" onClick={analyzeResume}>Analyze Resume</button>

          <div className="info">
            <b>Your selected/extracted skills</b>
            <p>{profile.skills.length ? profile.skills.join(" • ") : "No skills selected/extracted yet."}</p>
          </div>

          <h2>🤖 AI Career Assistant</h2>
          <textarea value={chat} onChange={e=>setChat(e.target.value)}
            placeholder="Example: What should I learn next?"/>
          <button className="secondary" onClick={askAI}>Ask Assistant</button>
          {chatAnswer && <div className="answer">{chatAnswer}</div>}
        </div>
      </section>

      {result && <section className="card results">
        <div className="resultHeader">
          <div>
            <span className="eyebrow">TOP CAREER MATCH · {domain.label}</span>
            <h2>{result.career}</h2>
            <p>Career readiness: <b>{result.skill_gap.readiness}%</b></p>
          </div>
          <div className="bigScore">{result.predictions[0].score}%</div>
        </div>

        <h3>Career Matches</h3>
        {result.predictions.map((p,i)=><div className="barRow" key={p.career}>
          <span>{i+1}. {p.career}</span><b>{p.score}%</b>
          <div className="bar"><i style={{width:`${p.score}%`}}/></div>
        </div>)}

        <div className="two">
          <div>
            <h3>✅ Your Skills</h3>
            {result.skill_gap.present.map(s=><span className="tag good" key={s}>{s}</span>)}
          </div>
          <div>
            <h3>❌ Skills to Improve</h3>
            {result.skill_gap.missing.map(s=><span className="tag bad" key={s}>{s}</span>)}
          </div>
        </div>

        <button className="primary" onClick={()=>loadCareerData(result.career)}>View Personalized Roadmap</button>
      </section>}

      {roadmap && <section className="card">
        <h2>🗺️ {roadmap.career} Roadmap</h2>
        <div className="roadmap">
          {roadmap.roadmap.map((r,i)=><div className="phase" key={r.phase}>
            <div className="phaseNo">{i+1}</div>
            <div><h3>{r.phase}</h3><p>{r.skills.join(" → ")}</p></div>
          </div>)}
        </div>

        {recs && <div className="two">
          <div><h3>📚 Recommended Learning</h3><ul>{recs.courses.map(x=><li key={x}>{x}</li>)}</ul></div>
          <div><h3>💼 Suitable Job Roles</h3><ul>{recs.jobs.map(x=><li key={x}>{x}</li>)}</ul></div>
        </div>}
      </section>}
      </>}
    </main>

    <footer>Multi-Domain Career Nova AI • Academic Project Prototype</footer>
  </div>
}

createRoot(document.getElementById("root")).render(<App/>);
