/* Grupo Duralco · motor común de cotizadores por división (Mecatechn, Alidpart, Guacamaya).
   Cada página define window.COT (división, tipos de producto y sus campos) y carga este archivo.
   Envía al mismo script "Solicitudes Grupo Duralco" que usa /corebolt. */
(function(){
  var C=window.COT;
  var API='https://script.google.com/macros/s/AKfycbzvH9NaqBD5tebCbNEPKoB95Akv_5aLJEGtsTLUs8VZQ4TGU-UBazB1cnTntjngymREfQ/exec';
  var $=function(id){return document.getElementById(id);};
  function val(id){var e=$(id);return e?e.value.trim():'';}
  function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
  var cart=[],editIdx=-1,T=0;

  // ===== Tipos =====
  var tc=$('tcards');tc.className='tcards n'+C.types.length;
  C.types.forEach(function(t,i){
    var b=document.createElement('button');b.type='button';b.className='tc';b.setAttribute('aria-pressed',i===0?'true':'false');
    b.innerHTML='<svg viewBox="0 0 48 48" fill="none" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+t.ic+'</svg><b>'+esc(t.n)+'</b><span>'+esc(t.sub||'')+'</span>';
    b.addEventListener('click',function(){if(T===i)return;T=i;tc.querySelectorAll('.tc').forEach(function(x,j){x.setAttribute('aria-pressed',j===i?'true':'false');});build();});
    tc.appendChild(b);
  });

  // ===== Campos =====
  function fid(f){return 'f_'+f.id;}
  function fields(){var t=C.types[T];return t.fields.concat([{id:'qty',type:'int',label:t.qty.label,req:true,ph:t.qty.ph||'Ej.: 10',small:t.qty.small}]);}
  function build(){
    var t=C.types[T],box=$('flds');box.innerHTML='';
    $('tip').innerHTML=t.tip||'';$('tip').hidden=!t.tip;
    $('obs').placeholder=t.obsPh||'Detalles adicionales';
    $('lab-obs').innerHTML=(t.obsReq?'Descripción y medidas <span class="req">*</span>':'Observaciones <small>(opcional)</small>');
    fields().forEach(function(f){
      var w=document.createElement('div');w.className='w'+(f.full||f.type==='seg'||f.type==='multi'?' full':'');w.id='w_'+f.id;
      var lab='<label class="f"'+(f.type==='seg'||f.type==='multi'?'':' for="'+fid(f)+'"')+'>'+esc(f.label)+(f.small?' <small>('+esc(f.small)+')</small>':'')+(f.req?' <span class="req">*</span>':(f.type==='multi'||f.opt?' <small>(opcional)</small>':''))+'</label>';
      var h='';
      if(f.type==='select'){h='<select id="'+fid(f)+'"><option value="">Seleccione</option>'+f.options.map(function(o){return '<option>'+esc(o)+'</option>';}).join('')+'</select>';
        if(f.other)h+='<input type="text" class="other" id="'+fid(f)+'_o" maxlength="80" placeholder="'+esc(f.otherPh||'Especifique')+'" hidden aria-label="'+esc(f.label)+': especifique">';}
      else if(f.type==='seg'||f.type==='multi'){var ty=f.type==='seg'?'radio':'checkbox';
        h='<div class="seg'+(f.type==='multi'?' multi':'')+'" id="'+fid(f)+'" role="'+(ty==='radio'?'radiogroup':'group')+'" aria-label="'+esc(f.label)+'">'+f.options.map(function(o){return '<label><input type="'+ty+'" name="'+fid(f)+'" value="'+esc(o)+'"'+(f.def===o?' checked':'')+'><span>'+esc(o)+'</span></label>';}).join('')+'</div>';}
      else if(f.type==='int')h='<input type="number" id="'+fid(f)+'" min="1" step="1" inputmode="numeric" placeholder="'+esc(f.ph||'')+'">';
      else h='<input type="text" id="'+fid(f)+'" maxlength="120"'+(f.type==='num'?' inputmode="decimal"':'')+' placeholder="'+esc(f.ph||'')+'">';
      w.innerHTML=lab+h+(f.hint?'<p class="hint">'+esc(f.hint)+'</p>':'');
      box.appendChild(w);
      if(f.type==='select'&&f.other){var s=$(fid(f)),o=$(fid(f)+'_o');s.addEventListener('change',function(){o.hidden=s.value!==f.other;if(!o.hidden)o.focus();});}
    });
    box.querySelectorAll('input,select').forEach(function(e){e.addEventListener('change',vis);});
    vis();
  }
  function raw(f){var e=$(fid(f));if(!e)return '';
    if(f.type==='seg'){var c=e.querySelector('input:checked');return c?c.value:'';}
    if(f.type==='multi')return Array.prototype.map.call(e.querySelectorAll('input:checked'),function(x){return x.value;});
    return e.value.trim();}
  function get(f){var v=raw(f);if(f.type==='select'&&f.other&&v===f.other)return val(fid(f)+'_o')||'';return v;}
  function shown(f){if(!f.show)return true;var g=byId(f.show.f),v=raw(g);return f.show.v.indexOf(v)>=0;}
  function byId(id){var r=null;fields().forEach(function(f){if(f.id===id)r=f;});return r;}
  function vis(){fields().forEach(function(f){$('w_'+f.id).hidden=!shown(f);});}

  function bad(ids){document.querySelectorAll('#conf .bad,#datos .bad').forEach(function(e){e.classList.remove('bad');});ids.forEach(function(id){var e=$(id);if(e)e.classList.add('bad');});}
  function showErr(id,m){var e=$(id);if(m.length){e.innerHTML='<b>Complete:</b> '+m.map(esc).join(', ')+'.';e.className='err on';}else e.className='err';}
  function ok(id,t){var e=$(id);e.textContent=t;e.className='okmsg on';clearTimeout(e._t);e._t=setTimeout(function(){e.className='okmsg';},4000);}

  function add(){
    var t=C.types[T],m=[],B=[],parts=[];
    fields().forEach(function(f){
      if(!shown(f))return;var v=get(f),empty=Array.isArray(v)?!v.length:!v;
      if(f.id==='qty'){var q=parseInt(v,10);if(!(q>=1&&q<=10000000)){m.push(f.label.toLowerCase());B.push(fid(f));}return;}
      if(f.req&&empty){m.push(f.label.toLowerCase());B.push(f.type==='select'&&f.other&&raw(f)===f.other?fid(f)+'_o':fid(f));return;}
      if(empty||f.nodesc)return;
      var u=f.unitFrom?get(byId(f.unitFrom)):'';
      var txt=(Array.isArray(v)?v.join(', '):v)+(u?' '+u:'');
      parts.push(f.d===''?txt:(f.d||f.label)+': '+txt);
    });
    if(t.obsReq&&!val('obs')){m.push('descripción y medidas');B.push('obs');}
    bad(B);showErr('a-err',m);if(m.length)return;
    var q=parseInt(get(byId('qty')),10),unit=t.qty.unit||'pzas';
    if(t.qty.inDesc)parts.unshift(t.qty.inDesc+': '+q.toLocaleString('es-HN')+' '+unit);
    if(t.descPre)parts.unshift(t.descPre);
    if(val('obs'))parts.push((t.obsReq?'Detalle: ':'Obs.: ')+val('obs'));
    var pf=t.prodFrom?byId(t.prodFrom):null,pv=pf?get(pf):'';
    var item={cat:t.n,prod:pv?(t.prodPre?t.prodPre+' '+pv.charAt(0).toLowerCase()+pv.slice(1):pv):t.n,desc:parts.join(' · '),qty:q,unit:unit,form:snap()};
    if(editIdx>=0){cart[editIdx]=item;ok('a-ok','✓ Actualizado en su cotización.');}
    else{cart.push(item);ok('a-ok','✓ Agregado a su cotización. Puede seguir agregando.');}
    endEdit();build();$('obs').value='';render();
  }
  function snap(){var o={T:T,v:{},o:{},obs:val('obs')};fields().forEach(function(f){o.v[f.id]=raw(f);if(f.other)o.o[f.id]=val(fid(f)+'_o');});return o;}
  function restore(s){
    tc.querySelectorAll('.tc')[s.T].click();if(T!==s.T){T=s.T;build();}
    fields().forEach(function(f){var v=s.v[f.id],e=$(fid(f));if(!e)return;
      if(f.type==='seg'||f.type==='multi')e.querySelectorAll('input').forEach(function(x){x.checked=Array.isArray(v)?v.indexOf(x.value)>=0:x.value===v;});
      else e.value=v||'';
      if(f.other){var o=$(fid(f)+'_o');o.value=s.o[f.id]||'';o.hidden=v!==f.other;}});
    $('obs').value=s.obs||'';vis();
  }
  function endEdit(){editIdx=-1;$('ed').className='editing';$('a-add').textContent='+ Agregar a mi cotización';}
  $('ed').querySelector('button').addEventListener('click',function(){endEdit();build();$('obs').value='';});
  function edit(i){editIdx=i;restore(cart[i].form);$('ed').className='editing on';$('a-add').textContent='Guardar cambios';$('conf').scrollIntoView({behavior:'smooth',block:'start'});}
  function qtxt(it){return it.qty.toLocaleString('es-HN')+' '+it.unit;}
  function render(){
    var ul=$('cart-list');ul.innerHTML='';
    cart.forEach(function(it,i){var li=document.createElement('li');
      li.innerHTML='<span class="n"></span><span class="q"></span><span class="d"></span><span class="ac"><button type="button">Editar</button><button type="button" class="rm">Quitar</button></span>';
      li.children[0].textContent=it.prod;li.children[1].textContent='× '+qtxt(it);li.children[2].textContent=it.desc;
      li.querySelector('button').addEventListener('click',function(){edit(i);});
      li.querySelector('.rm').addEventListener('click',function(){cart.splice(i,1);if(editIdx===i)endEdit();else if(editIdx>i)editIdx--;render();});
      ul.appendChild(li);});
    $('cart-n').textContent=cart.length;$('mbar-n').textContent=cart.length;$('cart-empty').hidden=cart.length>0;
    $('mbar').className='mbar'+(cart.length?' on':'');
    var tb=document.querySelector('#res tbody');tb.innerHTML='';
    cart.forEach(function(it){var tr=document.createElement('tr');tr.innerHTML='<td class="p"><b></b></td><td class="d"></td><td class="q"></td>';
      tr.children[0].firstChild.textContent=it.prod;tr.children[1].textContent=it.desc;tr.children[2].textContent=qtxt(it);tb.appendChild(tr);});
    $('res').hidden=!cart.length;$('res-empty').hidden=cart.length>0;
  }
  $('a-add').addEventListener('click',add);

  // ===== Ubicación =====
  var GEO={
    'Honduras':{d:'Departamento',c:{
      'Atlántida':['La Ceiba','Tela','El Porvenir','Jutiapa','La Masica','Arizona','Esparta','San Francisco'],
      'Choluteca':['Choluteca','San Marcos de Colón','Pespire','El Triunfo','Marcovia','Namasigüe','Orocuina','Apacilagua','Duyure','El Corpus'],
      'Colón':['Tocoa','Trujillo','Sonaguera','Bonito Oriental','Sabá','Limón','Santa Fe','Balfate','Iriona','Santa Rosa de Aguán'],
      'Comayagua':['Comayagua','Siguatepeque','La Libertad','Villa de San Antonio','Taulabé','Ajuterique','Lejamaní','Esquías','San Jerónimo','Minas de Oro','Las Lajas','El Rosario','Meámbar','Ojos de Agua','La Trinidad','San Luis','San Sebastián','Humuya','San José de Comayagua','Lamaní'],
      'Copán':['Santa Rosa de Copán','Copán Ruinas','Nueva Arcadia (La Entrada)','Santa Rita','Florida','Dulce Nombre','San Jerónimo','Cucuyagua','Corquín','San Pedro de Copán','Cabañas','El Paraíso'],
      'Cortés':['San Pedro Sula','Choloma','Puerto Cortés','Villanueva','La Lima','Omoa','Potrerillos','Pimienta','San Manuel','Santa Cruz de Yojoa','San Antonio de Cortés','San Francisco de Yojoa'],
      'El Paraíso':['Danlí','El Paraíso','Yuscarán','Trojes','Teupasenti','San Matías','Alauca','Morocelí','Oropolí','Jacaleapa','Güinope','Potrerillos'],
      'Francisco Morazán':['Tegucigalpa','Comayagüela','Valle de Ángeles','Santa Lucía','Talanga','Guaimaca','Ojojona','Sabanagrande','San Juan de Flores (Cantarranas)','Marale','Cedros','El Porvenir','Villa de San Francisco','Orica','Lepaterique','Santa Ana','San Antonio de Oriente','Tatumbla','Reitoca','Curarén'],
      'Gracias a Dios':['Puerto Lempira','Brus Laguna','Ahuas','Juan Francisco Bulnes','Ramón Villeda Morales','Wampusirpi'],
      'Intibucá':['La Esperanza','Intibucá','Jesús de Otoro','Yamaranguila','Camasca','Colomoncagua','Concepción','San Juan','San Miguelito','Masaguara','San Isidro'],
      'Islas de la Bahía':['Roatán','José Santos Guardiola','Utila','Guanaja'],
      'La Paz':['La Paz','Marcala','San Pedro de Tutule','Santiago de Puringla','Cane','Chinacla','Santa Ana','Opatoro','Yarula','Guajiquiro'],
      'Lempira':['Gracias','Erandique','Lepaera','San Rafael','La Iguala','Belén','Gualcince','Cololaca','Las Flores','San Marcos de Caiquín','Valladolid','Candelaria'],
      'Ocotepeque':['Nueva Ocotepeque','Sinuapa','San Marcos','Santa Fe','La Labor','Lucerna','Sensenti','Mercedes','Concepción','Belén Gualcho','Dolores Merendón'],
      'Olancho':['Juticalpa','Catacamas','Campamento','San Esteban','Salamá','Guarizama','Gualaco','Dulce Nombre de Culmí','Patuca','Concordia','Guayape','Mangulile','Jano','El Rosario','Esquipulas del Norte','Yocón','Silca'],
      'Santa Bárbara':['Santa Bárbara','Quimistán','San Marcos','Trinidad','Macuelizo','Naranjito','Gualala','Azacualpa','Las Vegas','Ilama','Nuevo Celilac','Petoa','Protección','San Nicolás','Arada','Atima'],
      'Valle':['Nacaome','San Lorenzo','Amapala','Langue','Goascorán','Aramecina','San Francisco de Coray','Alianza','Caridad'],
      'Yoro':['El Progreso','Yoro','Olanchito','Morazán','Santa Rita','El Negrito','Victoria','Sulaco','Arenal','Jocón','Yorito']
    }},
    'Guatemala':{d:'Departamento',l:['Alta Verapaz','Baja Verapaz','Chimaltenango','Chiquimula','El Progreso','Escuintla','Guatemala','Huehuetenango','Izabal','Jalapa','Jutiapa','Petén','Quetzaltenango','Quiché','Retalhuleu','Sacatepéquez','San Marcos','Santa Rosa','Sololá','Suchitepéquez','Totonicapán','Zacapa']},
    'El Salvador':{d:'Departamento',l:['Ahuachapán','Cabañas','Chalatenango','Cuscatlán','La Libertad','La Paz','La Unión','Morazán','San Miguel','San Salvador','San Vicente','Santa Ana','Sonsonate','Usulután']},
    'Nicaragua':{d:'Departamento',l:['Boaco','Carazo','Chinandega','Chontales','Costa Caribe Norte','Costa Caribe Sur','Estelí','Granada','Jinotega','León','Madriz','Managua','Masaya','Matagalpa','Nueva Segovia','Río San Juan','Rivas']},
    'Otro país':{d:'Estado, provincia o región'}
  };
  function fillSel(sel,arr,ph){sel.innerHTML='';var o=document.createElement('option');o.value='';o.textContent=ph;sel.appendChild(o);arr.forEach(function(t){var x=document.createElement('option');x.textContent=t;sel.appendChild(x);});}
  function onPais(){
    var p=$('pais').value,g=GEO[p]||{},hasList=!!(g.c||g.l);
    $('pais_otro_w').hidden=p!=='Otro país';
    $('depto_lab').textContent=g.d||'Departamento';
    $('depto').hidden=!hasList;$('depto_txt').hidden=hasList;
    if(hasList)fillSel($('depto'),g.c?Object.keys(g.c):g.l,'Seleccione');
    $('depto_txt').value='';onDepto();
    $('c-pre').textContent={'Honduras':'+504','Guatemala':'+502','El Salvador':'+503','Nicaragua':'+505'}[p]||'';
    $('c-tel').placeholder=p==='Otro país'?'Con código de país, ej. +1 555 123 4567':'9999-9999';
  }
  function onDepto(){
    var g=GEO[$('pais').value]||{},list=g.c&&g.c[$('depto').value];
    $('ciudad_sel').hidden=!list;$('ciudad').hidden=!!list;$('ciudad').value='';
    if(list){fillSel($('ciudad_sel'),list.concat(['Otra ciudad o aldea']),'Seleccione');}
    else if(g.c){$('ciudad_sel').hidden=false;$('ciudad').hidden=true;fillSel($('ciudad_sel'),[],'Primero elija el departamento');}
  }
  function paisV(){var p=$('pais').value;return p==='Otro país'?val('pais_otro'):p;}
  function deptoV(){return $('depto').hidden?val('depto_txt'):val('depto');}
  function ciudadV(){if(!$('ciudad_sel').hidden){var c=$('ciudad_sel').value;return c==='Otra ciudad o aldea'?val('ciudad'):c;}return val('ciudad');}
  $('pais').addEventListener('change',onPais);$('depto').addEventListener('change',onDepto);
  $('ciudad_sel').addEventListener('change',function(){var o=this.value==='Otra ciudad o aldea';$('ciudad').hidden=!o;if(o)$('ciudad').focus();});
  onPais();

  // ===== Plazo =====
  var MES=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
  function plazoN(){var c=document.querySelector('input[name=plazo]:checked');return c?+c.value:0;}
  function plazoF(){var n=plazoN();if(!n)return '';var d=new Date();d.setDate(d.getDate()+n);return d.getDate()+' '+MES[d.getMonth()]+' '+d.getFullYear();}
  function urg(){var u=$('urg');return !!(u&&u.checked);}
  function plazoV(){var n=plazoN();return n?(urg()?'URGENTE · ':'')+n+' días (para el '+plazoF()+')':'';}
  document.querySelectorAll('input[name=plazo]').forEach(function(r){r.addEventListener('change',function(){$('plazo-f').textContent='Fecha requerida: '+plazoF();$('plazo').classList.remove('badg');});});
  function telV(){var t=val('c-tel'),pre=$('c-pre').textContent;if(!t)return '';if(/^\+/.test(t)||!pre)return t;return pre+' '+t.replace(new RegExp('^'+pre.slice(1)+'\\s*'),'');}

  // ===== Archivos =====
  var files=[],MAXF=10*1024*1024,EXT=new RegExp('\\.('+C.ext+')$','i');
  function renderFiles(){var ul=$('flist');ul.innerHTML='';files.forEach(function(f,i){var li=document.createElement('li');li.innerHTML='<span></span><small></small><button type="button">Quitar</button>';li.firstChild.textContent='📎 '+f.name;li.children[1].textContent=(f.size/1048576).toFixed(1)+' MB';li.lastChild.addEventListener('click',function(){files.splice(i,1);renderFiles();});ul.appendChild(li);});}
  $('files').addEventListener('change',function(e){var er=$('ferr'),msg=[];er.className='err';
    Array.prototype.forEach.call(e.target.files,function(f){
      if(files.length>=3){if(msg.indexOf('Máximo 3 archivos.')<0)msg.push('Máximo 3 archivos.');return;}
      if(!EXT.test(f.name)){msg.push(f.name+': formato no permitido.');return;}
      if(f.size>MAXF){msg.push(f.name+' pesa más de 10 MB. Envíelo por WhatsApp.');return;}
      files.push(f);});
    if(msg.length){er.textContent=msg.join(' ');er.className='err on';}
    e.target.value='';renderFiles();});
  function toB64(f){return new Promise(function(ok,ko){var r=new FileReader();r.onload=function(){ok({nombre:f.name,tipo:f.type||'application/octet-stream',datos:String(r.result).split(',')[1]});};r.onerror=ko;r.readAsDataURL(f);});}

  // ===== Envío =====
  var d=new Date(),p2=function(n){return ('0'+n).slice(-2);};
  var FOLIO=C.prefix+'-'+String(d.getFullYear()).slice(2)+p2(d.getMonth()+1)+p2(d.getDate())+'-'+String(Math.floor(100+Math.random()*900));
  function checkClient(){
    var m=[],B=[];
    if(!cart.length)m.push('agregue al menos un '+C.itemWord+' a su cotización');
    if(!val('c-nom')){m.push('nombre o empresa');B.push('c-nom');}
    if(val('c-tel').replace(/\D/g,'').length<8){m.push('WhatsApp');B.push('c-tel');}
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val('c-mail'))){m.push('correo válido');B.push('c-mail');}
    if(!paisV())m.push('país');if(!deptoV())m.push(($('depto_lab').textContent||'departamento').toLowerCase());if(!ciudadV())m.push('ciudad');
    if(!plazoN()){m.push('para cuándo lo necesita');$('plazo').classList.add('badg');}
    if(!$('acepto').checked)m.push('autorización de datos');
    bad(B);showErr('c-err',m);if(m.length)$('c-err').scrollIntoView({behavior:'smooth',block:'center'});
    return !m.length;
  }
  function campos(){var c=[],a=function(k,v){c.push({k:k,v:v||''});};
    a('Folio',FOLIO);a('Nombre o empresa',val('c-nom'));a('WhatsApp',telV());a('Correo',val('c-mail'));
    a('País',paisV());a('Departamento',deptoV());a('Ciudad de entrega',ciudadV());a('Plazo requerido',plazoV());
    if($('urg'))a('Urgente',urg()?'Sí · '+C.urgentText:'No');
    a('Observaciones',val('c-obs'));a('Productos',cart.length+'');return c;}
  function texto(){var l=['*SOLICITUD DE COTIZACIÓN · '+C.brand.toUpperCase()+'*','Folio: '+FOLIO];
    if(urg())l.push('⚠️ *URGENTE:* '+C.urgentText);
    l.push('','*'+C.listTitle+'*');
    cart.forEach(function(it,i){l.push('','*'+(i+1)+'. '+it.prod+'* — '+qtxt(it),it.desc);});
    l.push('','*Datos del cliente*','Nombre o empresa: '+val('c-nom'),'WhatsApp: '+telV(),'Correo: '+val('c-mail'),C.placeWord+': '+[ciudadV(),deptoV(),paisV()].filter(Boolean).join(', '),'Plazo requerido: '+plazoV());
    if(val('c-obs'))l.push('Observaciones: '+val('c-obs'));if(files.length)l.push('',C.filesNote);return l.join('\n');}
  var VIA='',WAN='';
  function fin(){$('folio').textContent=FOLIO;$('done-via').textContent=VIA==='WhatsApp'?'Complete el envío en WhatsApp. ':'';$('done').className='done on';$('sendrow').hidden=true;$('done').scrollIntoView({behavior:'smooth',block:'center'});}
  function registrar(via){
    return Promise.all(files.map(toB64)).then(function(arch){
      var c=campos();c.push({k:'Enviado por',v:via});if(via==='WhatsApp')c.push({k:'Enviado a',v:'+'+WAN.slice(0,3)+' '+WAN.slice(3,7)+'-'+WAN.slice(7)});
      return fetch(API,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({division:C.division,folio:FOLIO,via:via,campos:c,
        items:cart.map(function(it){return {producto:it.prod,categoria:it.cat,descripcion:it.desc,cantidad:it.qty};}),archivos:arch})});
    });
  }
  function busy(on){['send','send-wa'].forEach(function(id){$(id).disabled=on;});$('send').textContent=on&&VIA==='Correo'?'Enviando…':'Cotizar por correo →';}
  $('send-wa').addEventListener('click',function(){
    if(!checkClient())return;VIA='WhatsApp';WAN=this.getAttribute('data-n');
    window.open('https://wa.me/'+WAN+'?text='+encodeURIComponent(texto()),'_blank','noopener');
    busy(true);registrar('WhatsApp').then(fin).catch(fin);
  });
  $('send').addEventListener('click',function(){
    if(!checkClient())return;VIA='Correo';
    busy(true);$('send-err').className='err';
    registrar('Correo').then(fin).catch(function(){busy(false);$('send-err').className='err on';});
  });
  ['input','change'].forEach(function(ev){document.addEventListener(ev,function(e){if(e.target.classList)e.target.classList.remove('bad');});});
  build();render();
})();
