import React, { useEffect, useRef, useState } from 'react';
import { ApiCredential, ApiSettings } from '../types';
import { AlertTriangle, Check, Eye, EyeOff, Key, Loader2, Plus, Shield, Trash2, Wifi, WifiOff, X } from 'lucide-react';
import { testApiKey } from '../services/aiService';
import { FOCUS_RING } from './common/asyncStateModel';

export interface ApiSettingsModalProps {
  isOpen: boolean;
  onClose: () => void;
  settings: ApiSettings;
  onSave: (s: ApiSettings) => void;
}

// Kept for the secondary verification settings panel, which still supports
// provider-specific fallback credentials. The primary settings dialog below
// intentionally does not expose this provider list.
export const PROVIDERS: Array<{ id: ApiSettings['provider']; name: string; models: string[]; envVar: string; baseUrl: string }> = [
  { id: 'openrouter', name: 'OpenRouter', models: ['deepseek/deepseek-r1'], envVar: 'OPENROUTER_API_KEY', baseUrl: 'https://openrouter.ai/api/v1' },
  { id: 'deepseek', name: 'DeepSeek', models: ['deepseek-chat'], envVar: 'DEEPSEEK_API_KEY', baseUrl: 'https://api.deepseek.com' },
  { id: 'openai', name: 'OpenAI', models: ['gpt-4o-mini'], envVar: 'OPENAI_API_KEY', baseUrl: 'https://api.openai.com/v1' },
  { id: 'anthropic', name: 'Anthropic', models: ['claude-3-5-sonnet-latest'], envVar: 'ANTHROPIC_API_KEY', baseUrl: 'https://api.anthropic.com/v1' },
  { id: 'gemini', name: 'Google Gemini', models: ['gemini-1.5-flash'], envVar: 'GEMINI_API_KEY', baseUrl: 'https://generativelanguage.googleapis.com/v1beta' },
  { id: 'groq', name: 'Groq', models: ['llama-3.1-8b-instant'], envVar: 'GROQ_API_KEY', baseUrl: 'https://api.groq.com/openai/v1' },
];

const newCredential = (apiKey = '', model = ''): ApiCredential => ({ id: `${Date.now()}-${Math.random().toString(36).slice(2)}`, apiKey, model });
const credentialsFromSettings = (settings: ApiSettings): ApiCredential[] => {
  const saved = settings.credentials?.filter(c => c && typeof c.apiKey === 'string' && typeof c.model === 'string') ?? [];
  if (!saved.length) return [newCredential(settings.apiKey, settings.model)];
  const copies = saved.map(c => ({ ...c }));
  const selectedIndex = copies.findIndex(c => c.apiKey === settings.apiKey && c.model === settings.model);
  if (selectedIndex > 0) {
    const [selected] = copies.splice(selectedIndex, 1);
    copies.unshift(selected);
  } else if (selectedIndex < 0 && (settings.apiKey || settings.model)) {
    copies.unshift(newCredential(settings.apiKey, settings.model));
  }
  return copies;
};

