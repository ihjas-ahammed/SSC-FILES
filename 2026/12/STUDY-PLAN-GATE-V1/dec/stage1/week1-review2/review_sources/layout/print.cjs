const fs = require("fs");
const [modulePath, chrome, profile, source, pdf, manifest] = process.argv.slice(2);

async function run() {
  const { chromium } = require(modulePath);
  const browser = await chromium.launchPersistentContext(profile, {
    executablePath: chrome, headless: true,
    args: ["--no-sandbox","--disable-dev-shm-usage","--disable-crash-reporter","--allow-file-access-from-files"],
  });
  try {
    const page = await browser.newPage();
    await page.goto(source, {waitUntil:"load",timeout:90000});
    const result = await page.evaluate(async () => {
      const store = document.getElementById("store");
      const main = document.querySelector("main");
      const two = document.body.classList.contains("two");
      // Keep the vocabulary reference ahead of the first new analogy.
      const vocab = [...store.querySelectorAll("h3")].find(x => x.textContent.startsWith("Vocabulary Reference"));
      const vocabTable = vocab.nextElementSibling;
      const analogy = vocab.closest("article").querySelector(".tryhead");
      vocab.textContent = "Vocabulary reference";
      analogy.before(vocab, vocabTable);
      for (const f of store.querySelectorAll(".formula")) {
        try {
          katex.render(f.dataset.tex, f,{displayMode:f.tagName==="DIV",output:"html",throwOnError:true,strict:"ignore"});
        } catch(err) {throw new Error(f.dataset.tex+" : "+err.message)}
      }
      await Promise.all([...document.images].map(async im=>{
        await im.decode().catch(()=>{throw Error("Unreadable image: "+im.src)});
      }));
      await document.fonts.ready;
      for (const ul of store.querySelectorAll("ul")) {
        if (/^\([A-D]\)/.test(ul.firstElementChild.textContent.trim())) ul.classList.add("oplist");
      }
      // Print the long vocabulary table in short sections with repeated column labels.
      const rows = [...vocabTable.tBodies[0].rows];
      const pairs = rows.flatMap(row=>[[...row.cells].slice(0,2),[...row.cells].slice(2)]);
      pairs.sort((a,b)=>a[0].textContent.localeCompare(b[0].textContent));
      const cols = two ? 2 : 4;
      for (let i=0;i<pairs.length;i+=(cols/2)*6) {
        const table=document.createElement("table");
        table.innerHTML="<thead><tr>"+("<th>Word</th><th>Meaning in context</th>").repeat(cols/2)+"</tr></thead>";
        const tbody=table.createTBody();
        for(let j=i;j<Math.min(pairs.length,i+cols*3);j+=cols/2){
          const tr=tbody.insertRow();
          for(const pair of pairs.slice(j,j+cols/2)) for(const td of pair) tr.append(td);
        }
        vocabTable.before(table);
      }
      vocabTable.remove();

      let column, columns=[], pageNum=2, colIndex, header, label="";
      const groupsByDay=new Map();
      let part;
      const starts={}, positions={contents:[2,0,0]}, metrics=[];
      function newPage() {
        const sheet=document.createElement("section");
        sheet.className="sheet";sheet.dataset.part=part;
        sheet.innerHTML='<div class="running"><b>GATE DA &nbsp;/&nbsp; WEEK 1</b><span></span></div><div class="columns"></div><footer><a href="#contents">Weekend review &nbsp;·&nbsp; Contents</a><b></b></footer>';
        sheet.querySelector("footer b").textContent=++pageNum;
        header=sheet.querySelector(".running span");header.textContent=label;
        const holder=sheet.querySelector(".columns");columns=[];
        for(let i=0;i<(two?2:1);i++) {
          const col=document.createElement("div");col.className="col";holder.append(col);columns.push(col);
        }
        main.append(sheet);colIndex=0;column=columns[0];
      }
      function nextCol() {
        if(colIndex+1<columns.length) column=columns[++colIndex];
        else newPage();
      }
      function fitMath(el) {
        for(const f of el.querySelectorAll(".formula")) {
          if(f.dataset.sized) continue;
          const room=f.parentElement.getBoundingClientRect().width;
          if(!room) continue;
          // Inline KaTeX can break at relation and binary operators. Size only an
          // indivisible run such as a matrix or an aligned multi-line derivation.
          let max=0;
          for(const chunk of f.querySelectorAll(":scope > .katex > .katex-html > .base,:scope > .katex-display > .katex > .katex-html > .base")) {
            max=Math.max(max,chunk.getBoundingClientRect().width);
          }
          if(max>room-4) f.style.fontSize=Math.min(1,(room-5)/max)+"em";
          f.dataset.sized="1";
        }
      }
      function bottom(el) {
        return el.getBoundingClientRect().bottom+parseFloat(getComputedStyle(el).marginBottom);
      }
      function appendGroup(nodes) {
        const hadContent=column.children.length>0;
        for(const node of nodes){column.append(node);fitMath(node)}
        if(bottom(nodes.at(-1))>column.getBoundingClientRect().bottom-.75 && hadContent){
          nodes.forEach(n=>n.remove());nextCol();nodes.forEach(n=>column.append(n));
        }
        if(bottom(nodes.at(-1))>column.getBoundingClientRect().bottom+1) {
          throw Error("Content taller than column at "+nodes[0].textContent.slice(0,160));
        }
        groupsByDay.get(part).push(nodes);
        for(const node of nodes) {
          node.dataset.reading=label;
          if(node.id) {
            starts[node.id]=pageNum;
            const rect=node.getBoundingClientRect(), sheet=column.closest(".sheet").getBoundingClientRect();
            positions[node.id]=[pageNum,0,(rect.top-sheet.top)*.75-8];
          }
          if(node.classList.contains("readhead")&&column.firstElementChild===node && colIndex===0) header.textContent=label;
        }
      }
      for(const article of [...store.querySelectorAll("article")]){
        label=article.dataset.label;
        const id=article.dataset.id;
        part=id==="checks"?"checks":id.split("-")[1].split(".")[0];
        if(!groupsByDay.has(part)) groupsByDay.set(part,[]);
        if(!column||id.endsWith(".1")||id==="checks") newPage();
        const nodes=[...article.children];
        // Split long lists between items, while keeping short multiple-choice lists intact.
        const chunks=nodes.flatMap(el=>{
          if(!["UL","OL"].includes(el.tagName)||el.classList.contains("oplist")) return [el];
          return [...el.children].map((li,i)=>{
            const list=el.cloneNode(false);if(el.tagName==="OL")list.start=i+1;
            list.style.marginBottom="0.7mm";list.append(li);return list;
          });
        });
        let pending=[];
        for(const el of chunks) {
          pending.push(el);
          if(el.classList.contains("readhead")||/^H[234]$/.test(el.tagName)) continue;
          if (el.tagName==="P" && !el.textContent.trim()) continue;
          appendGroup(pending);pending=[];
        }
        if(pending.length)appendGroup(pending);
      }
      // Balance each day's existing pages. A least-squares line-break pass
      // avoids pushing a handful of drills onto an otherwise empty last page.
      for (const [day,groups] of groupsByDay) {
        const cols=[...main.querySelectorAll('.sheet[data-part="'+day+'"] .col')];
        const original=cols.map(col=>[...col.children]);
        const heights=groups.map(group=>group.reduce((sum,n)=>{
          const css=getComputedStyle(n);
          return sum+n.getBoundingClientRect().height+parseFloat(css.marginTop)+parseFloat(css.marginBottom);
        },0));
        const total=heights.reduce((a,b)=>a+b,0), ideal=total/cols.length;
        const limit=cols[0].clientHeight-5;
        const n=groups.length;
        const dp=Array.from({length:cols.length+1},()=>Array(n+1).fill(Infinity));
        const previous=dp.map(row=>row.map(()=>-1));
        dp[0][0]=0;
        for (let c=1;c<=cols.length;c++) {
          for(let end=c;end<=n;end++) {
            let h=0;
            for(let start=end-1;start>=c-1;start--){
              h+=heights[start];
              if(h>limit) break;
              // Prefer to bring the prompt or a section title to the new column.
              const first=groups[start][0];
              const separation=first.matches(".readhead,h2,h3,.example,.definition") ? 0 :
                first.matches("figure,.oplist") ? 1700 : 260;
              const score=dp[c-1][start]+(h-ideal)**2+separation;
              if(score<dp[c][end]) {dp[c][end]=score;previous[c][end]=start;}
            }
          }
        }
        if(!Number.isFinite(dp[cols.length][n]))continue;
        let end=n;
        for(let c=cols.length;c>0;c--) {
          const start=previous[c][end];
          cols[c-1].append(...groups.slice(start,end).flat());
          end=start;
        }
        if(cols.some(col=>bottom(col.lastElementChild)>col.getBoundingClientRect().bottom-.5)){
          cols.forEach((col,i)=>col.append(...original[i]));
        }
      }
      for(const sheet of main.querySelectorAll(".sheet[data-part]")){
        const page=Number(sheet.querySelector("footer b").textContent);
        const start=sheet.querySelector(".col").firstElementChild;
        if(start)sheet.querySelector(".running span").textContent=start.dataset.reading;
        for(const node of sheet.querySelectorAll(".col > [id]")){
          starts[node.id]=page;
          positions[node.id]=[page,0,(node.getBoundingClientRect().top-sheet.getBoundingClientRect().top)*.75-8];
        }
      }
      store.remove();
      for(const link of document.querySelectorAll("a[href^='#']")){
        const id=link.getAttribute("href").slice(1);
        if(link.closest(".toc"))link.querySelector("i").textContent=starts[id];
        if(link.classList.contains("keyref"))link.textContent="Check · p. "+starts[id];
        link.href=location.href+"#"+id;
      }
      for(const col of document.querySelectorAll(".col")){
        if(col.lastElementChild) metrics.push(Math.round((bottom(col.lastElementChild)-col.getBoundingClientRect().top)/col.clientHeight*100));
      }
      // Reject text running into a gutter or margin, including nested math and code.
      const wide=[];
      for(const col of document.querySelectorAll(".col")){
        const bounds=col.getBoundingClientRect();
        const txt=document.createTreeWalker(col,NodeFilter.SHOW_TEXT);
        while(txt.nextNode()){
          const node=txt.currentNode;
          if(!node.textContent.trim()) continue;
          const r=new Range();r.selectNodeContents(node);
          for(const box of r.getClientRects()) if(box.width && (box.right>bounds.right+1.5||box.left<bounds.left-1.5)){
            wide.push([Math.round(box.right-bounds.right),node.textContent.slice(0,60),node.parentElement.closest(".formula")?.dataset.tex]);
          }
        }
      }
      return {pages:pageNum,starts,positions,metrics,wide};
    });
    if(result.wide.length) throw Error("Text crossed a column edge: "+JSON.stringify(result.wide.slice(0,6)));
    fs.writeFileSync(manifest,JSON.stringify(result));
    await page.pdf({path:pdf,preferCSSPageSize:true,printBackground:true,tagged:false,timeout:180000});
  } finally {await browser.close();}
}
run().catch(e=>{console.error(e);process.exitCode=1;});
