import { useState, useEffect, useRef } from "react";

const API = "http://localhost:8000";

const CSS = `
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Bebas+Neue&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#f0ede8; --bg2:#e8e4de; --bg3:#ddd9d2;
  --surface:#ffffff; --border:#d0cbc3; --border2:#c4bfb8;
  --text:#1a1814; --text2:#4a4640; --text3:#7a756f;
  --amber:#b45309; --amber-light:#fef3c7; --amber-border:#fcd34d;
  --red:#b91c1c; --green:#065f46; --green-light:#ecfdf5;
  --green-border:#6ee7b7; --blue:#1e3a8a; --blue-light:#eff6ff;
}
body{background:var(--bg);font-family:"DM Mono",monospace;color:var(--text);overflow:hidden}
::-webkit-scrollbar{width:4px}
::-webkit-scrollbar-track{background:var(--bg2)}
::-webkit-scrollbar-thumb{background:var(--border2)}
textarea:focus{outline:none;border-color:var(--amber)!important}
@keyframes ticker{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:0.5}}
@keyframes fadeIn{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:translateY(0)}}
`;

const EXAMPLES = [
  "ERCO, resource adequacy failure, extreme heat, 13000 MW deviation, 8 hours duration",
  "PJM, load shedding near-miss, demand spike, 9000 MW deviation, 4 hours",
  "CISO, rolling blackout risk, extreme heat, 11000 MW deviation, 6 hours",
  "MISO, fuel supply failure, cold weather, 7000 MW deviation, 12 hours",
];

function Ticker({ stats }) {
  const items = stats
    ? [`TOTAL RECORDS: ${stats.total}`, `NERC-VERIFIED: ${stats.nerc}`,
       `UNIMPLEMENTED FIXES: ${stats.fixes}`, `CRITICAL EVENTS: ${stats.critical}`,
       `DATASET: ${stats.date_min} → ${stats.date_max}`]
    : ["GRIDTRACE LOADING..."];
  const doubled = [...items, ...items];
  return (
    <div style={{background:"var(--amber)",padding:"5px 0",overflow:"hidden",whiteSpace:"nowrap",flexShrink:0}}>
      <div style={{display:"inline-block",animation:"ticker 28s linear infinite",fontSize:"11px",color:"#fff",letterSpacing:"0.08em",fontWeight:"500"}}>
        {doubled.map((t,i)=><span key={i} style={{marginRight:"52px"}}><span style={{opacity:0.4,marginRight:"52px"}}>◆</span>{t}</span>)}
      </div>
    </div>
  );
}

function StatCard({label,value,color}){
  return (
    <div style={{background:"var(--surface)",padding:"14px 20px",flex:1}}>
      <div style={{fontSize:"9px",color:"var(--text3)",letterSpacing:"0.15em",textTransform:"uppercase",marginBottom:"6px"}}>{label}</div>
      <div style={{fontSize:"26px",fontWeight:"600",color:color||"var(--text)",lineHeight:1}}>{value??"—"}</div>
    </div>
  );
}

function SkillItem({skill,improved}){
  const [open,setOpen]=useState(false);
  const isMeta=skill.name.startsWith("meta_");
  const parts=skill.name.replace(/^meta_/,"").split("_");
  const ba=parts[parts.length-1]?.toUpperCase();
  const cause=(isMeta?"META: ":"")+parts.slice(0,-1).join(" ");
  return (
    <div onClick={()=>setOpen(!open)} style={{padding:"9px 16px",borderBottom:"1px solid var(--bg2)",cursor:"pointer",background:open?"var(--bg)":"transparent",animation:"fadeIn 0.3s ease"}}>
      <div style={{display:"flex",alignItems:"flex-start",gap:"6px"}}>
        <span style={{color:improved?"var(--green)":"var(--border2)",fontSize:"8px",marginTop:"3px",flexShrink:0}}>◆</span>
        <div style={{flex:1,minWidth:0}}>
          <div style={{fontSize:"10px",color:improved?"var(--text)":"var(--text3)",wordBreak:"break-all",lineHeight:1.4}}>{cause}</div>
          <div style={{fontSize:"9px",color:"var(--amber)",marginTop:"2px"}}>{ba}</div>
        </div>
        {improved&&<span style={{fontSize:"9px",color:"var(--green)",background:"var(--green-light)",border:"1px solid var(--green-border)",padding:"1px 5px",flexShrink:0}}>{skill.shortcut_count}</span>}
      </div>
      {open&&skill.shortcuts.length>0&&(
        <div style={{marginTop:"8px",paddingLeft:"14px"}}>
          {skill.shortcuts.map((s,i)=>(
            <div key={i} style={{fontSize:"9px",color:"var(--text3)",lineHeight:1.6,marginBottom:"4px",borderLeft:"2px solid var(--border)",paddingLeft:"8px"}}>{s}</div>
          ))}
        </div>
      )}
    </div>
  );
}

