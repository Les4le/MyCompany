import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Activity, Building2, Users, FolderKanban, ListTodo, Handshake, RefreshCw, Plus, Trash2, Wifi, WifiOff, Search, Code2, Server, Zap } from 'lucide-react';
import './style.css';

const API = 'http://127.0.0.1:8000/api';
const resources = {
  departments: { title: 'Відділи', singular: 'відділ', icon: Building2, fields: [
    {name:'name', label:'Назва відділу', required:true}, {name:'description', label:'Опис', type:'textarea'}, {name:'location', label:'Розташування'}
  ], columns:['id','name','location'] },
  employees: { title: 'Працівники', singular: 'працівника', icon: Users, fields: [
    {name:'first_name',label:'Ім’я',required:true}, {name:'last_name',label:'Прізвище',required:true}, {name:'email',label:'Email',type:'email',required:true}, {name:'position',label:'Посада',required:true}, {name:'department',label:'Відділ',type:'relation',source:'departments',required:true}
  ], columns:['id','first_name','last_name','position','department_name','email'] },
  projects: { title: 'Проєкти', singular: 'проєкт', icon: FolderKanban, fields: [
    {name:'name',label:'Назва проєкту',required:true}, {name:'description',label:'Опис',type:'textarea'}, {name:'start_date',label:'Дата початку',type:'date',required:true}, {name:'end_date',label:'Дата завершення',type:'date'}, {name:'status',label:'Статус',type:'select',options:[['planned','Запланований'],['active','Активний'],['completed','Завершений']]}
  ], columns:['id','name','start_date','end_date','status'] },
  tasks: { title: 'Завдання', singular: 'завдання', icon: ListTodo, fields: [
    {name:'title',label:'Назва завдання',required:true}, {name:'description',label:'Опис',type:'textarea'}, {name:'due_date',label:'Кінцевий термін',type:'date'}, {name:'status',label:'Статус',type:'select',options:[['new','Нове'],['in_progress','У роботі'],['done','Виконано']]}, {name:'project',label:'Проєкт',type:'relation',source:'projects',required:true}
  ], columns:['id','title','project_name','due_date','status'] },
  clients: { title: 'Клієнти', singular: 'клієнта', icon: Handshake, fields: [
    {name:'company_name',label:'Компанія',required:true}, {name:'contact_name',label:'Контактна особа',required:true}, {name:'email',label:'Email',type:'email',required:true}, {name:'phone',label:'Телефон',required:true}
  ], columns:['id','company_name','contact_name','email','phone'] }
};
const labels = {id:'ID',name:'Назва',location:'Розташування',first_name:'Ім’я',last_name:'Прізвище',position:'Посада',department_name:'Відділ',email:'Email',start_date:'Початок',end_date:'Завершення',status:'Статус',title:'Завдання',project_name:'Проєкт',due_date:'Термін',company_name:'Компанія',contact_name:'Контактна особа',phone:'Телефон'};
const statusText = {planned:'Запланований',active:'Активний',completed:'Завершений',new:'Нове',in_progress:'У роботі',done:'Виконано'};