export const ApiSettingsModal: React.FC<ApiSettingsModalProps> = ({ isOpen, onClose, settings, onSave }) => {
  const [credentials, setCredentials] = useState<ApiCredential[]>(() => credentialsFromSettings(settings));
  const [activeId, setActiveId] = useState(() => credentialsFromSettings(settings)[0]?.id ?? '');
  const [testing, setTesting] = useState(false);
  const [showApiKey, setShowApiKey] = useState(false);
  const [testResult, setTestResult] = useState<{ ok: boolean; message: string } | null>(null);
  const modalRef = useRef<HTMLDivElement>(null);
  const closeButtonRef = useRef<HTMLButtonElement>(null);
  const openerElementRef = useRef<HTMLElement | null>(null);
  const active = credentials.find(c => c.id === activeId) ?? credentials[0];

  const updateActive = (changes: Partial<ApiCredential>) => {
    if (!active) return;
    setCredentials(current => current.map(c => c.id === active.id ? { ...c, ...changes } : c));
    setTestResult(null);
  };

  useEffect(() => {
    if (isOpen && !openerElementRef.current) openerElementRef.current = document.activeElement as HTMLElement;
    if (!isOpen && openerElementRef.current) { openerElementRef.current.focus(); openerElementRef.current = null; }
  }, [isOpen]);

  useEffect(() => {
    if (!isOpen) return;
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') { event.preventDefault(); onClose(); }
      if (event.key === 'Tab' && modalRef.current) {
        const elements = modalRef.current.querySelectorAll<HTMLElement>('button, input, [tabindex]:not([tabindex="-1"])');
        const first = elements[0], last = elements[elements.length - 1];
        if (first && last && event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
        else if (first && last && !event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
      }
    };
    document.addEventListener('keydown', handleKeyDown);
    setTimeout(() => closeButtonRef.current?.focus(), 10);
    return () => document.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onClose]);

  useEffect(() => {
    const next = credentialsFromSettings(settings);
    setCredentials(next); setActiveId(next[0]?.id ?? ''); setTestResult(null); setShowApiKey(false);
  }, [settings]);

  if (!isOpen || !active) return null;
  const activeKeyEntered = active.apiKey.trim().length > 8;
  const handleAdd = () => { const c = newCredential(); setCredentials(current => [...current, c]); setActiveId(c.id); setTestResult(null); };
  const handleRemove = (id: string) => {
    if (credentials.length === 1) { const c = newCredential(); setCredentials([c]); setActiveId(c.id); }
    else { const remaining = credentials.filter(c => c.id !== id); setCredentials(remaining); if (id === activeId) setActiveId(remaining[0].id); }
    setTestResult(null);
  };
  const handleSave = () => {
    const cleaned = credentials.map(c => ({ ...c, apiKey: c.apiKey.trim(), model: c.model.trim() })).filter(c => c.apiKey || c.model);
    const selected = cleaned.find(c => c.id === activeId) ?? cleaned[0] ?? newCredential();
    // Keep the selected credential first so reopening the dialog restores the
    // exact key/model pair that was saved as active.
    const ordered = [selected, ...cleaned.filter(c => c.id !== selected.id)];
    onSave({ ...settings, apiKey: selected.apiKey, model: selected.model, credentials: ordered }); onClose();
  };
  const handleClear = () => { onSave({ ...settings, apiKey: '', model: '', credentials: [] }); const c = newCredential(); setCredentials([c]); setActiveId(c.id); setTestResult(null); };
  const handleTest = async () => {
    if (!active.apiKey.trim() || !active.model.trim() || testing) return;
    setTesting(true); setTestResult(null);
    setTestResult(await testApiKey(settings.provider, active.apiKey.trim(), active.model.trim())); setTesting(false);
  };

  return <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/40 backdrop-blur-md p-4" onClick={onClose} role="none">
    <div ref={modalRef} className="card max-w-xl w-full p-6 relative animate-fade-up" onClick={event => event.stopPropagation()} role="dialog" aria-modal="true" aria-labelledby="settings-modal-title" aria-describedby="settings-modal-description">
      <button ref={closeButtonRef} onClick={onClose} className={`absolute top-4 right-4 text-[color:var(--color-ink-faint)] hover:text-[color:var(--color-ink)] rounded ${FOCUS_RING}`} aria-label="Close settings dialog"><X className="w-5 h-5" /><span className="sr-only">Close settings dialog</span></button>
      <div className="flex items-start gap-3 mb-6 pr-6"><div className="w-10 h-10 rounded-xl bg-[#7c3aed]/12 text-[color:var(--color-brand-soft)] flex items-center justify-center"><Key className="w-5 h-5" /></div><div><h3 id="settings-modal-title" className="font-semibold text-[color:var(--color-ink)] text-base">Connect an AI model</h3><p id="settings-modal-description" className="text-xs text-[color:var(--color-ink-muted)] mt-0.5">Add one or more API credentials. Choose the credential to use for generation.</p></div></div>
      <div className="space-y-3 mb-4" aria-label="Saved AI credentials">{credentials.map((credential, index) => { const selected = credential.id === active.id; return <button key={credential.id} type="button" onClick={() => { setActiveId(credential.id); setTestResult(null); }} className={`w-full text-left card-quiet p-3 transition ${selected ? 'border-[#7c3aed]/50 bg-[#7c3aed]/10' : 'hover:border-[#33384a]'} ${FOCUS_RING}`} aria-pressed={selected}><div className="flex items-center justify-between gap-2"><span className="text-xs font-semibold text-[color:var(--color-ink-muted)]">Credential {index + 1}{selected ? ' · Active' : ''}</span>{credentials.length > 1 && <span role="button" tabIndex={0} onClick={event => { event.stopPropagation(); handleRemove(credential.id); }} className="text-[color:var(--color-ink-faint)] hover:text-rose-400 p-1" aria-label={`Remove credential ${index + 1}`}><Trash2 className="w-3.5 h-3.5" /></span>}</div><span className="text-[11px] text-[color:var(--color-ink-faint)]">{credential.model || 'No model selected'} · {credential.apiKey ? 'Key saved' : 'Key required'}</span></button>; })}</div>
      <button type="button" onClick={handleAdd} className={`mb-5 text-xs text-[color:var(--color-brand-soft)] hover:text-[#9e90ff] flex items-center gap-1.5 rounded ${FOCUS_RING}`}><Plus className="w-3.5 h-3.5" /> Add API credential</button>
      <div className="mb-4"><label htmlFor="api-key-input" className="eyebrow mb-1.5 block">API Key</label><div className="relative"><Key className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-[color:var(--color-ink-faint)]" aria-hidden="true" /><input id="api-key-input" type={showApiKey ? 'text' : 'password'} value={active.apiKey} onChange={event => updateActive({ apiKey: event.target.value })} placeholder="Paste your API key" className={`input-field w-full pl-10 pr-40 py-2.5 text-sm font-mono ${FOCUS_RING}`} autoComplete="off" aria-describedby="api-key-description" /><div className="absolute right-2 top-1/2 -translate-y-1/2 flex items-center gap-1"><button type="button" onClick={() => setShowApiKey(current => !current)} className={`p-1.5 text-[color:var(--color-ink-faint)] hover:text-[color:var(--color-ink)] rounded ${FOCUS_RING}`} aria-label={showApiKey ? 'Hide API key' : 'Show API key'} title={showApiKey ? 'Hide API key' : 'Show API key'}>{showApiKey ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}</button><button onClick={handleTest} disabled={!activeKeyEntered || !active.model.trim() || testing} className={`px-3 py-1 text-xs font-semibold rounded-lg bg-[#7c3aed]/20 text-[color:var(--color-brand-soft)] disabled:opacity-40 ${FOCUS_RING}`} aria-label={testing ? 'Testing API key connection' : 'Test API key connection'}>{testing ? <><Loader2 className="w-3 h-3 animate-spin inline mr-1" />Testing…</> : 'Test'}</button></div></div><p id="api-key-description" className="text-[10px] text-[color:var(--color-ink-faint)] mt-1.5 flex items-center gap-1"><Shield className="w-3 h-3" />Credential is stored in this browser.</p></div>
      <div className="mb-4"><label htmlFor="model-input" className="eyebrow mb-1.5 block">Model</label><input id="model-input" type="text" value={active.model} onChange={event => updateActive({ model: event.target.value })} placeholder="Enter any model identifier" className={`input-field w-full px-3 py-2.5 text-sm font-mono ${FOCUS_RING}`} aria-label="Model" /></div>
      <div role="status" aria-live="polite" className={`card-quiet p-3 flex items-center gap-2.5 mb-5 ${testResult ? (testResult.ok ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-rose-500/40 bg-rose-500/5') : activeKeyEntered ? 'border-emerald-500/25' : 'border-amber-500/25'}`}>{testResult ? (testResult.ok ? <><Wifi className="w-4 h-4 text-emerald-400" /><span className="text-xs text-emerald-300">{testResult.message}</span></> : <><WifiOff className="w-4 h-4 text-rose-400" /><span className="text-xs text-rose-300">{testResult.message}</span></>) : activeKeyEntered ? <><Check className="w-4 h-4 text-emerald-400" /><span className="text-xs text-emerald-300">Key entered — save when ready</span></> : <><AlertTriangle className="w-4 h-4 text-amber-400" /><span className="text-xs text-amber-300">Enter an API key and model to enable generation</span></>}</div>
      <div className="flex items-center justify-between gap-2 border-t border-[color:var(--color-hairline)] pt-4"><button onClick={handleClear} className={`text-xs text-[color:var(--color-ink-faint)] hover:text-rose-400 rounded ${FOCUS_RING}`} aria-label="Clear saved API key">Clear saved credentials</button><div className="flex gap-2 ml-auto"><button onClick={onClose} aria-label="Cancel and close dialog" className={`btn-ghost px-3.5 py-2 text-sm ${FOCUS_RING}`}>Cancel</button><button onClick={handleSave} aria-label="Save settings and close dialog" className={`btn-primary px-4 py-2 text-sm ${FOCUS_RING}`}>Save</button></div></div>
    </div>
  </div>;
};
