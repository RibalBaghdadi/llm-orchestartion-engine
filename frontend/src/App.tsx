import { useState } from 'react'

interface PipelineState {
  query?: string;
  llm_response?: string;
  route?: string;
  input_safe?: boolean;
  output_safe?: boolean;
  cached_response?: string;
  selected_tool?: string;
  tool_output?: string;
  retrieved_docs?: string[];
  reranked_docs?: string[];
  history?: string;
}

const Sparkles = () => <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="text-violet-500"><path d="M12 3v3m0 12v3M5.6 5.6l2.1 2.1m8.6 8.6l2.1 2.1M3 12h3m12 0h3M5.6 18.4l2.1-2.1m8.6-8.6l2.1-2.1"/></svg>
const ArrowUp = () => <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="text-white"><line x1="12" y1="19" x2="12" y2="5"/><polyline points="5 12 12 5 19 12"/></svg>
const ChevronDown = () => <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" className="text-zinc-400 group-open:rotate-180 transition-transform"><polyline points="6 9 12 15 18 9"/></svg>

function App() {
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(false)
  const [state, setState] = useState<PipelineState | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [submittedQuery, setSubmittedQuery] = useState('')

  const handleSubmit = async () => {
    if (!query.trim()) return;
    setLoading(true)
    setError(null)
    setSubmittedQuery(query)
    try {
      const resp = await fetch('http://localhost:8000/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query })
      })
      if (!resp.ok) throw new Error(`HTTP error! status: ${resp.status}`)
      const data = await resp.json()
      setState(data)
      setQuery('')
    } catch (err: any) {
      setError(err.message || "Failed to execute pipeline")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-zinc-50/50 font-sans tracking-tight text-zinc-900 relative">
      <div className="fixed inset-0 bg-[radial-gradient(circle_at_top,theme(colors.indigo.50/40),transparent_50%)] -z-10"></div>

      <nav className="fixed top-0 inset-x-0 h-14 bg-white/80 backdrop-blur-md border-b border-zinc-100 flex items-center justify-between px-6 z-40">
        <div className="flex items-center space-x-2">
          <div className="w-6 h-6 bg-gradient-to-tr from-violet-600 to-indigo-600 rounded-md shadow-sm flex items-center justify-center font-black text-white text-xs">A</div>
          <span className="text-sm font-bold text-zinc-800">Pipeline Console</span>
        </div>
        <div className="flex items-center space-x-2">
          <span className="flex items-center space-x-1 bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-full text-[10px] border border-emerald-100">
            <span className="w-1 h-1 bg-emerald-500 rounded-full animate-pulse"></span>
            <span>Online</span>
          </span>
        </div>
      </nav>

      <main className="max-w-2xl mx-auto pt-20 pb-32 px-4">

        {!state && !loading && (
          <div className="text-center pt-12 pb-20 space-y-3">
            <h1 className="text-3xl font-bold bg-gradient-to-r from-zinc-800 to-zinc-500 bg-clip-text text-transparent">What can I orchestrate today?</h1>
            <p className="text-zinc-400 text-sm font-medium">Ask questions, trigger RAG, or evaluate safe mathematical code executions.</p>
          </div>
        )}

        {(state || loading) && (
          <div className="space-y-6">
            {submittedQuery && (
              <div className="flex justify-end">
                <div className="bg-zinc-900 text-white font-medium px-4 py-3 rounded-2xl rounded-tr-sm text-sm shadow-sm max-w-[85%]">
                  {submittedQuery}
                </div>
              </div>
            )}

            {(loading || state) && (
              <div className="flex justify-start">
                <div className="bg-white border border-zinc-200/80 rounded-2xl rounded-tl-sm p-5 text-sm max-w-[90%] font-medium shadow-[0_2px_8px_rgba(0,0,0,0.02)] mr-auto space-y-4">
                  {loading ? (
                    <div className="flex items-center space-x-2 text-zinc-400">
                      <span className="w-1.5 h-1.5 bg-zinc-400 rounded-full animate-bounce"></span>
                      <span className="w-1.5 h-1.5 bg-zinc-400 rounded-full animate-bounce delay-100"></span>
                      <span className="w-1.5 h-1.5 bg-zinc-400 rounded-full animate-bounce delay-200"></span>
                    </div>
                  ) : (
                    <>
                      <div className="text-zinc-800 leading-relaxed prose prose-sm">
                        {state?.llm_response ? (
                          <p className="whitespace-pre-wrap">{state.llm_response}</p>
                        ) : (
                          <span className="text-zinc-400 italic">No valid output generated (safety block).</span>
                        )}
                      </div>

                      <div className="border-t border-zinc-100 pt-3 mt-1">
                        <span className="text-[10px] font-bold text-zinc-400 uppercase tracking-wider flex items-center space-x-1 mb-2">
                          <Sparkles />
                          <span>10-Step Trace Node Trace</span>
                        </span>
                        
                        <div className="space-y-3 pl-1 text-xs">
                          <div className="grid grid-cols-2 gap-2">
                            <div className="bg-zinc-50 border border-zinc-100 px-2.5 py-1.5 rounded-lg flex items-center justify-between">
                              <span className="text-zinc-400 font-medium">Route</span>
                              <span className="font-bold text-indigo-600 capitalize">{state?.route || "Default"}</span>
                            </div>
                            <div className="bg-zinc-50 border border-zinc-100 px-2.5 py-1.5 rounded-lg flex items-center justify-between">
                              <span className="text-zinc-400 font-medium">Cache</span>
                              <span className={`font-bold ${state?.cached_response ? 'text-blue-500' : 'text-zinc-400'}`}>{state?.cached_response ? 'HIT' : 'MISS'}</span>
                            </div>
                            <div className="bg-zinc-50 border border-zinc-100 px-2.5 py-1.5 rounded-lg flex items-center justify-between">
                              <span className="text-zinc-400 font-medium">Input Safe</span>
                              <span className={`font-bold ${state?.input_safe ? 'text-emerald-600' : 'text-amber-500'}`}>{state?.input_safe ? 'YES' : 'NO'}</span>
                            </div>
                            <div className="bg-zinc-50 border border-zinc-100 px-2.5 py-1.5 rounded-lg flex items-center justify-between">
                              <span className="text-zinc-400 font-medium">Tool</span>
                              <span className="font-bold text-slate-800 capitalize">{state?.selected_tool || "None"}</span>
                            </div>
                          </div>

                          {/* 1. Retrieved Docs */}
                          {state?.retrieved_docs && state.retrieved_docs.length > 0 && (
                            <div className="border-t border-zinc-100 pt-2.5">
                              <span className="text-zinc-400 font-bold block mb-1">1. Retrieved Docs (Found)</span>
                              <div className="space-y-1">
                                {state.retrieved_docs.slice(0, 3).map((doc, i) => (
                                  <div key={i} className="p-2 bg-zinc-50/50 rounded-lg text-zinc-600 border border-zinc-100 text-[11px] line-clamp-1 hover:line-clamp-none transition-all">
                                    {doc}
                                  </div>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* 2. Reranked Docs */}
                          {state?.reranked_docs && state.reranked_docs.length > 0 && (
                            <div className="border-t border-zinc-100 pt-2.5">
                              <span className="text-zinc-400 font-bold block mb-1">2. Reranked Docs (Sent to LLM)</span>
                              <div className="space-y-1">
                                {state.reranked_docs.slice(0, 3).map((doc, i) => (
                                  <div key={i} className="p-2 bg-zinc-50/50 rounded-lg text-zinc-600 border border-zinc-100 text-[11px] line-clamp-1 hover:line-clamp-none transition-all">
                                    {doc}
                                  </div>
                                ))}
                              </div>
                            </div>
                          )}

                          {state?.route === "tool" && state?.tool_output && (
                            <div className="border-t border-zinc-100 pt-2.5">
                              <span className="text-zinc-400 font-bold block mb-1">Tool Exec Result</span>
                              <div className={`p-2 rounded-lg font-mono font-bold text-[11px] border ${
                                state.tool_output.toLowerCase().includes('error') 
                                  ? 'bg-red-50/40 border-red-100 text-red-800' 
                                  : 'bg-zinc-50 border-zinc-100 text-zinc-600'
                              }`}>
                                {state.tool_output}
                              </div>
                            </div>
                          )}
                        </div>
                      </div>
                    </>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        <div className="fixed bottom-6 inset-x-0 mx-auto max-w-2xl px-4 z-40">
          
          {!state && !loading && (
            <div className="flex flex-wrap justify-center gap-2 mb-4 animate-fadeIn">
              {['What is Python?', 'What is 15 * 13?', 'My name is Alex'].map((t) => (
                <button 
                  key={t} 
                  onClick={() => setQuery(t)}
                  className="bg-white border border-zinc-200 hover:border-zinc-300 text-zinc-600 hover:text-zinc-900 text-xs font-semibold px-3 py-1.5 rounded-full shadow-sm hover:shadow transition-all cursor-pointer"
                >
                  {t}
                </button>
              ))}
            </div>
          )}

          <div className="bg-white rounded-2xl border border-zinc-300 shadow-[0_16px_40px_rgba(0,0,0,0.07)] focus-within:border-indigo-400/80 transition-all p-2 flex items-center">
            <input
              type="text"
              className="flex-1 bg-transparent px-3 text-sm font-medium text-zinc-800 placeholder-zinc-300 focus:outline-none h-10"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => { if (e.key === 'Enter' && !loading) handleSubmit() }}
              placeholder="Ask pipeline..."
              disabled={loading}
            />
            <button
              onClick={handleSubmit}
              disabled={loading || !query.trim()}
              className="w-10 h-10 rounded-xl bg-zinc-900 flex items-center justify-center hover:bg-zinc-800 transition-all disabled:bg-zinc-100 active:scale-95 shadow-sm"
            >
              <ArrowUp />
            </button>
          </div>
          {error && <p className="text-center text-red-500 text-[10px] mt-1.5 font-bold">{error}</p>}
        </div>

      </main>
    </div>
  )
}

export default App
