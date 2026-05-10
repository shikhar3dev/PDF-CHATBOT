import React from 'react'

export default function Sidebar({onSelect}){
  // simple placeholder list — could query backend for uploaded files
  const docs = ["example.pdf"]
  return (
    <ul className="mt-3 space-y-2">
      {docs.map(d=> (
        <li key={d} className="p-2 rounded hover:bg-gray-800 cursor-pointer" onClick={()=>onSelect(d)}>{d}</li>
      ))}
    </ul>
  )
}
