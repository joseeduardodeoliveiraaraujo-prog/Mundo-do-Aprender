// Converte gravações (MP3, OGG, M4A…) em WAV mono 16 bits, usando o decodificador do Chrome sem janela
// (o projeto não tem ffmpeg). Depois, prepare com prepare_animals.py.
//
// Uso, na pasta do projeto:
//   node tools/audio/decode_to_wav.mjs <saida> <arquivo>=<nome> [<arquivo>=<nome> ...]
//   ex.: node tools/audio/decode_to_wav.mjs C:/tmp/wav "C:/sons/vaca.mp3=cow"
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { setTimeout as wait } from 'node:timers/promises';

const [outDir, ...pairs] = process.argv.slice(2);
if (!outDir || !pairs.length) {
  console.error('Uso: node tools/audio/decode_to_wav.mjs <saida> <arquivo>=<nome> ...');
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });

const port = 9800 + Math.floor(Math.random() * 100);
const profile = join(tmpdir(), `decode-wav-${port}`);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--no-first-run', 'about:blank',
], { stdio: 'ignore' });
let target;
for (let i = 0; i < 50 && !target; i++) {
  await wait(200);
  try { target = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page'); } catch {}
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve) => ws.addEventListener('open', resolve));
let id = 0;
const pending = new Map();
ws.addEventListener('message', ({ data }) => {
  const msg = JSON.parse(data);
  if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
});
const send = (method, params = {}) => new Promise((resolve) => { const i = ++id; pending.set(i, resolve); ws.send(JSON.stringify({ id: i, method, params })); });

// Decodifica na página e devolve { rate, pcm (base64 de Int16 mono) }.
const DECODE = `async (base64) => {
  const bytes = Uint8Array.from(atob(base64), (c) => c.charCodeAt(0));
  const buffer = await new OfflineAudioContext(1, 1, 44100).decodeAudioData(bytes.buffer);
  const mono = new Float32Array(buffer.length);
  for (let c = 0; c < buffer.numberOfChannels; c++) buffer.getChannelData(c).forEach((v, i) => { mono[i] += v / buffer.numberOfChannels; });
  const pcm = new Int16Array(mono.length);
  mono.forEach((v, i) => { pcm[i] = Math.max(-1, Math.min(1, v)) * 32767; });
  let text = '';
  const raw = new Uint8Array(pcm.buffer);
  for (let i = 0; i < raw.length; i += 0x8000) text += String.fromCharCode(...raw.subarray(i, i + 0x8000));
  return { rate: buffer.sampleRate, pcm: btoa(text) };
}`;

function wav(rate, pcm) {
  const header = Buffer.alloc(44);
  header.write('RIFF', 0); header.writeUInt32LE(36 + pcm.length, 4); header.write('WAVE', 8);
  header.write('fmt ', 12); header.writeUInt32LE(16, 16); header.writeUInt16LE(1, 20); header.writeUInt16LE(1, 22);
  header.writeUInt32LE(rate, 24); header.writeUInt32LE(rate * 2, 28); header.writeUInt16LE(2, 32); header.writeUInt16LE(16, 34);
  header.write('data', 36); header.writeUInt32LE(pcm.length, 40);
  return Buffer.concat([header, pcm]);
}

const page = (await send('Runtime.evaluate', { expression: 'window' })).result.result.objectId;
for (const pair of pairs) {
  const split = pair.lastIndexOf('=');
  const [file, name] = [pair.slice(0, split), pair.slice(split + 1)];
  const base64 = readFileSync(file).toString('base64');
  const reply = await send('Runtime.callFunctionOn', {
    functionDeclaration: DECODE, objectId: page, arguments: [{ value: base64 }], awaitPromise: true, returnByValue: true,
  });
  const value = reply.result?.result?.value;
  if (!value) { console.error(`  ${name}: não deu para decodificar (${reply.result?.exceptionDetails?.text ?? 'erro'})`); continue; }
  const pcm = Buffer.from(value.pcm, 'base64');
  writeFileSync(join(outDir, `${name}.wav`), wav(value.rate, pcm));
  console.log(`  ${name}: ${(pcm.length / 2 / value.rate).toFixed(1)} s, ${value.rate} Hz`);
}

ws.close();
chrome.kill();
await wait(300);
try { rmSync(profile, { recursive: true, force: true }); } catch { /* o Chrome ainda pode estar fechando */ }