function SkillSidebar({skills}){
  const improved=skills.filter(s=>s.has_shortcuts);
  const base=skills.filter(s=>!s.has_shortcuts);
  return (
    <div style={{width:"260px",flexShrink:0,background:"var(--surface)",borderLeft:"1px solid var(--border)",display:"flex",flexDirection:"column",overflow:"hidden"}}>
      <div style={{padding:"14px 16px",borderBottom:"1px solid var(--border)",display:"flex",alignItems:"center",justifyContent:"space-between"}}>
        <span style={{fontSize:"9px",color:"var(--text3)",letterSpacing:"0.15em",textTransform:"uppercase"}}>Skill library</span>
        <span style={{fontSize:"10px",color:"var(--green)",background:"var(--green-light)",border:"1px solid var(--green-border)",padding:"2px 8px"}}>{skills.length} skills</span>
      </div>
      <div style={{overflowY:"auto",flex:1}}>
        {improved.length>0&&<>
          <div style={{padding:"10px 16px 4px",fontSize:"9px",color:"var(--green)",letterSpacing:"0.12em",textTransform:"uppercase"}}>◆ Self-improved ({improved.length})</div>
          {improved.map(s=><SkillItem key={s.name} skill={s} improved/>)}
        </>}
        {base.length>0&&<>
          <div style={{padding:"10px 16px 4px",fontSize:"9px",color:"var(--text3)",letterSpacing:"0.12em",textTransform:"uppercase"}}>◇ Base ingested ({base.length})</div>
          {base.map(s=><SkillItem key={s.name} skill={s} improved={false}/>)}
        </>}
      </div>
    </div>
  );
}

function formatOutput(text){
  if(!text) return null;
  return text.split("\n").map((line,i)=>{
    let color="var(--text2)",weight="400";
    if(line.includes("GRIDTRACE MATCH REPORT")){color="var(--amber)";weight="600";}
    else if(line.includes("UNIMPLEMENTED FIX")){color="var(--amber)";weight="600";}
    else if(line.includes("NERC ANCHOR")){color="var(--blue)";weight="600";}
    else if(line.includes("No implementation record")){color="var(--red)";weight="500";}
    else if(line.includes("Prior matches:")||line.includes("Closest match:")){color="var(--text)";weight="500";}
    else if(line.includes("STRONG")||line.includes("QUERY COMPLETE")){color="var(--green)";weight="600";}
    else if(line.includes("──")||line.includes("---")){color="var(--border2)";}
    return <div key={i} style={{color,fontWeight:weight,minHeight:"1em"}}>{line||" "}</div>;
  });
}

