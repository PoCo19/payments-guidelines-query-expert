"use strict";
// Shared product shell; icons are the vendored Feather library, not custom paths.
function deskIcon(name){return typeof DeskIcons==='undefined'?'':DeskIcons[name].replace('<svg ','<svg aria-hidden="true" focusable="false" ');}
function productNavigation(workbench=false) {
 const view=(id,label,icon)=>workbench?`<a class="nav" href="/?view=${id}">${deskIcon(icon)}<span>${label}</span></a>`:`<button class="nav" data-view="${id}">${deskIcon(icon)}<span>${label}</span></button>`;
 return `<div class="workspace-label">WORKSPACE</div><nav aria-label="Main navigation">
 ${view('explore','Ask a question','message-square')}
 <a class="nav" data-area="impact" href="/work?kind=impact">${deskIcon('columns')}<span>Understand a change</span></a>
 <a class="nav" data-area="saved" href="/work">${deskIcon('bookmark')}<span>Saved work</span></a>
 ${view('library','Document library','book-open')}${view('monitor','Source updates','refresh-cw')}
 <details class="tools-menu"><summary>${deskIcon('settings')}Manage library &amp; tools</summary>${view('intake','Add documents','plus')}${view('review','Source review','book-open')}${view('experiments','Retrieval checks','columns')}</details>
 ${view('about','About this project','info')}</nav>
 ${!workbench?'<section id="desk-conversations" aria-label="Conversations"><div class="thread-heading"><span>CONVERSATIONS</span><button id="desk-new-thread" aria-label="New conversation">'+deskIcon('plus')+'</button></div><div id="desk-thread-list"></div></section>':''}
 <div class="sidebar-bottom">Local workspace</div>`;
}
if(typeof document!=="undefined"){
 document.body.classList.add('research-desk');
 document.getElementById('product-navigation').innerHTML=productNavigation(document.body.classList.contains('workbench'));
 document.body.insertAdjacentHTML('afterbegin',`<a class="skip-link" href="#main-content">Skip to content</a><div class="desk-masthead"><button id="desk-menu" aria-label="Toggle navigation" aria-controls="product-navigation" aria-expanded="false">${deskIcon('menu')}</button><a class="desk-brand" href="/" aria-label="NPCI Circular Intelligence home"><span class="brand-mark">nc<span>•</span></span><span>NPCI Circular<br>Intelligence</span></a><span class="desk-product">Research Desk</span><span class="preview-label">UI preview · separate data</span></div>`);
}
if(typeof module!=="undefined")module.exports={productNavigation};
