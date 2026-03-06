(function(){
  const output = document.getElementById('output');
  const baseInput = document.getElementById('baseUrl');
  let baseUrl = localStorage.getItem('baseUrl') || baseInput.value;

  document.getElementById('saveBase').addEventListener('click', () => {
    baseUrl = baseInput.value.trim();
    localStorage.setItem('baseUrl', baseUrl);
    show(`Base URL guardada: ${baseUrl}`);
  });

  document.getElementById('btnGet').addEventListener('click', async () => {
    await callApi('/items', 'GET');
  });

  document.getElementById('btnPost').addEventListener('click', async () => {
    const payloadText = document.getElementById('postPayload').value;
    let body;
    try { body = JSON.parse(payloadText); } catch (e) { show('JSON inválido'); return; }
    await callApi('/items', 'POST', body);
  });

  function show(msg){ output.textContent = msg; }

  async function callApi(path, method='GET', body=null){
    const base = baseUrl || baseInput.value.trim();
    const url = base.replace(/\/$/, '') + path;
    show(`-> ${method} ${url}`);
    try {
      const opts = { method, headers: {'Content-Type':'application/json'} };
      if (body) opts.body = JSON.stringify(body);
      const res = await fetch(url, opts);
      const text = await res.text();
      let parsed;
      try { parsed = JSON.parse(text); } catch(e) { parsed = text; }
      show(`${res.status} ${res.statusText}\n${JSON.stringify(parsed, null, 2)}`);
    } catch (err) {
      show('Error: ' + err.message);
    }
  }

  // initialize
  baseInput.value = baseUrl;
})();