function QueryPanel({onSubmit,loading}){
  const [query,setQuery]=useState("");
  const ta=useRef(null);

  function handleKey(e){
    if(e.key==="Enter"&&(e.ctrlKey||e.metaKey)){
      e.preventDefault();
      if(query.trim()&&!loading) onSubmit(query.trim());
    }
  }

  return (
    <div>
      <div style={{fontSize:"9px",color:"var(--amber)",letterSpacing:"0.2em",textTransform:"uppercase",marginBottom:"16px",paddingBottom:"10px",borderBottom:"1px solid var(--border)",fontWeight:"500"}}>
        ◆ Incident query
      </div>

      <textarea
        ref={ta}
        value={query}
        onChange={e=>setQuery(e.target.value)}
        onKeyDown={handleKey}
        placeholder={"Describe the incident in plain language.\n\nExample:\nERCO, resource adequacy failure,\nextreme heat, 13000 MW deviation,\n8 hours duration"}
        style={{width:"100%",background:"var(--bg)",border:"1px solid var(--border2)",color:"var(--text)",fontFamily:"'DM Mono',monospace",fontSize:"12px",padding:"12px",resize:"none",height:"180px",lineHeight:1.7}}
      />

      <div style={{fontSize:"9px",color:"var(--text3)",marginTop:"6px",marginBottom:"16px"}}>
        Ctrl+Enter to submit
      </div>

      <button
        onClick={()=>query.trim()&&!loading&&onSubmit(query.trim())}
        disabled={loading||!query.trim()}
        style={{width:"100%",padding:"13px",background:loading?"var(--bg3)":"var(--amber)",border:"none",color:loading?"var(--text3)":"#fff",fontFamily:"'DM Mono',monospace",fontSize:"11px",fontWeight:"600",letterSpacing:"0.2em",textTransform:"uppercase",cursor:loading?"not-allowed":"pointer",transition:"background 0.15s"}}
      >
        {loading?"◆ Querying GridTrace...":"◆ Run trace"}
      </button>

      <div style={{marginTop:"24px",paddingTop:"16px",borderTop:"1px solid var(--border)"}}>
        <div style={{fontSize:"9px",color:"var(--text3)",letterSpacing:"0.12em",textTransform:"uppercase",marginBottom:"10px"}}>Example queries</div>
        {EXAMPLES.map((ex,i)=>(
          <div key={i} onClick={()=>setQuery(ex)}
            style={{fontSize:"10px",color:"var(--text3)",padding:"7px 10px",marginBottom:"6px",background:"var(--bg)",border:"1px solid var(--border)",cursor:"pointer",lineHeight:1.5}}>
            {ex}
          </div>
        ))}
      </div>
    </div>
  );
}

