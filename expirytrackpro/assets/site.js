(() => {
 const toggle=document.querySelector(".menu-toggle"), nav=document.querySelector(".nav-links");
 if(toggle&&nav)toggle.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.textContent=open?"Close":"Menu";});
 document.querySelectorAll(".nav-group").forEach(group=>group.addEventListener("toggle",()=>{if(group.open)document.querySelectorAll(".nav-group").forEach(other=>{if(other!==group)other.open=false;});}));
 document.addEventListener("click",e=>{if(!e.target.closest(".nav-group"))document.querySelectorAll(".nav-group").forEach(group=>group.open=false);});
 const filter=document.querySelector("[data-directory-filter]");
 if(filter){filter.addEventListener("input",()=>{const q=filter.value.toLowerCase().trim();document.querySelectorAll("[data-directory-item]").forEach(el=>el.hidden=!el.textContent.toLowerCase().includes(q));});}
 const copy=document.querySelector("[data-draft-form]");
 if(copy){copy.addEventListener("submit",async e=>{e.preventDefault();let data=new FormData(copy);let draft="Subject: "+data.get("topic")+"\n\n"+data.get("message")+"\n\nName: "+data.get("name")+"\nReply email: "+data.get("email");let output=document.querySelector("#draft");output.value=draft;output.hidden=false;output.focus();output.select();try{await navigator.clipboard.writeText(draft);document.querySelector("#draft-status").textContent="Draft copied. It has not been sent."}catch{document.querySelector("#draft-status").textContent="Draft prepared. Copy it manually; it has not been sent."}});}
})();
