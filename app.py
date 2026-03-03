import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cortex",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# GLOBAL CSS — hide Streamlit chrome, zero-pad everything
# ============================================================
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap');
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],footer,#MainMenu{display:none!important}
.stApp{background:#F9F9FB}
html,body,.stApp{font-family:'DM Sans',sans-serif}
.main .block-container,[data-testid="stMainBlockContainer"]{padding:0!important;max-width:100%!important}
.main [data-testid="stVerticalBlock"]{gap:0!important}
.main .stMarkdown,.main .stHtml{margin:0!important;padding:0!important}
.main iframe{border:none!important}
[data-testid="stSidebar"]{background:#fff!important;border-right:1px solid #EEEEF0!important;min-width:272px!important;width:272px!important}
[data-testid="stSidebar"]>div:first-child,[data-testid="stSidebarContent"],[data-testid="stSidebarUserContent"]{background:#fff!important;padding:0!important}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:0!important}
[data-testid="stSidebar"] .stMarkdown,[data-testid="stSidebar"] .stHtml{padding:0!important;margin:0!important}
[data-testid="stSidebar"] iframe{border:none!important}
</style>""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR — rendered via components.html to avoid md parser
# ============================================================
SIDEBAR_HTML = """<!DOCTYPE html><html><head>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{font-family:'DM Sans',sans-serif;background:#fff;overflow:hidden}
.sb{padding:16px;display:flex;flex-direction:column;height:100vh}
.sb-brand{display:flex;align-items:center;justify-content:space-between;padding:4px 0 18px}
.sb-brand-l{display:flex;align-items:center;gap:10px}
.sb-brand-ico{width:28px;height:28px;background:linear-gradient(135deg,#8B5CF6,#7C3AED);border-radius:8px;display:grid;place-items:center}
.sb-brand-name{font-size:20px;font-weight:700;color:#1A1A2E}
.sb-collapse{width:28px;height:28px;border:1px solid #E5E5EA;border-radius:6px;display:grid;place-items:center;cursor:pointer;background:#fff;color:#999}
.sb-newchat{background:#1A1A2E;color:#fff;border:none;border-radius:10px;padding:12px;width:100%;font-size:15px;font-weight:600;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;margin-bottom:16px;font-family:'DM Sans',sans-serif}
.sb-search{display:flex;align-items:center;gap:8px;padding:10px 12px;border:1px solid #E5E5EA;border-radius:10px;margin-bottom:16px;color:#999;font-size:14px}
.sb-search-text{flex:1;color:#AAA}
.sb-search-key{background:#F5F5F7;border-radius:4px;padding:2px 6px;font-size:11px;color:#999}
.sb-nav{display:flex;flex-direction:column;gap:2px;margin-bottom:16px}
.sb-nav-item{display:flex;align-items:center;gap:10px;padding:9px 12px;border-radius:8px;cursor:pointer;font-size:14px;font-weight:500;color:#444;transition:background .12s}
.sb-nav-item:hover{background:#F5F5F7}
.sb-nav-item svg{width:18px;height:18px;flex-shrink:0}
.sb-section{font-size:11px;font-weight:600;color:#AAA;padding:10px 12px 4px;text-transform:capitalize}
.sb-hist{padding:5px 12px;font-size:13px;color:#555;cursor:pointer;border-radius:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.8;transition:background .12s}
.sb-hist:hover{background:#F5F5F7}
.sb-history{flex:1;overflow-y:auto}
.sb-profile{display:flex;align-items:center;gap:10px;padding:14px 0 0;border-top:1px solid #EEEEF0;margin-top:auto}
.sb-avatar{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#E8D5B7,#C4956A);display:grid;place-items:center;font-size:13px;color:#fff;font-weight:600;flex-shrink:0}
.sb-pinfo{flex:1}
.sb-pname{font-size:13px;font-weight:600;color:#1A1A2E}
.sb-pemail{font-size:11px;color:#AAA}
.sb-logout{cursor:pointer;color:#AAA}
</style></head><body>
<div class="sb">
  <div class="sb-brand">
    <div class="sb-brand-l">
      <div class="sb-brand-ico"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10A15.3 15.3 0 0112 2z"/><path d="M2 12h20"/></svg></div>
      <span class="sb-brand-name">Cortex</span>
    </div>
    <div class="sb-collapse"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 19l-7-7 7-7"/><path d="M18 19V5"/></svg></div>
  </div>
  <button class="sb-newchat"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5"><path d="M12 5v14M5 12h14"/></svg>New chat</button>
  <div class="sb-search"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#BBB" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg><span class="sb-search-text">Search</span><span class="sb-search-key">⌘K</span></div>
  <div class="sb-nav">
    <div class="sb-nav-item"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10A15.3 15.3 0 0112 2z"/></svg>Explore</div>
    <div class="sb-nav-item"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 19.5A2.5 2.5 0 016.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 014 19.5v-15A2.5 2.5 0 016.5 2z"/></svg>Library</div>
    <div class="sb-nav-item"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 19a2 2 0 01-2 2H4a2 2 0 01-2-2V5a2 2 0 012-2h5l2 3h9a2 2 0 012 2z"/></svg>Files</div>
    <div class="sb-nav-item"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>History</div>
  </div>
  <div class="sb-history">
    <div class="sb-section">Today</div>
    <div class="sb-hist">Create a detailed 7-day sprint plan f...</div>
    <div class="sb-hist">Draft a concise email to stakeholder...</div>
    <div class="sb-hist">Analyze the &lsquo;Eisenhower Matrix&rsquo; an...</div>
    <div class="sb-section">Yesterday</div>
    <div class="sb-hist">Summarize the main differences be...</div>
    <div class="sb-hist">I need to negotiate an extension for ...</div>
    <div class="sb-section">7 days</div>
    <div class="sb-hist">Generate 5 effective morning habits...</div>
    <div class="sb-hist">As a non-technical PM, list 5 crucial...</div>
    <div class="sb-hist">Help me allocate 8 hours tomorrow:...</div>
    <div class="sb-hist">We need a creative name for our ne...</div>
    <div class="sb-hist">Write a 100-word positive feedback...</div>
  </div>
  <div class="sb-profile">
    <div class="sb-avatar">ES</div>
    <div class="sb-pinfo"><div class="sb-pname">Emerson Sterling</div><div class="sb-pemail">sterlingr@gmail.com</div></div>
    <div class="sb-logout"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg></div>
  </div>
</div>
</body></html>"""

with st.sidebar:
    components.html(SIDEBAR_HTML, height=700, scrolling=False)

# ============================================================
# MAIN CONTENT — single HTML blob with embedded Three.js
# ============================================================
MAIN_HTML = r"""<!DOCTYPE html><html><head>
<meta charset="utf-8"/>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:100%;height:100%;font-family:'DM Sans',sans-serif;background:#F9F9FB;overflow-x:hidden}

/* top bar */
.topbar{display:flex;align-items:center;justify-content:space-between;padding:10px 24px;background:#fff;border-bottom:1px solid #EEEEF0}
.tb-l{display:flex;align-items:center;gap:8px;cursor:pointer}
.tb-ico{width:28px;height:28px;background:linear-gradient(135deg,#8B5CF6,#7C3AED);border-radius:8px;display:grid;place-items:center}
.tb-name{font-weight:600;font-size:15px;color:#1A1A2E}
.tb-chev{color:#999;font-size:12px}
.tb-r{display:flex;align-items:center;gap:8px}
.tb-btn{width:36px;height:36px;border:1px solid #E5E5EA;border-radius:8px;display:grid;place-items:center;cursor:pointer;background:#fff;color:#777}
.tb-export{display:flex;align-items:center;gap:6px;padding:8px 16px;border:1px solid #E5E5EA;border-radius:8px;cursor:pointer;background:#fff;font-size:13px;font-weight:500;color:#555;font-family:'DM Sans',sans-serif}
.tb-upgrade{padding:8px 20px;background:#1A1A2E;color:#fff;border:none;border-radius:8px;font-size:13px;font-weight:600;cursor:pointer;font-family:'DM Sans',sans-serif}

/* content */
.content{display:flex;flex-direction:column;align-items:center;padding:2px 40px 12px;max-width:780px;margin:0 auto}
#orb-wrap{width:200px;height:200px;margin:0 auto 0;position:relative;z-index:1}
#orb-wrap canvas{display:block;width:200px!important;height:200px!important;position:relative;z-index:2}
#orb-glow{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:440px;height:440px;border-radius:50%;background:radial-gradient(circle,rgba(140,60,220,0.18) 0%,rgba(140,60,220,0.08) 30%,rgba(140,60,220,0.02) 55%,transparent 72%);pointer-events:none;z-index:1}
.greet-name{font-size:24px;font-weight:500;color:#C4A6E0;text-align:center;letter-spacing:.01em}
.greet-q{font-size:30px;font-weight:700;color:#1A1A2E;text-align:center;margin-top:4px;margin-bottom:18px;line-height:1.25}

/* input */
.input-box{width:100%;max-width:680px;background:#fff;border:1px solid #E5E5EA;border-radius:16px;padding:16px 20px 12px}
.input-field{width:100%;border:none;outline:none;font-size:15px;font-family:'DM Sans',sans-serif;color:#1A1A2E;background:transparent;margin-bottom:12px}
.input-field::placeholder{color:#BCBCBC}
.ia-row{display:flex;align-items:center;gap:6px}
.ia-pill{display:flex;align-items:center;gap:6px;padding:7px 14px;border:1.5px solid #E0D4F0;border-radius:20px;background:#F8F4FC;color:#7C3AED;font-size:13px;font-weight:600;cursor:pointer;font-family:'DM Sans',sans-serif}
.ia-sq{width:34px;height:34px;border:1px solid #E5E5EA;border-radius:8px;display:grid;place-items:center;cursor:pointer;background:#fff;color:#999}
.ia-right{margin-left:auto;display:flex;align-items:center;gap:6px}
.ia-mic{width:36px;height:36px;background:#7C3AED;border:none;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:#fff}

/* prompts row */
.pr-row{width:100%;max-width:680px;display:flex;align-items:center;justify-content:space-between;padding:6px 4px;margin-bottom:10px}
.pr-l,.pr-r{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:500;color:#777;cursor:pointer}

/* cards */
.cards{width:100%;max-width:680px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:14px}
.card{background:#fff;border:1px solid #EEEEF0;border-radius:14px;padding:16px;cursor:pointer;transition:border-color .15s,box-shadow .15s}
.card:hover{border-color:#D4C8E8;box-shadow:0 2px 12px rgba(124,58,237,.06)}
.card-ico{width:34px;height:34px;border:1px solid #EEEEF0;border-radius:8px;display:grid;place-items:center;margin-bottom:14px;color:#777}
.card-t{font-size:14px;font-weight:600;color:#1A1A2E;margin-bottom:5px}
.card-d{font-size:12px;color:#AAA;line-height:1.55}

/* footer */
.foot{width:100%;text-align:center;font-size:12px;color:#AAA;padding:6px 0}
.foot a{color:#7C3AED;text-decoration:none;font-weight:500}
.foot-icons{position:fixed;bottom:14px;right:22px;display:flex;gap:8px}
.foot-ic{width:36px;height:36px;border:1px solid #E5E5EA;border-radius:50%;display:grid;place-items:center;background:#fff;color:#999;cursor:pointer;font-size:13px;font-weight:500}
</style></head><body>

<div class="topbar">
  <div class="tb-l">
    <div class="tb-ico"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10A15.3 15.3 0 0112 2z"/><path d="M2 12h20"/></svg></div>
    <span class="tb-name">Cortex</span>
    <span class="tb-chev">&#9662;</span>
  </div>
  <div class="tb-r">
    <div class="tb-btn"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg></div>
    <div class="tb-btn"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 007.54.54l3-3a5 5 0 00-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 00-7.54-.54l-3 3a5 5 0 007.07 7.07l1.71-1.71"/></svg></div>
    <div class="tb-export"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>Export chat</div>
    <button class="tb-upgrade">Upgrade</button>
  </div>
</div>

<div class="content">
  <div id="orb-wrap"><div id="orb-glow"></div></div>

  <p class="greet-name">Hello, Jackson</p>
  <h1 class="greet-q">How can I assist you today?</h1>

  <div class="input-box">
    <input type="text" class="input-field" placeholder="Ask me anything..."/>
    <div class="ia-row">
      <div class="ia-pill"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.22 4.22l2.83 2.83M16.95 16.95l2.83 2.83M1 12h4M19 12h4M4.22 19.78l2.83-2.83M16.95 7.05l2.83-2.83"/></svg>Deeper Research</div>
      <div class="ia-sq"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 12l2 2 4-4"/></svg></div>
      <div class="ia-sq"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"/></svg></div>
      <div class="ia-right">
        <div class="ia-sq"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg></div>
        <div class="ia-sq"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10A15.3 15.3 0 0112 2z"/></svg></div>
        <div class="ia-mic"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M12 1a3 3 0 00-3 3v8a3 3 0 006 0V4a3 3 0 00-3-3z"/><path d="M19 10v2a7 7 0 01-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/><line x1="8" y1="23" x2="16" y2="23"/></svg></div>
      </div>
    </div>
  </div>

  <div class="pr-row">
    <div class="pr-l"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2"><path d="M12 2l2.09 6.26L20.18 9l-5 4.27L16.82 20 12 16.77 7.18 20l1.64-6.73L3.82 9l6.09-.74L12 2z"/></svg>Saved prompts</div>
    <div class="pr-r"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21.44 11.05l-9.19 9.19a6 6 0 01-8.49-8.49l9.19-9.19a4 4 0 015.66 5.66l-9.2 9.19a2 2 0 01-2.83-2.83l8.49-8.48"/></svg>Attach file</div>
  </div>

  <div class="cards">
    <div class="card">
      <div class="card-ico"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg></div>
      <div class="card-t">Synthesize Data</div>
      <div class="card-d">Turn my meeting notes into 5 key bullet points for the team.</div>
    </div>
    <div class="card">
      <div class="card-ico"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"/></svg></div>
      <div class="card-t">Creative Brainstorm</div>
      <div class="card-d">Generate 3 taglines for a new sustainable fashion brand.</div>
    </div>
    <div class="card">
      <div class="card-ico"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 013 3L7 19l-4 1 1-4L16.5 3.5z"/></svg></div>
      <div class="card-t">Check Facts</div>
      <div class="card-d">Compare key differences between GDPR and CCPA.</div>
    </div>
  </div>

  <div class="foot">Join the valerius community for more insights&nbsp;&nbsp;<a href="#">Join Discord</a></div>
</div>

<div class="foot-icons">
  <div class="foot-ic" style="font-size:12px">文A</div>
  <div class="foot-ic">?</div>
</div>

<script src="https://unpkg.com/three@0.159.0/build/three.min.js"></script>
<script>
(function(){
  var wrap = document.getElementById("orb-wrap");

  var S = 200;
  var renderer = new THREE.WebGLRenderer({antialias:true,alpha:true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
  renderer.setClearColor(0x000000,0);
  renderer.setSize(S,S);
  wrap.appendChild(renderer.domElement);

  var scene  = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(30,1,0.1,100);
  camera.position.set(0,0,5);

  var uniforms = {
    uTime: {value:0}
  };

  /* ---- Simplex 3D Noise (inline GLSL) ---- */
  var noiseGLSL = `
    vec4 permute(vec4 x){return mod(((x*34.0)+1.0)*x, 289.0);}
    vec4 taylorInvSqrt(vec4 r){return 1.79284291400159 - 0.85373472095314 * r;}
    float snoise(vec3 v){
      const vec2 C = vec2(1.0/6.0, 1.0/3.0);
      const vec4 D = vec4(0.0, 0.5, 1.0, 2.0);
      vec3 i  = floor(v + dot(v, C.yyy));
      vec3 x0 = v - i + dot(i, C.xxx);
      vec3 g = step(x0.yzx, x0.xyz);
      vec3 l = 1.0 - g;
      vec3 i1 = min(g.xyz, l.zxy);
      vec3 i2 = max(g.xyz, l.zxy);
      vec3 x1 = x0 - i1 + C.xxx;
      vec3 x2 = x0 - i2 + C.yyy;
      vec3 x3 = x0 - 1.0 + 3.0 * C.xxx;
      i = mod(i, 289.0);
      vec4 p = permute(permute(permute(
        i.z + vec4(0.0, i1.z, i2.z, 1.0))
        + i.y + vec4(0.0, i1.y, i2.y, 1.0))
        + i.x + vec4(0.0, i1.x, i2.x, 1.0));
      float n_ = 1.0/7.0;
      vec3 ns = n_ * D.wyz - D.xzx;
      vec4 j = p - 49.0 * floor(p * ns.z * ns.z);
      vec4 x_ = floor(j * ns.z);
      vec4 y_ = floor(j - 7.0 * x_);
      vec4 x = x_ * ns.x + ns.yyyy;
      vec4 y = y_ * ns.x + ns.yyyy;
      vec4 h = 1.0 - abs(x) - abs(y);
      vec4 b0 = vec4(x.xy, y.xy);
      vec4 b1 = vec4(x.zw, y.zw);
      vec4 s0 = floor(b0)*2.0 + 1.0;
      vec4 s1 = floor(b1)*2.0 + 1.0;
      vec4 sh = -step(h, vec4(0.0));
      vec4 a0 = b0.xzyw + s0.xzyw*sh.xxyy;
      vec4 a1 = b1.xzyw + s1.xzyw*sh.zzww;
      vec3 p0 = vec3(a0.xy, h.x);
      vec3 p1 = vec3(a0.zw, h.y);
      vec3 p2 = vec3(a1.xy, h.z);
      vec3 p3 = vec3(a1.zw, h.w);
      vec4 norm = taylorInvSqrt(vec4(dot(p0,p0), dot(p1,p1), dot(p2,p2), dot(p3,p3)));
      p0 *= norm.x; p1 *= norm.y; p2 *= norm.z; p3 *= norm.w;
      vec4 m = max(0.6 - vec4(dot(x0,x0), dot(x1,x1), dot(x2,x2), dot(x3,x3)), 0.0);
      m = m * m;
      return 42.0 * dot(m*m, vec4(dot(p0,x0), dot(p1,x1), dot(p2,x2), dot(p3,x3)));
    }
  `;

  var vertSrc = noiseGLSL + `
    varying vec2 vUv;
    varying float vNoise;
    varying vec3 vNormal;
    uniform float uTime;

    void main() {
      vUv = uv;
      vNormal = normal;

      /* displacement: noise drives the wobble */
      vNoise = snoise(vec3(position * 1.5 + uTime * 0.4));

      /* push vertices along normals — gentle wobble */
      vec3 newPos = position + normal * vNoise * 0.08;

      gl_Position = projectionMatrix * modelViewMatrix * vec4(newPos, 1.0);
    }`;

  var fragSrc = `
    precision highp float;
    varying float vNoise;
    varying vec3 vNormal;
    uniform float uTime;

    void main() {
      /* soft pastel AI palette */
      vec3 colorA = vec3(0.78, 0.68, 0.96);   /* soft lavender */
      vec3 colorB = vec3(0.92, 0.80, 1.0);    /* pale orchid */
      vec3 colorC = vec3(0.97, 0.94, 1.0);    /* near-white */
      vec3 baseColor = mix(colorA, colorB, vNoise);

      /* Fresnel: soft glow at edges — use abs to fix back-face seam */
      float fresnel = pow(1.0 - abs(dot(vNormal, vec3(0.0, 0.0, 1.0))), 2.0);

      /* blend toward white at center, color at rim */
      vec3 finalColor = mix(colorC, baseColor, 0.4 + fresnel * 0.4);
      finalColor += vec3(0.95, 0.90, 1.0) * fresnel * 0.3;

      /* translucent: see-through center, more visible at edges */
      float alpha = 0.35 + fresnel * 0.35 + vNoise * 0.05;

      gl_FragColor = vec4(finalColor, alpha);
    }`;

  var geo = new THREE.SphereGeometry(1.0, 128, 128);
  var mat = new THREE.ShaderMaterial({
    vertexShader: vertSrc,
    fragmentShader: fragSrc,
    uniforms: uniforms,
    transparent: true,
    side: THREE.DoubleSide
  });
  var orb = new THREE.Mesh(geo, mat);
  scene.add(orb);

  /* soft halo sprite behind the sphere */
  var hc = document.createElement("canvas");
  hc.width = hc.height = 256;
  var cx = hc.getContext("2d");
  var gr = cx.createRadialGradient(128,128,10,128,128,120);
  gr.addColorStop(0.0,"rgba(168,85,247,0.25)");
  gr.addColorStop(0.4,"rgba(140,50,220,0.10)");
  gr.addColorStop(1.0,"rgba(0,0,0,0)");
  cx.fillStyle = gr;
  cx.fillRect(0,0,256,256);
  var hTex = new THREE.CanvasTexture(hc);
  var hMat = new THREE.SpriteMaterial({map:hTex, transparent:true, depthWrite:false});
  var halo = new THREE.Sprite(hMat);
  halo.scale.set(3.5,3.5,1);
  halo.position.set(0,0,-0.2);
  scene.add(halo);

  /* animate loop */
  var clock = new THREE.Clock();
  function animate(){
    requestAnimationFrame(animate);
    var dt = clock.getDelta();
    uniforms.uTime.value += 0.01;
    var T = uniforms.uTime.value;

    orb.rotation.y += 0.005;
    orb.position.y = Math.sin(T * 0.6) * 0.02;

    halo.material.opacity = 0.45 + 0.1*Math.sin(T*0.8);

    renderer.render(scene,camera);
  }
  animate();
})();
</script>
</body></html>"""

components.html(MAIN_HTML, height=760, scrolling=False)
