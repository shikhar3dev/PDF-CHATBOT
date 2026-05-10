import React, {useState, useRef, useEffect} from 'react'

export default function Chat({messages = [], onSend, sessionId}){
  const [text, setText] = useState('')
  const bottom = useRef()
  const [loading, setLoading] = useState(false)

  useEffect(()=> bottom.current?.scrollIntoView({behavior:'smooth'}), [messages])

  const submit = async ()=>{
    if(!text.trim()) return
    const value = text.trim()
    setText('')
    setLoading(true)
    try{
      await onSend(value)
    }finally{
      setLoading(false)
    }
  }

  return (
    <div className="flex-1 flex flex-col">
      <div className="flex-1 overflow-auto p-4 flex flex-col">
        {messages.map((m,i)=> (
          <div key={i} className={`chat-bubble ${m.from==='user' ? 'chat-user ml-auto' : 'chat-ai'}`}>
            <div className="whitespace-pre-wrap">{m.text}</div>
            {m.sources && m.sources.length>0 && (
              <div className="mt-2 text-sm text-gray-300">
                <div className="font-semibold">Sources:</div>
                <ul className="list-disc ml-5">
                  {m.sources.map((s,idx)=> (
                    <li key={idx} className="mt-1">{s.source || 'unknown'} — <span className="text-xs text-gray-400">{(s.content||'').slice(0,120)}{(s.content||'').length>120? '...':''}</span></li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        ))}
        <div ref={bottom} />
      </div>
      <div className="mt-2 p-4 border-t border-gray-800 flex gap-2 items-center">
        <input value={text} onChange={e=>setText(e.target.value)} className="flex-1 p-2 rounded bg-gray-800" placeholder="Ask something about the document..." />
        <button onClick={submit} disabled={loading} className="px-4 py-2 bg-indigo-600 rounded">{loading? 'Thinking...':'Send'}</button>
      </div>
    </div>
  )
}
