document.getElementById('go').onclick=async ()=>{
  const q=document.getElementById('city').value; if(!q) return alert('Enter city');
  const res=await fetch('/api/weather?q='+encodeURIComponent(q)); const r=await res.json();
  const out=document.getElementById('out');
  if(r.error){ out.innerText=r.error; return }
  out.innerHTML=`<h2>${r.name}</h2><div>Temp: ${r.main.temp}°C</div><div>${r.weather[0].description}</div>`
}
