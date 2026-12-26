// Revisa enlaces internos, atajos (va) y archivos que faltan. Uso: node herramientas/enlaces.js
global.window={};require("../assets/manifest.js");const I=new Set(),VA=new Set();(function w(n){n.forEach(x=>{I.add(x.id);if(x.va){VA.add(x.id);if(!x.va[0])console.log('va?',x.id)}if(x.children)w(x.children)})})(window.WIKI.tree);
const fs=require("fs"),p=require("path"),C=p.join(__dirname,"..","content");function f(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{const q=p.join(d,e.name);return e.isDirectory()?f(q):/\.(md|html)$/.test(q)?[q]:[]})}
let bad=[],n=0,self=[];for(const x of f(C)){const id=x.slice(C.length+1).replace(/\.\w+$/,""),t=fs.readFileSync(x,"utf8"),re=/(?:\]\(|href=")#\/([^)"\s]+)[)"]/g;if(!I.has(id))bad.push("sin menú: "+id);let m;while(m=re.exec(t)){n++;if(!I.has(m[1]))bad.push(id+" → #/"+m[1]);if(m[1]===id)self.push(id)}}
const N={};(function w(n){n.forEach(x=>{N[x.id]=x;x.children&&w(x.children)})})(window.WIKI.tree);
for(const i of VA){const [a,h]=N[i].va;const t=fs.readFileSync(C+"/"+a+".md","utf8");if(h&&!t.split("\n").some(l=>/^#+ /.test(l)&&l.replace(/^#+ /,"").startsWith(h)))bad.push("va sin encabezado: "+i)}
for(const i of I)if(!VA.has(i)&&!fs.existsSync(C+"/"+i+".md")&&!fs.existsSync(C+"/"+i+".html"))console.log("sin archivo:",i);
console.log(n+" enlaces",bad.length?bad.join("\n"):"OK","a sí misma:",self.join(" "))
