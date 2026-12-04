import {useState} from 'react';
import {jsx as h,jsxs as hh} from 'react/jsx-runtime';
import {useAppApi} from '@kirocrew/app-sdk';
const BASE='/api/apps/do-tank-release-lab';
const SAMPLE=JSON.stringify([{id:'R1',version:'1.0',source:'doc-A',state:'published'}],null,2);
export default function ReleaseLab(){
 const api=useAppApi(),[text,setText]=useState(SAMPLE),[result,setResult]=useState(null),[status,setStatus]=useState('Démonstration : aucun modèle ni publication externe.');
 const run=async(save)=>{try{const payload={records:JSON.parse(text),...(save?{expected_hash:result?.input_hash}:{})};const data=await api.post(BASE+(save?'/draft':'/preview'),payload);setResult(data);setStatus(data.state==='draft_saved'?'Brouillon local sauvegardé.':'Prévisualisation prête.')}catch(e){setStatus(e.message||String(e))}};
 return hh('main',{style:{maxWidth:900,padding:24,color:'var(--text)'},children:[h('h1',{children:'Release Lab'}),h('p',{role:'status',children:status}),h('textarea',{'aria-label':'Entrées JSON',value:text,onChange:e=>{setText(e.target.value);setResult(null)},style:{width:'100%',minHeight:220,fontFamily:'monospace'}}),h('button',{onClick:()=>run(false),children:'Prévisualiser'}),h('button',{disabled:!result,onClick:()=>run(true),children:'Créer le brouillon local'}),h('pre',{style:{whiteSpace:'pre-wrap'},children:result?.report||'Aucune prévisualisation.'}),h('small',{children:result?.reference||''})]});
}
