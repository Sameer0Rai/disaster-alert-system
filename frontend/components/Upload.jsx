
import {useState} from "react"

export default function Upload({onSubmit,loading}){

const[form,setForm]=useState({
caption:"",
location:"",
reporter:"",
contact:"",
notes:""
})

const[file,setFile]=useState(null)

return(
<div className="card">

<textarea
className="input"
placeholder="Incident caption"
value={form.caption}
onChange={e=>setForm({...form,caption:e.target.value})}
/>

<input
className="input"
placeholder="Location"
value={form.location}
onChange={e=>setForm({...form,location:e.target.value})}
/>

<input
className="input"
placeholder="Reporter"
value={form.reporter}
onChange={e=>setForm({...form,reporter:e.target.value})}
/>

<input
className="input"
placeholder="Contact Email"
value={form.contact}
onChange={e=>setForm({...form,contact:e.target.value})}
/>

<textarea
className="input"
placeholder="Notes"
value={form.notes}
onChange={e=>setForm({...form,notes:e.target.value})}
/>

<input type="file" onChange={e=>setFile(e.target.files[0])}/>

<button className="button" onClick={()=>onSubmit(form,file)} disabled={loading}>
{loading?"Analyzing...":"Analyze Incident"}
</button>

</div>
)

}