function App(){
  const [active,setActive] = useState('departments');
  const [data,setData] = useState({});
  const [query,setQuery] = useState('');
  const [form,setForm] = useState({});
  const [loading,setLoading] = useState(false);
  const [online,setOnline] = useState(false);
  const [message,setMessage] = useState('Підключення до Django API…');
  const [error,setError] = useState('');
  const [busy,setBusy] = useState(false);

  const request = useCallback(async (path, options={})=>{
    const response = await fetch(`${API}/${path}/`, {headers:{'Content-Type':'application/json',...(options.headers||{})},...options});
    const body = response.status === 204 ? null : await response.json().catch(()=>({}));
    if(!response.ok) throw new Error(Object.entries(body||{}).map(([k,v])=>`${k}: ${Array.isArray(v)?v.join(', '):v}`).join(' · ') || `HTTP ${response.status}`);
    return body;
  },[]);

  const loadAll = useCallback(async()=>{
    setLoading(true); setError('');
    try{
      const entries = await Promise.all(Object.keys(resources).map(async key=>[key, await request(key)]));
      setData(Object.fromEntries(entries)); setOnline(true); setMessage('З’єднання активне · Django REST Framework');
    }catch(e){setOnline(false);setMessage('Немає з’єднання з Django');setError(e.message);}
    finally{setLoading(false);}
  },[request]);
  useEffect(()=>{loadAll();},[loadAll]);

  const current = resources[active];
  const rows = data[active] || [];
  const filtered = useMemo(()=>rows.filter(row=>Object.values(row).join(' ').toLowerCase().includes(query.toLowerCase())),[rows,query]);
  const count = key => (data[key]||[]).length;
  const updateField = (name,value)=>setForm(old=>({...old,[name]:value}));

  async function createRecord(e){
    e.preventDefault(); setBusy(true); setError('');
    try{await request(active,{method:'POST',body:JSON.stringify(form)});setForm({});setMessage(`Запис успішно додано до таблиці «${current.title}»`);await loadAll();}
    catch(e){setError(e.message);}
    finally{setBusy(false);}
  }
  async function deleteRecord(id){
    if(!window.confirm('Видалити цей запис?')) return;
    setError('');
    try{await request(`${active}/${id}`,{method:'DELETE'});setMessage('Запис видалено');await loadAll();}
    catch(e){setError(e.message);}
  }
  const stats=[['departments','Відділи',Building2],['employees','Працівники',Users],['projects','Проєкти',FolderKanban],['tasks','Завдання',ListTodo],['clients','Клієнти',Handshake]];

  return <div className="shell">
    <header className="topbar"><div className="brand"><div className="brand-icon"><Building2 size={21}/></div><div><b>MY<span>COMPANY</span></b><small>REACT CLIENT // DJANGO API</small></div></div><div className={`connection ${online?'online':'offline'}`}><span className="pulse"/>{online?<Wifi size={15}/>:<WifiOff size={15}/>} {online?'API CONNECTED':'API DISCONNECTED'}</div></header>
    <main>
      <section className="hero"><div><div className="eyebrow"><span/> COMPANY MANAGEMENT SYSTEM</div><h1>Керуйте компанією<span>.</span></h1><p>Окремий React-клієнт, який отримує та надсилає дані до локального Django REST API.</p></div><div className="hero-mark"><Code2 size={58}/><span>01 / CLIENT</span></div></section>
      <section className="statusline"><div className="status-left"><Activity size={17}/><span>{message}</span></div><button className="icon-button" onClick={loadAll} title="Оновити дані"><RefreshCw size={16} className={loading?'spin':''}/></button></section>
      {error&&<div className="error">{error}</div>}
      <section className="stats">{stats.map(([key,title,Icon],i)=><button key={key} className={`stat ${active===key?'selected':''}`} onClick={()=>{setActive(key);setQuery('');setForm({});}}><div className="stat-top"><Icon size={18}/><span>0{i+1}</span></div><strong>{count(key)}</strong><small>{title}</small></button>)}</section>
      <section className="workspace">
        <div className="panel table-panel"><div className="panel-head"><div><div className="eyebrow">DATABASE // TABLE VIEW</div><h2>{current.title}</h2></div><span className="counter">{filtered.length} RECORDS</span></div>
          <div className="toolbar"><div className="search"><Search size={16}/><input value={query} onChange={e=>setQuery(e.target.value)} placeholder="Пошук у таблиці..."/></div><button className="refresh" onClick={loadAll}><RefreshCw size={15}/> Оновити</button></div>
          <div className="table-wrap"><table><thead><tr>{current.columns.map(c=><th key={c}>{labels[c]||c}</th>)}<th>Дія</th></tr></thead><tbody>
            {filtered.map(row=><tr key={row.id}>{current.columns.map(c=><td key={c}>{c==='status'?<span className={`tag ${row[c]}`}>{statusText[row[c]]||row[c]}</span>:row[c]??'—'}</td>)}<td><button className="delete" onClick={()=>deleteRecord(row.id)} title="Видалити"><Trash2 size={15}/></button></td></tr>)}
            {!filtered.length&&<tr><td className="empty" colSpan={current.columns.length+1}>{online?'Записів поки немає. Додайте перший праворуч.':'Запустіть Django-сервер, щоб завантажити дані.'}</td></tr>}
          </tbody></table></div>
          <div className="table-foot"><span><span className="live-dot"/> LIVE DATA FROM SQLITE</span><span>GET · DELETE</span></div>
        </div>
        <aside className="panel form-panel"><div className="panel-head"><div><div className="eyebrow">API // CREATE RESOURCE</div><h2><Plus size={20}/> Новий запис</h2></div></div><p className="form-intro">Заповніть поля — React надішле POST-запит до Django API.</p>
          <form onSubmit={createRecord}>{current.fields.map(field=><label className="field" key={field.name}><span>{field.label}{field.required?' *':''}</span>
            {field.type==='textarea'?<textarea required={field.required} value={form[field.name]||''} onChange={e=>updateField(field.name,e.target.value)} rows="3"/>:
            field.type==='select'?<select required={field.required} value={form[field.name]??field.options[0][0]} onChange={e=>updateField(field.name,e.target.value)}>{field.options.map(([v,l])=><option key={v} value={v}>{l}</option>)}</select>:
            field.type==='relation'?<select required={field.required} value={form[field.name]||''} onChange={e=>updateField(field.name,e.target.value)}><option value="">Оберіть запис</option>{(data[field.source]||[]).map(item=><option key={item.id} value={item.id}>{item.name||item.title}</option>)}</select>:
            <input required={field.required} type={field.type||'text'} value={form[field.name]||''} onChange={e=>updateField(field.name,e.target.value)}/>}</label>)}
            <button className="submit" disabled={!online||busy}>{busy?'Надсилання...':<><Zap size={16}/> Надіслати POST-запит</>}</button>
          </form><div className="request-note"><Server size={15}/><span>POST {API}/{active}/</span></div>
        </aside>
      </section>
      <section className="how"><div className="how-title"><span className="eyebrow">HOW IT WORKS</span><h2>React ↔ Django</h2></div><div className="steps"><div><span>01</span><b>React UI</b><small>Користувач заповнює форму</small></div><div className="arrow">→</div><div><span>02</span><b>HTTP request</b><small>Fetch надсилає JSON через API</small></div><div className="arrow">→</div><div><span>03</span><b>Django REST</b><small>Serializer перевіряє дані</small></div><div className="arrow">→</div><div><span>04</span><b>SQLite</b><small>Запис зберігається в БД</small></div></div></section>
    </main><footer><span>MYCOMPANY / LOCAL DEVELOPMENT</span><span>VITE + REACT · DJANGO REST FRAMEWORK</span></footer>
  </div>
}

createRoot(document.getElementById('root')).render(<App/>);
