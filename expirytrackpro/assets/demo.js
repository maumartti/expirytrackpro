(() => {
const root=document.querySelector("#demo-app");if(!root)return;
const $=s=>root.querySelector(s), key="expirytrackpro-demo-v1";
const today=()=>{let d=new Date();return new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()));};
const iso=d=>d.toISOString().slice(0,10);
const offset=n=>{let d=today();d.setUTCDate(d.getUTCDate()+n);return iso(d);};
const remaining=d=>Math.round((Date.parse(d+"T00:00:00Z")-today())/86400000);
const status=r=>remaining(r.date)<0?"Expired":remaining(r.date)<=r.reminder?"Due soon":"Current";
const initial=()=>[
["1","Internal induction","Employee","Example employee A","Training",offset(12),30],
["2","Office lease review","Company","Operations","Contract",offset(64),30],
["3","Equipment service","Asset","Workshop A","Maintenance",offset(-3),30],
["4","Software subscription","Company","IT team","License",offset(28),30],
["5","Insurance review","Company","Office manager","Insurance",offset(90),30],
["6","First aid refresher","Employee","Example employee B","Training",offset(5),14],
["7","Supplier agreement","Vendor","Example supplier","Contract",offset(110),30]
].map(([id,name,entity,owner,type,date,reminder])=>({id,name,entity,owner,type,date,reminder,history:[]}));
let records;
try{records=JSON.parse(localStorage.getItem(key));if(!Array.isArray(records))records=initial();}catch{records=initial();}
const notify=t=>$("#demo-status").textContent=t;
const persist=()=>{try{localStorage.setItem(key,JSON.stringify(records));}catch{notify("Browser storage unavailable. Changes will last only until you leave this page.");}};
const el=(tag,text,cls)=>{let x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x;};
let view="records";let editing=null;let renewing=null;
const currentRows=()=>{let q=$("#record-search").value.trim().toLowerCase(),f=$("#record-filter").value;return records.filter(r=>(!q||[r.name,r.entity,r.owner,r.type].join(" ").toLowerCase().includes(q))&&(!f||status(r)===f)).sort((a,b)=>a.date.localeCompare(b.date));};
const draw=()=>{let count=s=>records.filter(r=>status(r)===s).length;
$("#total-count").textContent=records.length;$("#current-count").textContent=count("Current");$("#soon-count").textContent=count("Due soon");$("#expired-count").textContent=count("Expired");
let rows=currentRows(),tbody=$("#record-rows");tbody.replaceChildren();
for(let r of rows){let t=el("tr");for(let v of [r.name,r.owner,r.type,r.date])t.append(el("td",v));let td=el("td");td.append(el("span",status(r),"pill "+(status(r)==="Expired"?"danger":status(r)==="Due soon"?"warn":"")));t.append(td);let a=el("td",undefined,"row-actions");for(let [label,act]of [["Edit",()=>openRecord(r)],["Renew",()=>openRenew(r)],["Delete",()=>{if(confirm("Delete this demo record?")){records=records.filter(x=>x.id!==r.id);persist();draw();notify("Record deleted.");}}]]){let b=el("button",label,"icon-btn");b.type="button";b.addEventListener("click",act);a.append(b);}t.append(a);tbody.append(t);}
if(!rows.length){let row=el("tr"),c=el("td","No records match this filter.","empty");c.colSpan=6;row.append(c);tbody.append(row);}
let cal=$("#calendar-events");cal.replaceChildren();for(let r of [...records].sort((a,b)=>a.date.localeCompare(b.date))){let item=el("div",undefined,"calendar-event"),time=el("time",r.date);time.dateTime=r.date;item.append(time,el("span",r.name+" · "+r.owner),el("span",status(r),"pill "+(status(r)==="Expired"?"danger":status(r)==="Due soon"?"warn":"")));cal.append(item);}if(!records.length)cal.append(el("div","No scheduled records.","empty"));
let history=$("#history-list");history.replaceChildren();let all=records.flatMap(r=>(r.history||[]).map(h=>({name:r.name,...h})));for(let h of all.reverse())history.append(el("div",h.name+": "+h.from+" → "+h.to+" (updated "+h.on+")","calendar-event"));if(!all.length)history.append(el("div","Renew a record to see its previous date here.","empty"));};
function openRecord(r){editing=r?.id||null;$("#record-form").reset();$("#dialog-title").textContent=r?"Edit record":"Add example record";$("#edit-name").value=r?.name||"";$("#edit-owner").value=r?.owner||"";$("#edit-entity").value=r?.entity||"Company";$("#edit-type").value=r?.type||"Document";$("#edit-date").value=r?.date||offset(30);$("#edit-reminder").value=r?.reminder??30;$("#record-dialog").showModal();}
function openRenew(r){renewing=r.id;$("#renew-name").textContent=r.name;$("#renew-date").value=offset(365);$("#renew-dialog").showModal();}
$("#record-form").addEventListener("submit",e=>{e.preventDefault();let previous=records.find(x=>x.id===editing);let r={id:editing||crypto.randomUUID?.()||String(Date.now()),name:$("#edit-name").value.trim(),owner:$("#edit-owner").value.trim(),entity:$("#edit-entity").value,type:$("#edit-type").value,date:$("#edit-date").value,reminder:Number($("#edit-reminder").value),history:previous?.history||[]};if(!r.name||!r.owner||!r.date)return;if(editing)records=records.map(x=>x.id===editing?r:x);else records.push(r);persist();$("#record-dialog").close();draw();notify("Saved to this browser. No email is scheduled.");});
$("#renew-form").addEventListener("submit",e=>{e.preventDefault();let r=records.find(x=>x.id===renewing),date=$("#renew-date").value;if(!r||!date)return;r.history=[...(r.history||[]),{from:r.date,to:date,on:iso(today())}];r.date=date;persist();$("#renew-dialog").close();draw();notify("Renewal recorded.");});
root.querySelectorAll("[data-close]").forEach(b=>b.addEventListener("click",()=>b.closest("dialog").close()));
$("#add-record").addEventListener("click",()=>openRecord());
$("#record-search").addEventListener("input",draw);$("#record-filter").addEventListener("change",draw);
root.querySelectorAll("[data-view]").forEach(b=>b.addEventListener("click",()=>{view=b.dataset.view;root.querySelectorAll("[data-view]").forEach(x=>x.classList.toggle("active",x===b));root.querySelectorAll("[data-panel]").forEach(x=>x.hidden=x.dataset.panel!==view);$("#demo-title").textContent=b.textContent.trim();}));
$("#reset-demo").addEventListener("click",()=>{if(confirm("Reset your local demo to the sample records?")){records=initial();persist();$("#record-search").value="";$("#record-filter").value="";draw();notify("Demo reset.");}});
const quote=v=>{v=String(v??"");if(/^[=+\-@\t\r]/.test(v))v="'"+v;return '"'+v.replaceAll('"','""')+'"';};
const dl=(content,name,type)=>{let url=URL.createObjectURL(new Blob([content],{type}));let a=document.createElement("a");a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);};
$("#export-csv").addEventListener("click",()=>dl([["Record","Owner","Entity","Category","Expiry date","Reminder days"],...currentRows().map(r=>[r.name,r.owner,r.entity,r.type,r.date,r.reminder])].map(r=>r.map(quote).join(",")).join("\r\n"),"expirytrackpro-records.csv","text/csv;charset=utf-8"));
const ical=v=>String(v).replaceAll("\\","\\\\").replaceAll("\n","\\n").replaceAll(",","\\,").replaceAll(";","\\;");
$("#export-calendar").addEventListener("click",()=>dl(["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//ExpiryTrackPro//Demo//EN",...records.flatMap(r=>["BEGIN:VEVENT","UID:"+r.id+"@expirytrackpro.com","DTSTAMP:"+new Date().toISOString().replace(/[-:]/g,"").replace(/\.\d{3}Z/,"Z"),"DTSTART;VALUE=DATE:"+r.date.replaceAll("-",""),"SUMMARY:"+ical(r.name),"DESCRIPTION:"+ical("Owner: "+r.owner),"END:VEVENT"]),"END:VCALENDAR"].join("\r\n"),"expirytrackpro-deadlines.ics","text/calendar"));
function parseCSV(text){let rows=[],row=[],cell="",q=false;for(let i=0;i<text.length;i++){let c=text[i];if(q&&c==='"'&&text[i+1]==='"'){cell+='"';i++;}else if(c==='"'){q=!q;}else if(!q&&c===','){row.push(cell);cell="";}else if(!q&&c==='\n'){row.push(cell.replace(/\r$/,""));rows.push(row);row=[];cell="";}else cell+=c;}if(q)throw Error("Unclosed quote in CSV");if(cell||row.length){row.push(cell.replace(/\r$/,""));rows.push(row);}return rows;}
$("#import-file").addEventListener("change",async e=>{let input=e.target,file=input.files[0];if(!file)return;try{if(file.size>300000)throw Error("Choose a CSV smaller than 300 KB.");let rows=parseCSV((await file.text()).replace(/^\uFEFF/,""));let head=rows.shift()?.map(x=>x.trim().toLowerCase());let expected=["record","owner","entity","category","expiry date","reminder days"];if(!head||expected.some(x=>!head.includes(x)))throw Error("Use the CSV exported from this demo (six required headers).");let newRows=rows.filter(row=>row.some(x=>x.trim())).map((row,i)=>{let [name,owner,entity,type,date,reminder]=expected.map(x=>row[head.indexOf(x)]?.trim());if(!name||!owner||!/^\d{4}-\d{2}-\d{2}$/.test(date||"")||!Number.isFinite(Date.parse(date))||iso(new Date(date))!==date||!Number.isInteger(Number(reminder))||Number(reminder)<0||Number(reminder)>365)throw Error("Invalid record on CSV row "+(i+2));return {id:crypto.randomUUID?.()||Date.now()+"-"+i,name,owner,entity:entity||"Company",type:type||"Document",date,reminder:Number(reminder),history:[]};});if(records.length+newRows.length>500)throw Error("The local demo supports up to 500 records.");records.push(...newRows);persist();draw();notify(newRows.length+" example records imported.");}catch(err){notify(err.message);}finally{input.value="";}});
draw();
})();
