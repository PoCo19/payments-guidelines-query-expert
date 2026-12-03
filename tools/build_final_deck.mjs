// Editable final deck. Authoring-only: use the bundled Artifact Tool runtime.
import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const root=process.cwd(),out=path.join(root,'output/final'),tmp=path.join(root,'tmp/final-deck');
const deps=process.env.RUNTIME_NODE_MODULES,skill=process.env.PRESENTATIONS_SKILL;
if(!deps||!skill||!process.env.RUNTIME_PYTHON)throw new Error('Set RUNTIME_NODE_MODULES, RUNTIME_PYTHON and PRESENTATIONS_SKILL');
const {Presentation,PresentationFile}=await import(pathToFileURL(path.join(deps,'@oai/artifact-tool/dist/artifact_tool.mjs')));
const {defineLayoutSlot,fillLayoutSlot,addSlideNumber}=await import(pathToFileURL(path.join(skill,'container_tools/native_layout_slots.mjs')));
const {finalizePresentation,makeSpeakerNotesParagraphs}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')));
const d=JSON.parse(await fs.readFile(path.join(out,'presentation_content.json'),'utf8'));
await fs.mkdir(tmp,{recursive:true});
const p=Presentation.create({slideSize:{width:1280,height:720}}),green='#235443',ink='#172923',muted='#53635D',pale='#EDF2EE';
const font='Arial';
const style=(pt,color=ink,bold=false)=>({fontSize:`${pt}pt`,typeface:font,color,bold,alignment:'left',verticalAlignment:'top',autoFit:'none',insets:{left:0,right:0,top:0,bottom:0}});
function rect(s,x,y,w,h,fill){return s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{fill:'none',width:0}});}
function text(s,t,x,y,w,h,pt=20,color=ink,bold=false,name='Body'){
 const sh=s.shapes.add({geometry:'textbox',name,position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
 sh.text=t;sh.text.style=style(pt,color,bold);return sh;
}
const master=p.masters.add('Final body master');
addSlideNumber(master,{position:{left:1190,top:676,width:40,height:20},style:style(10,muted)});
const layout=p.layouts.add('Final body');layout.setParentLayoutId(master.id);
const titleSlot=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:66,top:44,width:1150,height:57},style:style(30,ink,true)});
const subSlot=defineLayoutSlot(layout,{name:'Subtitle',type:'subtitle',index:1,position:{left:68,top:112,width:1130,height:60},style:style(17,muted)});
function table(s,values){
 const widths=values[0].length===4?[425,230,275,210]:[600,240,300];
 const t=s.tables.add({rows:values.length,columns:values[0].length,left:70,top:210,width:1140,height:values.length*58,columnWidths:widths,values});
 t.borders.assign({style:'solid',fill:'#D9E1DC',width:1});
 for(let r=0;r<values.length;r++)for(let c=0;c<values[r].length;c++){
   const cell=t.getCell(r,c);cell.fill=r===0?green:(r%2?pale:'#FFFFFF');
   cell.text.style={...style(17,r===0?'#FFFFFF':ink,r===0),verticalAlignment:'middle',alignment:c===0?'left':'right',insets:{left:12,right:12,top:7,bottom:7}};
 }
}
for(let i=0;i<d.slides.length;i++){
 const item=d.slides[i],s=i===0?p.slides.add():p.slides.add({layoutId:layout.id});s.background.fill='#FFFFFF';
 if(i===0){
   rect(s,0,0,1280,7,green);
   text(s,'AI/ML in Practice  /  Final capstone',90,127,1100,40,18,green,true);
   text(s,'Payments Guidelines\nQuery Expert',90,222,1100,170,46,ink,true,'Title');
   text(s,item.subtitle,92,414,1090,70,23,muted,false,'Subtitle');
   text(s,'T27',92,530,100,30,17,green,true);
   text(s,d.members.join(', '),92,574,1100,60,16,muted);
   const date=text(s,d.date,92,652,1000,25,12,muted);date.text.style={...style(12,muted),italic:true};
 }else{
   fillLayoutSlot(s,titleSlot,item.title);fillLayoutSlot(s,subSlot,item.subtitle);
   if(item.kind==='columns'){
     item.sections.forEach(([h,b],j)=>{const x=70+j*590;text(s,h,x,210,535,50,22,green,true,'Panel heading');rect(s,x,264,535,1,'#CCD8D0');text(s,b,x,294,535,320,21,ink);});
   }else if(item.kind==='flow'){
     item.flows.forEach((row,j)=>{
       const y=212+j*142;text(s,row[0],70,y,120,50,18,green,true,'Panel heading');
       row.slice(1).forEach((v,k)=>{const x=208+k*250;rect(s,x,y,228,78,pale);text(s,v,x+14,y+22,200,45,18,ink,true);if(k<3){text(s,'\u2192',x+229,y+20,22,35,17,green);}});
     });
     text(s,item.body.join('\n\n'),70,item.flows.length===2?520:370,1140,item.flows.length===2?120:240,19,muted);
   }else if(item.kind==='data'){
     item.values.forEach(([label,value],j)=>{const x=70+j*290;text(s,value,x,222,260,75,39,green,true);text(s,label,x,308,260,55,17,muted);});
     rect(s,70,387,1140,1,'#CCD8D0');text(s,item.body.join('\n\n'),70,420,1140,230,20);
   }else if(item.kind==='screenshot'){
     s.images.add({blob:new Uint8Array(await fs.readFile(path.join(out,item.image))),contentType:'image/jpeg',alt:'Actual OC242 question, generated answer and selected S10 source in Payments Research Desk',fit:'contain',position:{left:164,top:164,width:950,height:470}});
     text(s,item.body.join(' '),70,640,1135,30,13,muted);
   }else if(item.kind==='table'){
     table(s,item.table);text(s,item.body.join('\n\n'),70,222+item.table.length*58,1130,Math.min(128,660-(222+item.table.length*58)),16,muted);
   }
   text(s,'Source: current product implementation and final development evaluation, 3 December 2026',70,680,1100,20,9,muted);
 }
 s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:[item.notes],sources:item.sources});
}
for(const [i,s] of p.slides.items.entries()){
 const image=await p.export({slide:s,format:'png',scale:1.5});
 await fs.writeFile(path.join(tmp,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await image.arrayBuffer()));
}
const candidate=path.join(tmp,'candidate.pptx');await(await PresentationFile.exportPptx(p)).save(candidate);
await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath:path.join(out,'Payments_Guidelines_Query_Expert_Final_Slides.pptx'),
 pythonExecutable:process.env.RUNTIME_PYTHON,
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 explicitTotalSlideCount:12,requiredNativeTableOwnerSlides:[9,10],fontPolicy:{basis:'design',families:[font]},
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--require-native-table-slide','9','--require-native-table-slide','10'],verifyArtifactToolImport:true,
 receiptPath:path.join(tmp,'validation.json')});
console.log('Final deck exported and validated');
