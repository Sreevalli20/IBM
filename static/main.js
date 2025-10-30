
async function fetchAndRender(){
  try{
    let s = await fetch('/api/sensors').then(r=>r.json());
    let a = await fetch('/api/alerts').then(r=>r.json());
    const sdiv = document.getElementById('sensors');
    sdiv.innerHTML = '';
    s.sensors.forEach(sensor => {
      const el = document.createElement('div');
      el.className = 'card sensor';
      el.innerHTML = `<strong>${sensor.id}</strong><div>Type: ${sensor.type}</div><div>Value: ${sensor.value}</div><div>ts: ${new Date(sensor.ts*1000).toLocaleTimeString()}</div>`;
      sdiv.appendChild(el);
    });
    const alertsDiv = document.getElementById('alerts');
    if(a.alerts.length===0) alertsDiv.innerText='No alerts';
    else alertsDiv.innerHTML = a.alerts.map(x=>`<div><strong>${x.level}</strong> - ${x.msg} <em>(${new Date(x.ts*1000).toLocaleTimeString()})</em></div>`).join('');
  }catch(e){
    console.error(e);
  }
  setTimeout(fetchAndRender, 2000);
}
fetchAndRender();