function ReportPanel({output,loading}){
  const ref=useRef(null);
  useEffect(()=>{if(ref.current) ref.current.scrollTop=ref.current.scrollHeight;},[output]);
  const hasUnimplemented=output.includes("UNIMPLEMENTED FIX");
  const hasNerc=output.includes("NERC ANCHOR");
  const isComplete=output.includes("QUERY COMPLETE")||output.includes("Scale comparison");

  if(!output&&!loading) return (
    <div style={{flex:1,background:"var(--bg)",border:"1px solid var(--border)",display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",gap:"10px"}}>
      <div style={{fontSize:"32px",color:"var(--border2)"}}>◈</div>
      <div style={{fontSize:"11px",color:"var(--text3)",letterSpacing:"0.15em",textTransform:"uppercase"}}>Awaiting incident query</div>
    </div>
  );

  return (
    <div style={{flex:1,display:"flex",flexDirection:"column",overflow:"hidden",border:`1px solid ${hasUnimplemented?"var(--amber-border)":"var(--border)"}`,transition:"border-color 0.3s"}}>
      {hasUnimplemented&&(
        <div style={{background:"var(--amber-light)",borderBottom:"2px solid var(--amber-border)",padding:"10px 16px",fontSize:"11px",color:"var(--amber)",fontWeight:"600",letterSpacing:"0.08em",flexShrink:0}}>
          ⚠ UNIMPLEMENTED FIX ON RECORD — ACTION REQUIRED
        </div>
      )}
      {hasNerc&&(
        <div style={{background:"var(--blue-light)",borderBottom:"1px solid #bfdbfe",padding:"8px 16px",fontSize:"10px",color:"var(--blue)",letterSpacing:"0.1em",flexShrink:0}}>
          ◆ NERC-VERIFIED EVENT MATCH
        </div>
      )}
      <div ref={ref} style={{flex:1,overflowY:"auto",padding:"20px 24px",fontSize:"12px",color:"var(--text2)",lineHeight:1.9,whiteSpace:"pre-wrap",wordBreak:"break-word",background:"var(--bg)"}}>
        {formatOutput(output)}
        {loading&&<span style={{display:"inline-block",width:"8px",height:"14px",background:"var(--amber)",animation:"blink 1s step-end infinite",marginLeft:"2px",verticalAlign:"text-bottom"}}/>}
      </div>
      {isComplete&&(
        <div style={{padding:"8px 16px",background:"var(--green-light)",borderTop:"1px solid var(--green-border)",fontSize:"10px",color:"var(--green)",letterSpacing:"0.1em",flexShrink:0}}>
          ◆ Skill library updated — reasoning shortcuts recorded
        </div>
      )}
    </div>
  );
}

export default function App(){
  const [output,setOutput]=useState("");
  const [loading,setLoading]=useState(false);
  const [skills,setSkills]=useState([]);
  const [stats,setStats]=useState(null);
  const [online,setOnline]=useState(false);

  useEffect(()=>{
    fetchStats(); fetchSkills();
    const iv=setInterval(fetchSkills,10000);
    return ()=>clearInterval(iv);
  },[]);

  async function fetchStats(){
    try{const r=await fetch(`${API}/stats`);setStats(await r.json());setOnline(true);}
    catch{setOnline(false);}
  }
  async function fetchSkills(){
    try{const r=await fetch(`${API}/skills`);const d=await r.json();setSkills(d.skills||[]);}
    catch{}
  }
  async function handleSubmit(query){
    setOutput("");setLoading(true);
    try{
      const r=await fetch(`${API}/query`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({query})});
      const reader=r.body.getReader();const dec=new TextDecoder();
      while(true){const{done,value}=await reader.read();if(done)break;setOutput(p=>p+dec.decode(value));}
    }catch(e){setOutput(`Connection error: ${e.message}\n\nStart the server:\n  cd ~/wspace/hermes/gridtrace\n  python gridtrace_server.py`);}
    finally{setLoading(false);setTimeout(fetchSkills,4000);}
  }

  return (
    <>
      <style>{CSS}</style>
      <div style={{height:"100vh",display:"flex",flexDirection:"column",overflow:"hidden"}}>

        <div style={{background:"var(--surface)",borderBottom:"2px solid var(--border)",padding:"0 24px",height:"52px",display:"flex",alignItems:"center",justifyContent:"space-between",flexShrink:0}}>
          <div style={{display:"flex",alignItems:"baseline",gap:"12px"}}>
            <span style={{fontFamily:"'Bebas Neue',sans-serif",fontSize:"26px",color:"var(--amber)",letterSpacing:"0.08em"}}>GridTrace</span>
            <span style={{fontSize:"10px",color:"var(--text3)",letterSpacing:"0.15em",textTransform:"uppercase"}}>Grid fault memory system</span>
          </div>
          <div style={{display:"flex",alignItems:"center",gap:"20px"}}>
            <span style={{fontSize:"10px",color:online?"var(--green)":"var(--red)",letterSpacing:"0.1em"}}>
              <span style={{display:"inline-block",width:"6px",height:"6px",borderRadius:"50%",background:online?"var(--green)":"var(--red)",marginRight:"6px",animation:online?"pulse 2s infinite":"none"}}/>
              {online?"HERMES ONLINE":"OFFLINE — start gridtrace_server.py"}
            </span>
            <span style={{fontSize:"10px",color:"var(--text3)",letterSpacing:"0.08em"}}>Powered by Hermes Agent · NousResearch</span>
          </div>
        </div>

        <Ticker stats={stats}/>

        <div style={{display:"flex",gap:"1px",background:"var(--border)",flexShrink:0}}>
          <StatCard label="Total incidents" value={stats?.total?.toLocaleString()}/>
          <StatCard label="Unimplemented fixes" value={stats?.fixes?.toLocaleString()} color="var(--amber)"/>
          <StatCard label="NERC verified" value={stats?.nerc} color="var(--blue)"/>
          <StatCard label="Skills in library" value={skills.length} color="var(--green)"/>
        </div>

        <div style={{display:"flex",flex:1,gap:"1px",background:"var(--border)",overflow:"hidden"}}>
          <div style={{width:"340px",flexShrink:0,background:"var(--surface)",padding:"20px",overflowY:"auto"}}>
            <QueryPanel onSubmit={handleSubmit} loading={loading}/>
          </div>
          <div style={{flex:1,background:"var(--surface)",padding:"20px",display:"flex",flexDirection:"column",overflow:"hidden"}}>
            <div style={{fontSize:"9px",color:"var(--amber)",letterSpacing:"0.2em",textTransform:"uppercase",marginBottom:"12px",fontWeight:"500"}}>◆ Match report</div>
            <ReportPanel output={output} loading={loading}/>
          </div>
          <SkillSidebar skills={skills}/>
        </div>

      </div>
    </>
  );
}
