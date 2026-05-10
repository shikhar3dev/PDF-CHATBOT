import React, {useState} from 'react'
import axios from 'axios'

export default function UploadPanel(){
  const [file, setFile] = useState(null)
  const [status, setStatus] = useState('')

  const upload = async ()=>{
    if(!file) return
    const fd = new FormData()
    fd.append('file', file)
    setStatus('Uploading...')
    try{
      const res = await axios.post('http://localhost:8000/upload', fd, {headers: {'Content-Type': 'multipart/form-data'}})
      setStatus('Uploaded: '+res.data.filename)
    }catch(e){
      setStatus('Error: '+(e.response?.data?.detail || e.message))
    }
  }

  return (
    <div className="flex flex-col gap-2">
      <input type="file" accept=".pdf" onChange={e=>setFile(e.target.files[0])} />
      <button className="mt-2 px-3 py-1 bg-indigo-600 rounded" onClick={upload}>Upload</button>
      <div className="text-sm mt-1">{status}</div>
    </div>
  )
}
