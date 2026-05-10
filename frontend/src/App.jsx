import React, {useState} from 'react'
import axios from 'axios'
import UploadPanel from './components/UploadPanel'
import Sidebar from './components/Sidebar'
import Chat from './components/Chat'

export default function App(){
  const [messages, setMessages] = useState([])
  const [selectedDoc, setSelectedDoc] = useState(null)
  const [sessionId, setSessionId] = useState(null)


  return (
    <div className="min-h-screen flex">
      <aside className="w-72 border-r border-gray-800 p-4">
        <h2 className="text-lg font-semibold">Documents</h2>
        <Sidebar onSelect={setSelectedDoc} />
        <div className="mt-4">
          <UploadPanel />
        </div>
      </aside>
      <main className="flex-1 p-6 flex flex-col">
        <h1 className="text-2xl font-bold mb-4">AI PDF Chatbot</h1>
        <Chat messages={messages} onSend={async (msg)=>{
          setMessages(prev=>[...prev, {from:'user', text:msg}])
          try{
            const res = await axios.post('http://localhost:8000/chat', {question: msg, session_id: sessionId})
            const data = res.data
            if(!sessionId && data.session_id) setSessionId(data.session_id)
            setMessages(prev=>[...prev, {from:'ai', text: data.answer, sources: data.sources || []}])
          }catch(err){
            setMessages(prev=>[...prev, {from:'ai', text: 'Error: '+(err.response?.data?.detail || err.message)}])
          }
        }} sessionId={sessionId} />
      </main>
    </div>
  )
}
