// AURA Learn: runs your Python in a background worker so a stuck loop can be stopped.
// Loads the Pyodide engine from this site only; uses the standard library, no extra packages.
import { loadPyodide } from './vendor/pyodide/pyodide.mjs';
let py = null;
const ready = (async () => { py = await loadPyodide({indexURL: new URL('./vendor/pyodide/', import.meta.url).href}); })();
self.onmessage = async e => {
  const {id, code} = e.data;
  try { await ready; } catch (err) { self.postMessage({id, ok: false, out: '', err: 'Python engine failed to load: ' + err}); return; }
  const out = [];
  py.setStdout({batched: s => out.push(s)}); py.setStderr({batched: s => out.push(s)});
  const g = py.globals.get('dict')();
  try { await py.runPythonAsync(code, {globals: g}); self.postMessage({id, ok: true, out: out.join('\n')}); }
  catch (err) { self.postMessage({id, ok: false, out: out.join('\n'), err: String(err.message || err).trim().split('\n').slice(-2).join('\n')}); }
  finally { g.destroy(); }
};
